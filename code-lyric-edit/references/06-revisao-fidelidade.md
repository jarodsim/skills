# Etapa 6 — Revisão de Fidelidade (Auditoria 0–10)

Avalia um vídeo pronto ou rascunho em relação à assinatura *Code-Editor Kinetic Lyric Edit*, atribuindo nota ponderada de `0.0` a `10.0` com diagnóstico objetivo baseado em medições reais e lista priorizada de ajustes (`P0`, `P1`, `P2`) com timestamps exatos.

## Entradas Necessárias do Usuário

1. **Vídeo do usuário** (caminho para `.mp4` ou `.mov` — recomendado para auditoria técnica completa) **OU** screenshots / descrição da timeline.
2. **Editor utilizado** (`After Effects`, `CapCut` ou `Remotion`) para que cada correção traga parâmetros aplicáveis diretamente.
3. **Variações intencionais** (opcional: informar se trocou propositalmente cor de acento, linguagem ou tipo de widget de clímax).

---

## Regra Anti-Alucinação (Obrigatória)

- **Nunca** invente, estime ou fabrique valores numéricos de resolução, `fps`, bitrate, `dBFS`, `LUFS`, amplitude de shake ou timestamps que não tenham sido medidos diretamente no arquivo fornecido.
- **Quando receber apenas descrição de timeline ou imagens estáticas (sem arquivo de vídeo/áudio):** avalie somente os pilares aplicáveis à evidência recebida e marque explicitamente as medições técnicas (resolução, fps, bitrate, níveis de áudio em dBFS/LUFS, presença de SFX e sincronia frame a frame) como **`Não verificado (sem arquivo de vídeo)`**.

---

## Procedimento de Auditoria Técnica (Quando Houver Arquivo de Vídeo)

Execute as inspeções abaixo em um diretório temporário (ex.: `/tmp/edit_audit`) antes de pontuar:

### 1. Metadados de Vídeo e Áudio (`ffprobe`)
```bash
ffprobe -v error -show_format -show_streams -print_format json "<caminho_do_video.mp4>"
```
Verifique: resolução (`1080×1920` / `9:16`), `r_frame_rate` (`30/1` ou `60/1`), `duration`, `bit_rate`, `pix_fmt` (`yuv420p`), `color_space` (`bt709`), codec de áudio, `sample_rate` e `channels`.

### 2. Níveis de Áudio, Loudness e Detecção de Silêncios (`ffmpeg`)
```bash
# Pico e volume médio (dBFS)
ffmpeg -i "<caminho_do_video.mp4>" -vn -af "volumedetect" -f null -

# Loudness integrado (LUFS) e True Peak (dBTP)
ffmpeg -i "<caminho_do_video.mp4>" -vn -af "ebur128=peak=true" -f null -

# Estatísticas detalhadas por canal (RMS / Peak)
ffmpeg -i "<caminho_do_video.mp4>" -vn -af "astats=metadata=1:reset=0" -f null -

# Detectar silêncios/breaks e conferir fade-out final
ffmpeg -i "<caminho_do_video.mp4>" -vn -af "silencedetect=noise=-25dB:d=0.2" -f null -
```

