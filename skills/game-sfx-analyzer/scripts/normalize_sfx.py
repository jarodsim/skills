#!/usr/bin/env python3
"""Limpa silencio, converte canais/sample-rate e normaliza LUFS de efeitos sonoros para jogos."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


CODEC_MAP = {
    ".wav": "pcm_s16le",
    ".ogg": "libvorbis",
    ".mp3": "libmp3lame",
    ".flac": "flac",
}


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def main():
    parser = argparse.ArgumentParser(description="Normaliza e prepara SFX para engines de jogos.")
    parser.add_argument("input_path", help="Arquivo de audio de entrada")
    parser.add_argument("--output", required=True, help="Arquivo de audio de saida (.wav, .ogg, .mp3, .flac)")
    parser.add_argument("--target-lufs", type=float, default=-16.0, help="Loudness alvo em LUFS (padrao: -16.0)")
    parser.add_argument("--true-peak", type=float, default=-1.0, help="True Peak maximo em dBTP (padrao: -1.0)")
    parser.add_argument("--trim-silence", action="store_true", help="Remove silencio morto no inicio e no fim")
    parser.add_argument("--silence-db", type=float, default=-50.0, help="Limiar para trim de silencio (padrao: -50)")
    parser.add_argument("--mono", action="store_true", help="Converte para 1 canal (recomendado para SFX 3D)")
    parser.add_argument("--sample-rate", type=int, default=44100, help="Sample rate de saida (padrao: 44100)")
    args = parser.parse_args()

    if not os.path.isfile(args.input_path):
        print(json.dumps({"error": f"Arquivo nao encontrado: {args.input_path}"}, ensure_ascii=False))
        sys.exit(1)

    if not shutil.which("ffmpeg"):
        print(json.dumps({"error": "ffmpeg precisa estar instalado no PATH."}, ensure_ascii=False))
        sys.exit(1)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ext = out_path.suffix.lower()
    codec = CODEC_MAP.get(ext, "pcm_s16le")

    tmp_wav = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp_wav.close()

    try:
        # Etapa 1: Pre-processamento (trim de silencio, DC offset via highpass suave, mono e sample rate)
        filters = ["highpass=f=20"]
        if args.trim_silence:
            thr = f"{args.silence_db}dB"
            filters.append(
                f"silenceremove=start_periods=1:start_threshold={thr}:detection=peak,"
                f"areverse,"
                f"silenceremove=start_periods=1:start_threshold={thr}:detection=peak,"
                f"areverse"
            )

        pre_cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-i", args.input_path,
            "-af", ",".join(filters),
            "-ar", str(args.sample_rate),
        ]
        if args.mono:
            pre_cmd.extend(["-ac", "1"])
        pre_cmd.extend(["-c:a", "pcm_f32le", tmp_wav.name])

        pre_res = run_cmd(pre_cmd)
        if pre_res.returncode != 0:
            raise RuntimeError(f"Erro no pre-processamento ffmpeg: {pre_res.stderr.strip()}")

        # Etapa 2: Normalizacao de Loudness (usa ffmpeg-normalize se disponivel, senao fallback para ffmpeg)
        ffmpeg_norm_bin = shutil.which("ffmpeg-normalize")
        if ffmpeg_norm_bin:
            engine = "ffmpeg-normalize"
            norm_cmd = [
                ffmpeg_norm_bin,
                tmp_wav.name,
                "-o", str(out_path),
                "-f",
                "-t", str(args.target_lufs),
                "-tp", str(args.true_peak),
                "-ar", str(args.sample_rate),
                "-c:a", codec,
            ]
        else:
            engine = "ffmpeg-loudnorm-fallback"
            norm_cmd = [
                "ffmpeg", "-y", "-v", "error",
                "-i", tmp_wav.name,
                "-af", f"loudnorm=I={args.target_lufs}:TP={args.true_peak}:LRA=11",
                "-ar", str(args.sample_rate),
                "-c:a", codec,
                str(out_path),
            ]

        norm_res = run_cmd(norm_cmd)
        if norm_res.returncode != 0:
            raise RuntimeError(f"Erro na normalizacao ({engine}): {norm_res.stderr.strip()}")

        print(json.dumps({
            "status": "ok",
            "engine": engine,
            "input": args.input_path,
            "output": str(out_path),
            "settings": {
                "target_lufs": args.target_lufs,
                "true_peak_dbtp": args.true_peak,
                "trim_silence": args.trim_silence,
                "mono": args.mono,
                "sample_rate_hz": args.sample_rate,
                "codec": codec,
            },
        }, indent=2, ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        sys.exit(1)
    finally:
        if os.path.exists(tmp_wav.name):
            os.unlink(tmp_wav.name)


if __name__ == "__main__":
    main()
