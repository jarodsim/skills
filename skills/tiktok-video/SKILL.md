---
name: tiktok-video
description: Cria e renderiza vídeos verticais (1080x1920, 30fps) para TikTok, Reels e Shorts em Remotion, com narração edge-tts e legendas palavra por palavra.
---

# Padrão de Produção de Vídeos Verticais (Remotion)

Sempre que o usuário solicitar a criação de um vídeo vertical, Shorts, Reels ou TikTok com narração e legendas dinâmicas em Remotion, siga rigorosamente este fluxo e estas especificações técnicas.

## 1. Especificações Técnicas Obrigatórias

- **Resolução:** `1080` (largura) × `1920` (altura) — proporção `9:16`.
- **Frame Rate:** `30` fps constante.
- **Formato de Saída:** `.mp4` (codec H.264 / AAC) salvo no diretório `out/`.
- **Safe Zone Externa da UI (Reels / TikTok / Shorts — `1080×1920`):**
  - Margem superior livre: mínimo `180 px` (`Y >= 180 px` — câmera, status bar e cabeçalho do app).
  - Margem inferior livre: mínimo `320 px` (recomendado `340 px`, ou seja `Y <= 1580–1600 px` — descrição, barra de áudio e controles inferiores).
  - Margem lateral livre: mínimo `80 px` à esquerda (`X >= 80 px`) e `140 px` à direita (`X <= 940 px` — botões de curtir/comentar/compartilhar).
  - **Área segura externa total:** `X: 80–940 px`, `Y: 180–1580 px` (até `1600 px` no limite mínimo).

## 2. Inicialização do Projeto e Dependências

Antes de codificar, verifique se já existe um projeto Remotion inicializado (`package.json` e `src/Root.tsx`):

- **Se o diretório estiver vazio ou sem projeto Remotion:** inicialize primeiro um projeto novo com `npx create-video@latest` (escolha template em branco/TypeScript) e confirme a criação de `package.json` e `src/Root.tsx`.
- **Pacotes Node.js obrigatórios** (verifique em `package.json` e instale localmente os que estiverem ausentes):
  - `remotion` (núcleo do framework)
  - `@remotion/captions` (paginação e sincronia de legendas estilo TikTok)
  - `@remotion/media-utils` (leitura de metadados e duração de áudio)
  - `@remotion/google-fonts` (tipografia de alto impacto, padrão: `Montserrat` peso `900`)
- **Ferramentas locais para geração de áudio e medição de duração (no ambiente local):**
  - `edge-tts` (em ambiente Python isolado, ex.: `venv`/`uv`) para narração neural em português (`pt-BR-AntonioNeural` ou `pt-BR-FranciscaNeural`) e captura de timestamps palavra por palavra.
  - `ffmpeg` e `ffprobe` para conversão e medição exata da duração em segundos.

## 3. Pipeline de Execução (Ordem Obrigatória)

### Etapa A: Roteiro, Geração de Áudio e Timestamps Palavra por Palavra

1. Divida o roteiro em blocos curtos e diretos (frases de impacto a cada `2` a `4` segundos).
2. **Atenção aos timestamps do `edge-tts`:** a flag `--write-subtitles` na CLI padrão do `edge-tts` costuma gerar legendas agrupadas por frase/bloco (e não palavra por palavra), o que impede o destaque sincronizado de cada palavra no `@remotion/captions`.
3. **Método recomendado (API Python com `WordBoundary`):** gere `public/audio/voiceover.mp3` e `src/data/captions.ts` simultaneamente capturando os eventos `WordBoundary` (convertendo `offset` e `duration` de ticks de 100 ns para milissegundos dividindo por `10_000`):

