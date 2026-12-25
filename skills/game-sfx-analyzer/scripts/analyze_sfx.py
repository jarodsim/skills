#!/usr/bin/env python3
"""Analisador tecnico e acustico de efeitos sonoros (SFX) para jogos."""

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def probe_metadata(path: str) -> dict:
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_format",
        "-show_streams",
        "-select_streams", "a:0",
        "-of", "json",
        path,
    ]
    res = run_cmd(cmd)
    if res.returncode != 0:
        raise RuntimeError(f"ffprobe falhou: {res.stderr.strip()}")

    raw = json.loads(res.stdout)
    streams = raw.get("streams", [])
    fmt = raw.get("format", {})
    if not streams:
        raise RuntimeError("Nenhum stream de audio encontrado no arquivo.")

    st = streams[0]
    return {
        "file": Path(path).name,
        "format": fmt.get("format_name"),
        "codec": st.get("codec_name"),
        "sample_rate_hz": int(st.get("sample_rate", 0)),
        "channels": int(st.get("channels", 0)),
        "channel_layout": "mono" if int(st.get("channels", 0)) == 1 else "stereo/multi",
        "duration_s": round(float(fmt.get("duration", st.get("duration", 0.0))), 4),
        "bit_rate_kbps": round(int(fmt.get("bit_rate", 0)) / 1000, 1) if fmt.get("bit_rate") else None,
        "file_size_kb": round(os.path.getsize(path) / 1024, 2),
    }


def measure_loudness_ffmpeg(path: str) -> dict:
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i", path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
        "-f", "null",
        "-",
    ]
    res = run_cmd(cmd)
    match = re.search(r'\{[^{}]*"input_i"[^{}]*\}', res.stderr, re.DOTALL)
    if not match:
        return {"integrated_lufs": None, "true_peak_dbtp": None, "lra_lu": None}

    data = json.loads(match.group(0))

    def parse_num(val: str):
        try:
            num = float(val)
            return None if math.isinf(num) or math.isnan(num) else round(num, 2)
        except (TypeError, ValueError):
            return None

    return {
        "integrated_lufs": parse_num(data.get("input_i")),
        "true_peak_dbtp": parse_num(data.get("input_tp")),
        "lra_lu": parse_num(data.get("input_lra")),
    }


def load_audio_pcm(path: str):
    import numpy as np
    import soundfile as sf

    try:
        data, sr = sf.read(path, dtype="float32", always_2d=True)
        return data, sr
    except Exception:
        # Fallback via FFmpeg para codecs nao suportados diretamente pelo libsndfile (ex.: m4a/aac)
        tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
        tmp.close()
        try:
            res = run_cmd(["ffmpeg", "-y", "-v", "error", "-i", path, "-c:a", "pcm_f32le", tmp.name])
            if res.returncode != 0:
                raise RuntimeError(f"Falha ao decodificar PCM via ffmpeg: {res.stderr.strip()}")
            data, sr = sf.read(tmp.name, dtype="float32", always_2d=True)
            return data, sr
        finally:
            if os.path.exists(tmp.name):
                os.unlink(tmp.name)


