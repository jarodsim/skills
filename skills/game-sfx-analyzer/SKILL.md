---
name: game-sfx-analyzer
description: Analisa, valida e normaliza efeitos sonoros (SFX) e ambientes para jogos. Use sempre que o usuario enviar arquivos de audio (.wav, .ogg, .mp3, .flac) ou pedir inspecao tecnica, verificacao de loop, corte de silencio, checagem de clipping ou ajuste de volume (LUFS).
---

# Game SFX Analyzer

Use esta skill para inspecionar e tratar arquivos de audio de jogos de forma deterministica. Nao escreva scripts Python ou comandos FFmpeg avulsos do zero quando os scripts fixos desta skill atenderem a tarefa.

## 1. Ambiente e Dependencias

Antes da primeira execucao, verifique se o ambiente virtual da skill existe em:
`.agents/skills/game-sfx-analyzer/.venv/bin/python`

Requisitos do sistema:
- `ffmpeg` e `ffprobe` instalados no PATH.

Bibliotecas Python recomendadas (instaladas no `.venv` da skill):
- `numpy` e `soundfile`: leitura rapida de amostras para detectar clipping, silencio morto, DC offset e emenda de loop.
- `librosa`: analise espectral (centroide de frequencia, ataque/onset e textura/ruido).
- `ffmpeg-normalize`: normalizacao precisa de loudness (LUFS) em dois passos.

Se o `.venv` nao existir ou o JSON de analise listar bibliotecas ausentes em `missing_optional_libs`, informe o usuario e ofereca executar:
```bash
python3 -m venv .agents/skills/game-sfx-analyzer/.venv
.agents/skills/game-sfx-analyzer/.venv/bin/pip install -r .agents/skills/game-sfx-analyzer/requirements.txt

```

Se o ambiente virtual nao estiver disponivel, execute os scripts com `python3` do sistema (o script degradara com seguranca para `ffprobe`/`ffmpeg`).

## 2. Fluxo de Trabalho

### Passo A: Analise Tecnica e Acustica

Sempre execute primeiro:

```bash
.agents/skills/game-sfx-analyzer/.venv/bin/python .agents/skills/game-sfx-analyzer/scripts/analyze_sfx.py "<caminho_do_audio>" --spectral

```

* Omita `--spectral` apenas em triagens em lote que precisem de velocidade maxima.
* Leia o JSON retornado em `stdout`.

### Passo B: Diagnostico para Jogos

Avalie os dados do JSON usando estes limites padrao:

* **Clipping:** `clipping_samples` acima de `0` ou `true_peak_dbtp` acima de `-1.0` indica risco de distorcao.
* **Latencia de disparo (SFX):** `leading_silence_ms` acima de `20` ms causa atraso perceptivel no jogo. Recomende trim.
* **Cauda morta:** `trailing_silence_ms` acima de `150` ms desperdiça memoria e canais de audio.
* **DC Offset:** `dc_offset` acima de `0.01` pode gerar estalos ao iniciar ou parar o som.
* **Loop perfeito (ambientes):** `loop_jump` acima de `0.02` indica risco de estalo (click) na virada do loop.
* **Canais:** SFX 3D posicionais (passos, portas, impactos) devem ser **Mono (1 canal)**. Ambientes e musica devem ser **Estereo (2 canais)**.
* **Volume alvo (LUFS):**
* SFX de destaque / impactos: `-14` a `-12` LUFS (True Peak `-1.0` dBTP).
* SFX gerais / UI: `-16` LUFS (True Peak `-1.0` dBTP).
* Ambientes / fundo: `-24` a `-20` LUFS (True Peak `-1.5` dBTP).


* **Perfil espectral (quando `librosa` estiver ativo):**
* `spectral_centroid_hz` abaixo de `1000` Hz: som grave/abafado. Acima de `3500` Hz: som agudo/estridente.
* `first_onset_ms`: indica o instante real do impacto principal do efeito.



### Passo C: Correcao e Exportacao (somente quando solicitado)

Use o script fixo de normalizacao para corrigir problemas detectados. Nunca sobrescreva o arquivo original sem permissao explicita.

```bash
.agents/skills/game-sfx-analyzer/.venv/bin/python .agents/skills/game-sfx-analyzer/scripts/normalize_sfx.py \
  "<entrada>" \
  --output "<saida>" \
  --target-lufs -16 \
  --true-peak -1.0 \
  --trim-silence \
  --mono \
  --sample-rate 44100

```

* Use `--mono` apenas para efeitos 3D posicionais.
* Use `--trim-silence` apenas para one-shots (evite em loops ja cortados na medida).
* Apos gerar o arquivo corrigido, rode `analyze_sfx.py` na saida para validar o resultado.

## 3. Formato da Resposta ao Usuario

Apresente sempre:

1. Resumo objetivo das metricas principais (formato, canais, duracao, LUFS, True Peak, silencios).
2. Lista direta de problemas encontrados (`warnings`) e se o som esta pronto para entrar na engine.
3. Proposta concreta de correcao (ex.: cortar silencio inicial, converter para mono, ajustar LUFS).