### 3. Extração de Frames para Inspeção Visual (`ffmpeg`)
```bash
mkdir -p /tmp/edit_audit/overview /tmp/edit_audit/bursts

# Visão geral a 1 fps (estrutura, ritmo, Safe Zone, cores e terminal)
ffmpeg -y -i "<caminho_do_video.mp4>" -vf "fps=1" /tmp/edit_audit/overview/sec_%03d.png

# Inspeção cirúrgica a 10 fps nos momentos-chave:
# (a) Gancho inicial (00:00 a 00:03)
ffmpeg -y -ss 0 -t 3 -i "<caminho_do_video.mp4>" -vf "fps=10" /tmp/edit_audit/bursts/hook_%03d.png

# (b) Entrada/Payoff do clímax (ajustar <T_CLIMAX> e <T_PAYOFF> conforme o vídeo)
ffmpeg -y -ss <T_CLIMAX> -t 3 -i "<caminho_do_video.mp4>" -vf "fps=10" /tmp/edit_audit/bursts/climax_%03d.png
ffmpeg -y -ss <T_PAYOFF> -t 3 -i "<caminho_do_video.mp4>" -vf "fps=10" /tmp/edit_audit/bursts/payoff_%03d.png

# (c) Terminal e encerramento (últimos 4 segundos)
ffmpeg -y -sseof -4 -i "<caminho_do_video.mp4>" -vf "fps=10" /tmp/edit_audit/bursts/outro_%03d.png
```
Inspecione visualmente os frames extraídos para checar: cortes secos, inclinação/movimento 3D, DoF nas bordas, bloom/legibilidade, Safe Zone externa (`X: 80–940 px`, `Y: 180–1580 px`), Zona Focal Nobre (`Y = 38%–64%`), `•` → `×`, `tabular-nums` e hold do payoff.

---

## Rubrica Ponderada (Total = `10.0` pontos)

| Pilar | Peso | Critério para Nota Máxima | Penalidades Típicas |
|---|---:|---|---|
| **P1. Continuidade Zero-Cut & Câmera 3D** | `2.0` | Zero cortes secos; câmera 3D viva com tilt (`±1.5°–2.5°`), push-in inicial, tracking do cursor e tilt inversion nos scrolls. | `-1.0` se tela 2D chapada estática; `-0.8` se usar transições genéricas (flash branco, glitch, whip pan). |
| **P2. Sincronia Vocal & Cinética de Digitação** | `2.0` | Digitação elástica presa às sílabas vocais (erro `< 2 frames`), holds com highlight pill + underline nas notas longas, pausas respeitadas. | `-1.0` se digitação linear/robótica desconectada da voz; `-0.5` se atraso sistemático `> 3 frames`. |
| **P3. Narrativa em Código & Micro-UI** | `1.5` | Sintaxe idiomática inteligente, IntelliSense com distratores irônicos coerentes, Watch toasts, `•` → `×`, aba de marca d'água diegética (`handle.env`). | `-0.8` se usar `console.log("letra")` literal; `-0.4` se colocar `@usuario` solto fora da UI. |
| **P4. Look Óptico, Cor, Bloom & DoF** | `1.5` | Fundo ultra-escuro (`#06050A–#100F14`), paleta harmônica limpa, bloom suave sem estourar, DoF desfocando topo/base, rim glow dinâmico, vignette forte, fonte monoespaçada nítida. | `-0.5` se faltar DoF ou vignette; `-0.5` se usar fonte proporcional ou bloom estourado/scanlines CRT. |
| **P5. Clímax, Escalada & Contraste Caos → Calma** | `2.0` | Widget de clímax evolutivo (com sub-revelações), shake crescente, arco cromático claro e **payoff seco** (snap cromático `2 f` + shake zerado no respiro) + terminal final. | `-1.0` se não houver contraste físico (shake constante ou ausente no clímax); `-0.5` se faltar hold legível (`12–18 f`) no payoff. |
| **P6. Áudio, Safe Zone & Acabamento Reels** | `1.0` | Áudio limpo sem poluição de SFX (`-14 LUFS` / `< -1.0 dBTP`), fade-out suave (`1.2–1.6 s`), zero texto importante fora da Safe Zone Externa (`X: 80–940 px`, `Y: 180–1580 px`). | `-0.5` se SFX de teclado poluir a mixagem; `-0.5` se texto crítico invadir a UI da plataforma. |

### Classificação Final
- **`9.0 – 10.0`:** Pronto para postar (Nível Referência)
- **`7.5 – 8.9`:** Muito próximo (Ajustes finos rápidos)
- **`5.0 – 7.4`:** Base boa, mas entrega cara de imitação (Corrigir `P0`s antes de postar)
- **`< 5.0`:** Desalinhado do estilo (Refazer estrutura principal)