```python
import asyncio
import json
from pathlib import Path
import edge_tts

TEXT = "Seu roteiro curto e direto aqui."
VOICE = "pt-BR-AntonioNeural"  # ou "pt-BR-FranciscaNeural"

async def generate():
    Path("public/audio").mkdir(parents=True, exist_ok=True)
    Path("src/data").mkdir(parents=True, exist_ok=True)

    communicate = edge_tts.Communicate(TEXT, VOICE, boundary="WordBoundary")
    captions = []

    with open("public/audio/voiceover.mp3", "wb") as audio_file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_file.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start_ms = round(chunk["offset"] / 10_000)
                end_ms = round((chunk["offset"] + chunk["duration"]) / 10_000)
                prefix = "" if not captions else " "
                captions.append({
                    "text": f"{prefix}{chunk['text']}",
                    "startMs": start_ms,
                    "endMs": end_ms,
                    "timestampMs": start_ms,
                    "confidence": 1,
                })

    ts_content = (
        "import type { Caption } from '@remotion/captions';\n\n"
        f"export const captions: Caption[] = {json.dumps(captions, ensure_ascii=False, indent=2)};\n"
    )
    Path("src/data/captions.ts").write_text(ts_content, encoding="utf-8")

asyncio.run(generate())
```

   - *Alternativa via `.vtt`:* se optar por usar um `.vtt` pré-existente, valide obrigatoriamente se cada cue corresponde a uma única palavra (e não a uma frase inteira) antes de converter para o array tipado `Caption[]` (`{ text, startMs, endMs, timestampMs, confidence }`).
4. Meça a duração exata do áudio com `ffprobe`:
   ```bash
   ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 public/audio/voiceover.mp3
   ```
   Converta para frames adicionando `0,5 s` (`15` frames) de respiro final:
   ```ts
   durationInFrames = Math.ceil(duracaoEmSegundos * 30) + 15;
   ```

### Etapa B: Arquitetura de Componentes

Estruture o código seguindo esta separação:
- `src/components/TikTokCaptions.tsx`:
  - Utiliza `createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds: 1200 })`.
  - Renderiza o bloco de texto no terço inferior (`bottom: 340px`, respeitando a Safe Zone Externa), centralizado, em `UPPERCASE`, fonte `Montserrat` (`900`), tamanho `64px` a `76px`.
  - Estilo visual: texto branco (`#FFFFFF`) com contorno preto espesso (`WebkitTextStroke: '3px #000000'`, `paintOrder: 'stroke fill'`) e sombra projetada.
  - Palavra ativa no frame atual: destaque visual em amarelo vibrante (`#FFE600`) ou pílula de fundo (`#FF0050` / `#2563EB`) com escala animada via `spring()` (`1.0` → `1.12`).
- `src/components/DynamicBackground.tsx`:
  - Nunca deixe o fundo estático por mais de `3` segundos. Alterne cenas via `<Sequence>` ou aplique movimento contínuo (`interpolate` em `scale` de `1.0` para `1.08` — efeito Ken Burns) sobre imagens, vídeos B-roll ou cards visuais/gráficos animados.
- `src/compositions/<NomeDoVideo>.tsx`:
  - Combina `<DynamicBackground />`, `<Audio src={staticFile('audio/voiceover.mp3')} volume={1} />`, trilha sonora opcional em `volume={0.12}` com `loop`, e `<TikTokCaptions />` na camada superior (`zIndex: 10`).

### Etapa C: Registro e Renderização

1. Registre a composição em `src/Root.tsx` com `width={1080}`, `height={1920}`, `fps={30}` e o `durationInFrames` calculado a partir do áudio real.
2. Execute a renderização final via terminal:
   ```bash
   npx remotion render <CompositionId> out/<nome-do-arquivo>.mp4
   ```
3. Valide se o arquivo `.mp4` foi gerado sem erros de TypeScript, assets ausentes ou estouro de frames.

## 4. Regras de Qualidade e Restrições

- **Proibido** usar CSS transitions ou `@keyframes`; toda animação deve ser puramente declarativa usando `useCurrentFrame()`, `interpolate()` e `spring()`.
- **Proibido** definir durações fixas arbitrárias quando houver narração; a duração total da composição deve sempre derivar da duração real do áudio gerado.
- Sempre envolva componentes visuais em `<AbsoluteFill>` e use `staticFile()` para referenciar arquivos dentro de `public/`.