def analyze_pcm(path: str, silence_db: float, run_spectral: bool, missing_libs: list[str]) -> tuple[dict, dict | None]:
    try:
        import numpy as np
        import soundfile as sf  # noqa: F401
    except ImportError:
        missing_libs.extend(["numpy", "soundfile"])
        return {}, None

    data, sr = load_audio_pcm(path)
    if data.size == 0:
        return {"empty_audio": True}, None

    abs_data = np.abs(data)
    peak_lin = float(np.max(abs_data))
    rms_lin = float(np.sqrt(np.mean(data ** 2)))

    peak_dbfs = round(20.0 * math.log10(max(peak_lin, 1e-12)), 2)
    rms_dbfs = round(20.0 * math.log10(max(rms_lin, 1e-12)), 2)
    clipping_samples = int(np.sum(abs_data >= 0.999))
    dc_offset = round(float(np.max(np.abs(np.mean(data, axis=0)))), 5)

    # Silencio inicial e final
    thresh_lin = 10.0 ** (silence_db / 20.0)
    frame_env = np.max(abs_data, axis=1)
    active = np.where(frame_env > thresh_lin)[0]

    if active.size == 0:
        leading_ms = round((len(frame_env) / sr) * 1000.0, 2)
        trailing_ms = 0.0
    else:
        leading_ms = round((int(active[0]) / sr) * 1000.0, 2)
        trailing_ms = round(((len(frame_env) - 1 - int(active[-1])) / sr) * 1000.0, 2)

    # Continuidade de loop (salto de amplitude entre ultimo e primeiro sample)
    loop_jump = round(float(np.max(np.abs(data[-1] - data[0]))), 5)

    pcm_metrics = {
        "peak_dbfs": peak_dbfs,
        "rms_dbfs": rms_dbfs,
        "crest_factor_db": round(peak_dbfs - rms_dbfs, 2),
        "clipping_samples": clipping_samples,
        "dc_offset": dc_offset,
        "silence_threshold_db": silence_db,
        "leading_silence_ms": leading_ms,
        "trailing_silence_ms": trailing_ms,
        "loop_boundary_jump": loop_jump,
    }

    spectral_metrics = None
    if run_spectral:
        try:
            import librosa

            y = np.mean(data, axis=1).astype(np.float32)
            centroid = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))
            rolloff = float(np.mean(librosa.feature.spectral_rolloff(y=y, sr=sr)))
            zcr = float(np.mean(librosa.feature.zero_crossing_rate(y=y)))
            onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
            first_onset_ms = round(float(onsets[0] * 1000.0), 2) if len(onsets) > 0 else None

            spectral_metrics = {
                "spectral_centroid_hz": round(centroid, 1),
                "spectral_rolloff_hz": round(rolloff, 1),
                "zero_crossing_rate": round(zcr, 5),
                "first_onset_ms": first_onset_ms,
            }
        except ImportError:
            missing_libs.append("librosa")

    return pcm_metrics, spectral_metrics


def build_warnings(meta: dict, loudness: dict, pcm: dict) -> list[str]:
    warnings = []
    tp = loudness.get("true_peak_dbtp")
    if tp is not None and tp > -1.0:
        warnings.append(f"True Peak alto ({tp} dBTP): risco de clipping apos compressao/mixagem.")
    if pcm.get("clipping_samples", 0) > 0:
        warnings.append(f"Clipping detectado em {pcm['clipping_samples']} amostras.")
    if pcm.get("leading_silence_ms", 0) > 20.0:
        warnings.append(f"Silencio inicial de {pcm['leading_silence_ms']} ms pode atrasar o disparo do SFX.")
    if pcm.get("trailing_silence_ms", 0) > 150.0:
        warnings.append(f"Silencio final excessivo ({pcm['trailing_silence_ms']} ms).")
    if pcm.get("dc_offset", 0) > 0.01:
        warnings.append(f"DC offset relevante ({pcm['dc_offset']}): pode gerar estalos.")
    if pcm.get("loop_boundary_jump", 0) > 0.02:
        warnings.append(f"Salto de amplitude nas pontas ({pcm['loop_boundary_jump']}): se for loop, pode estalar.")
    if meta.get("sample_rate_hz") not in (44100, 48000):
        warnings.append(f"Sample rate incomum ({meta.get('sample_rate_hz')} Hz); padrao recomendado e 44100 ou 48000 Hz.")
    return warnings


def main():
    parser = argparse.ArgumentParser(description="Analisa um arquivo de audio para desenvolvimento de jogos.")
    parser.add_argument("audio_path", help="Caminho do arquivo de audio")
    parser.add_argument("--silence-db", type=float, default=-50.0, help="Limiar de silencio em dBFS (padrao: -50)")
    parser.add_argument("--spectral", action="store_true", help="Ativa analise espectral via librosa")
    args = parser.parse_args()

    if not os.path.isfile(args.audio_path):
        print(json.dumps({"error": f"Arquivo nao encontrado: {args.audio_path}"}, ensure_ascii=False))
        sys.exit(1)

    if not shutil.which("ffprobe") or not shutil.which("ffmpeg"):
        print(json.dumps({"error": "ffmpeg e ffprobe precisam estar instalados no PATH."}, ensure_ascii=False))
        sys.exit(1)

    missing_libs = []
    if not shutil.which("ffmpeg-normalize"):
        missing_libs.append("ffmpeg-normalize")

    try:
        meta = probe_metadata(args.audio_path)
        loudness = measure_loudness_ffmpeg(args.audio_path)
        pcm, spectral = analyze_pcm(args.audio_path, args.silence_db, args.spectral, missing_libs)
        warnings = build_warnings(meta, loudness, pcm)

        report = {
            "metadata": meta,
            "loudness": loudness,
            "pcm": pcm or None,
            "spectral": spectral,
            "warnings": warnings,
            "missing_optional_libs": sorted(set(missing_libs)),
        }
        print(json.dumps(report, indent=2, ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()