---

## Formato Exato da Saída

```markdown
## Veredito Geral
- **Nota de Fidelidade:** `<X.X> / 10.0` — **Status:** `<Pronto / Ajustes Finos / Corrigir P0s / Refazer>`
- **Resumo em 2 linhas:** <ponto mais forte + principal gargalo atual>

## Telemetria Medida (ffprobe / ffmpeg)
- **Vídeo:** <resolução, fps, duração, bitrate — ou "Não verificado (sem arquivo de vídeo)">
- **Áudio:** <RMS/LUFS, True Peak, silêncios detectados — ou "Não verificado (sem arquivo de vídeo)">

## Scorecard por Pilar
| Pilar | Peso | Nota | Evidência (Timestamps) |
|---|---:|---:|---|
| 1. Continuidade Zero-Cut & Câmera 3D | 2.0 | | |
| 2. Sincronia Vocal & Digitação | 2.0 | | |
| 3. Narrativa em Código & Micro-UI | 1.5 | | |
| 4. Look Óptico, Cor, Bloom & DoF | 1.5 | | |
| 5. Clímax & Contraste Caos → Calma | 2.0 | | |
| 6. Áudio, Safe Zone & Acabamento Reels | 1.0 | | |

## Ajustes Priorizados (com Timestamps)
### P0 — Corrigir obrigatoriamente (quebram o estilo)
- `[MM:SS.s]` **Problema:** ... → **Como ajustar (<editor>):** ...

### P1 — Alto impacto visual (elevam para nível referência)
- `[MM:SS.s]` ...

### P2 — Polimento fino
- `[MM:SS.s]` ...
```

## Exemplo Baseado no Estudo de Caso (`lp_givenup.mp4`)

*Simulação de revisão de um rascunho que obteve nota `6.8 / 10.0`:*
- **`[00:00.0–00:03.0]` (P0 — Gancho & Câmera):** A tela está plana (`Roll = 0°`, sem push-in) e a primeira letra só surge em `00:03.4`. → **Ajuste (AE):** Adicione câmera 3D com `Roll = +1.3°`, push-in `100%→122%` em `00:00.7–00:01.2` e antecipe o corte do áudio em `2.5 s` (como em `lp_givenup.mp4`, onde `put` inicia em `00:00.90`).
- **`[00:17.0–00:34.2]` (P0 — Clímax sem Payoff):** O camera shake permaneceu constante (`10 px`) durante todo o grito e continuou tremendo após a troca para verde em `00:34.2`. → **Ajuste (AE/Remotion):** Faça rampa `6 → 10 → 18 px` nos últimos `3 s` e zere o shake em `1 frame` no exato frame do Snap-to-Green (`2 f`), mantendo `16 f` de hold imóvel antes de fechar.
- **`[00:56.4–01:00.0]` (P1 — Acabamento):** A aba manteve `•` após rodar o terminal e o áudio cortou seco em `59.9 s`. → **Ajuste:** Troque `•` por `×` no frame em que o terminal sobe (`T6`) e aplique fade-out exponencial de `1.5 s` a partir de `58.3 s`.

## Erros Comuns na Revisão

- **Feedback vago ("melhorar ritmo", "deixar mais bonito"):** toda crítica precisa de **timestamp exato + parâmetro numérico alvo** (ex.: "reduzir abertura do dropdown de `15 f` para `4 f` em `00:08.9`").
- **Punir variações flexíveis como erro:** trocar a linguagem (Python em vez de JS) ou a cor de acento (ciano em vez de carmesim) é permitido — penalize apenas o que fere as **regras inegociáveis**.
- **Avaliar sem checar Safe Zone Externa:** um código nítido no monitor 16:9 que desce além de `Y = 1580 px` será coberto pela interface do Reels/TikTok.
