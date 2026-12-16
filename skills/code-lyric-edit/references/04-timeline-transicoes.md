# Etapa 4 — Timeline Contínua 3D & Receitas de Transição (`T1–T6`)

Consolida o **Mapa Musical** e o **Roteiro de Código** em uma folha de produção contínua (zero cortes secos) e fornece as receitas paramétricas exatas das 6 transições diegéticas da assinatura no **After Effects**, **CapCut** e **Remotion**.

> Para a paleta HEX, intensidade do Ambient Rim Glow e parâmetros de Camera Shake, consulte a fonte única em [05-cor-efeitos-audio.md](05-cor-efeitos-audio.md). Para Safe Zone (`1080×1920`), siga `SKILL.md`.

## Entradas Necessárias do Usuário

1. **Mapa Musical** (Etapa 1) e **Roteiro de Código** (Etapa 2).
2. **FPS e Resolução do projeto:** padrão `30 fps`, `1080×1920` (canvas interno da IDE `1440×2400` para dar folga ao tilt 3D e ao shake).
3. **Software alvo:** `After Effects`, `CapCut` ou `Remotion`.

---

## Parte A — Construção da Timeline Contínua (Zero Hard Cuts)

1. **Orçamento de Continuidade:** Toda a timeline ocorre em **1 única cena 3D contínua**. Cada linha da tabela mestre representa um **bloco de evento** (`0.4–3.0 s` na digitação; sub-estados a cada `4–5 s` no clímax), jamais um corte seco.
2. **Digitação Elástica por Frase:**
   - Sílabas átonas/rápidas: `14–22 chars/s` (`~1.5–2 frames/char` a `30 fps`).
   - IntelliSense (`T3`): abrir após `1–3` caracteres digitados, manter aberto até a sílaba forte e aceitar com `Tab` no frame exato do ataque vocal.
   - Notas sustentadas: `0 chars/s` durante a sustentação, com **Highlight Pill + Underline** ativos até o fim da vogal.
   - Repetições literais: usar `T4` (`Ctrl+C` → Ghost-Text Overtype).
   - Hesitações/stutters: congelar propositalmente o cursor (hold de `0.5–0.9 s`) acompanhando o stutter vocal.
3. **Coreografia da Câmera 3D:**
   - **Zoom:** inicia em `100–105%`, faz push-in para `120–130%` em digitações fechadas e recua para `105–112%` em linhas largas, Watch toasts e terminal.
   - **Roll Z (Inclinação):** alterna suavemente entre `+1.3°/+2.2°` e `-1.5°/-2.5°` a cada scroll ou troca de estrofe (**Tilt Inversion**). Nunca deixe `0.0°` rígido por mais de `4 s`.
   - **Scrolls verticais (`T2`):** programe um scroll suave sempre **antes** de a linha ativa ultrapassar `Y = 65%` (`1248 px`), mantendo-a na **Zona Focal Nobre** (`Y = 38%–64%`).
4. **Escalada do Clímax & Payoff (`T5`):**
   - Dispare a abertura do modal na linha `await` (ou equivalente), programe `2` expansões verticais intermediárias (ex.: `WATCH` e `TESTS`) e amarre o **Snap-to-Green (`2 f`) + Shake = `0`** ao respiro exato da música, garantindo **`12–18 f` (`0.4–0.6 s`) de hold imóvel** antes do fechamento.

---

## Parte B — Biblioteca de Transições Diegéticas (`T1–T6`)

> **Regra:** Proibido usar transições genéricas de pack (flash branco, glitch VHS, zoom spin, whip pan borrado). As durações abaixo assumem `30 fps` (dobre em frames para `60 fps`, mantendo os mesmos tempos em segundos).

### `T1` — Opening Push-In & Cursor-Tracking 3D Camera
- **Timing & Easing:** Push-in inicial em `15 f` (`0.50 s`, Cubic Ease-Out); tracking contínuo do início ao fim.
- **Valores alvo (`1080×1920`):** Zoom `100% → 124%` (digitação próxima) → `105%` (linha completa); Roll Z `+1.3°` a `±2.5°`; Pitch X `4°–7°`; Yaw Y `-5°` a `+5°`.
- **After Effects:** Coloque a pré-comp da IDE (`1440×2400`) na comp master (`1080×1920`) como `3D Layer`. Crie `Camera (35mm, Depth of Field: On)` parenteada a um `Null 3D`. Anime `Position` do Null mantendo o cursor próximo de `(540, 920)` com keyframes por frase (`Easy Ease`, Influence `70%` no Speed Graph).
- **CapCut:** Importe o vídeo limpo da IDE em alta resolução (`1080p` ou `4K`); crie keyframes de `Escala` (`105% → 126%`), `Posição X/Y` e `Rotação` (`+1.5° → -1.8°`) nos timestamps das frases com curva **Saída Suave 3 (Ease Out 3)**.
- **Remotion:** Envolva a cena em `<div style={{ perspective: 1200 }}>`; calcule `camX`, `camY`, `zoom` e `rollZ` via `interpolate()` com `Easing.out(Easing.cubic)` aplicados em `translate3d(...) rotateX(...) rotateY(...) rotateZ(...) scale(...)`.

### `T2` — Smooth Code-Scroll + 3D Tilt Inversion
- **Timing & Easing:** `8–14 f` (`0.27–0.47 s`), `Cubic Ease-Out` (arranque rápido, chegada sedosa sem quique).
- **After Effects:** Keyframe `Position Y` no grupo de linhas (`-120 px` a `-260 px` por scroll em 1080p; Speed Graph `20%` saída / `80%` chegada) + inversão simultânea de `Z Rotation` na câmera (ex.: `+1.8° → -2.0°`).
- **CapCut:** No ponto do scroll já presente no vídeo base, adicione keyframe de `Rotação` (`+1.8° → -1.8°`) e micro-impulso de `Escala` (`115% → 122% → 118%`) em `0.35 s`.
- **Remotion:** `spring({ frame: frame - startFrame, fps, config: { damping: 22, stiffness: 150, mass: 0.9 } })` somado ao `scrollOffsetY`, sincronizado a `rollZ`.

### `T3` — IntelliSense Pop & Tab-Accept (e Watch Toast)
- **Timing & Easing:**
  - *IntelliSense:* entrada `3–4 f` (`0.10–0.13 s`, Ease-Out) → hold `12–28 f` (`0.4–0.9 s`) → fechamento `2 f` (`0.067 s`) no frame exato da sílaba forte.
  - *Watch Toast inline:* entrada `4–6 f` (`0.13–0.20 s`, Ease-Out) → hold `1.0–1.5 s` → fade-out `4 f`.
- **After Effects:** Pré-comp do dropdown (`#191925`, borda `1 px #3B384A`, seleção `#2C3E66`, badge `Tab`). Entrada: `Opacity 0→100%`, `Position Y +10→0 px`, `Scale 97→100%`. No frame do `Tab`: keyframe `Hold` em `Source Text` completando o token + `Opacity 100→0%` no dropdown em `2 f`.
- **CapCut:** Overlay PNG transparente do dropdown/toast abaixo do cursor; entrada *Desvanecer (Fade In)* `0.1 s` e corte seco no frame do aceite.
- **Remotion:** `opacity = interpolate(frame, [open, open+3, accept, accept+2], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })` + `translateY` `10→0 px`.

### `T4` — `Ctrl+C` Selection → Ghost-Text Overtype
- **Timing & Easing:** Seleção azul `12–18 f` (`0.4–0.6 s`) → salto de linha (`2 f`) → texto fantasma (`#6E7280`, `55%` opacidade) aparece instantaneamente → cursor sobrepõe colorido letra a letra.
- **After Effects:** Shape retangular `#3B6FD8` (`Opacity 28%`) atrás da linha anterior; na linha nova, duas cópias alinhadas do texto (inferior `#6E7280`, superior com syntax colors + `Linear Wipe` ou `Range Selector` seguindo a posição X do cursor).
- **CapCut:** Duas camadas de texto alinhadas (cinza abaixo, colorida acima revelada com *Máscara Retângulo/Dividir* keyframada acompanhando o cursor).
- **Remotion:** `<span style={{ color: syntax }}>{full.slice(0, n)}</span><span style={{ color: '#6E7280' }}>{full.slice(n)}</span>`.

### `T5` — Climax Profiler Spring-Open + Dynamic Expand + Snap-to-Green + Dismiss
- **Timing & Easing:**
  1. **Execution Highlight + Open:** `6 f` (`0.20 s`, Cubic Ease-Out) — `>` vermelho no gutter + faixa `rgba(252,65,106,0.16)` na linha ativa; card entra com `Scale 94→100%`, `Opacity 0→100%`, `Y +18→0 px`.
  2. **Dynamic Height Expand (`WATCH` / `TESTS`):** `12–18 f` (`0.40–0.60 s`, Cubic Ease-Out) expandindo altura para baixo com `Opacity 0→100%` no novo bloco.
  3. **Snap-to-Green (Payoff):** **`2 f`** (`0.067 s` — 1 frame de transição + 1 frame em `#7CE8C0` pleno: `COMPLETE`, `resolved`, barras verdes, `4/4 passed`) + **Shake = `0` no mesmo frame**. Hold imóvel de **`16 f` (`0.53 s`)**.
  4. **Quick Dismiss:** `4 f` (`0.13 s`, Ease-In) — `Opacity 100→0%`, `Scale 100→96%`.
- **After Effects:** Pré-comp do modal com `Audio Spectrum` (Digital/Bars, ~`60` bandas), cronômetro linear `1.00x`, `Track Matte` retangular keyframado em `Scale Y` para as expansões e `Color Control` com keyframes `Hold` na virada para verde.
- **CapCut:** Renderize o modal em overlay com entrada `0.2 s` e saída `0.13 s`; aplique o efeito *Agitação/Shake* crescente e faça corte seco no efeito exatamente no frame do snap verde.
- **Remotion:** Use `useAudioData()` + `visualizeAudio()` (`@remotion/media-utils`), anime `maxHeight` via `interpolate(..., Easing.out(Easing.cubic))`, troque o tema de cor em `2 f` no `resolveFrame` e multiplique o shake por `frame < resolveFrame ? 1 : 0`.

### `T6` — Save State (`•` → `×`) + Terminal Drawer Slide-Up
- **Timing & Easing:** Troca `•` → `×` em `1 f` no início do slide; gaveta sobe em `18 f` (`0.60 s`, Cubic Ease-Out); linhas de saída aparecem a cada `6–12 f` (`0.2–0.4 s`); destaque final acende em `9 f` (`0.30 s`).
- **After Effects / CapCut / Remotion:** Painel inferior (`#100F14` + borda superior `1 px #2E2B3B`) deslizando `Y: +100% → 0%` enquanto o código acima sobe `~180 px` para permanecer visível.

---

## Formato Exato da Saída

```markdown
## Resumo da Timeline
- **Duração:** <XX.XX s> (<XXXX f> @ <fps> fps) | **Cortes secos:** 0
- **Curva de Glow Ambiente:** Intro `<X%>` → Build `<X%>` → Clímax `<X%>` → Break `<X%>` → Refrão `<X%>` → Outro `<X%>`

## Timeline Mestra (Bloco a Bloco)
| # | Timecode (s) | Frames | Seção | Ação de Código / UI | Transição (`T1–T6`) & Digitação | Câmera 3D (Zoom / Roll / Shake) | Glow & Cor |
|---|---|---|---|---|---|---|---|

## Folha Frame-a-Frame dos 3 Momentos Críticos
1. **Abertura (`00:00.0–00:03.0`):** <detalhamento frame/timestamp>
2. **Entrada + Payoff do Clímax:** <open, expansões, snap verde e dismiss>
3. **Entrada do Terminal & Fade-Out:** <slide-up, linhas e hold final>
```

## Exemplos do Estudo de Caso (`lp_givenup.mp4`)

### Exemplo 1 — Trecho da Timeline Mestra (`00:00.00–00:18.00` @ `30 fps`)
| # | Timecode (s) | Frames | Seção | Ação de Código / UI | Transição & Digitação | Câmera 3D (Zoom / Roll / Shake) | Glow & Cor |
|---|---|---|---|---|---|---|---|
| 1 | `00.00–00.70` | `0–21` | Intro | IDE aberta em `// LINKIN PARK - 008` / `async function givenUp() {`; cursor vermelho linha 3 | Hold `21 f` | Zoom `100%`, Roll `+1.3°`, Shake `0` | Glow `0%` (`#06050A`) |
| 2 | `00.70–01.95` | `21–59` | Ponte | Digita `put(me).out`; IntelliSense `outOf/output` em `01.50 s` | `T1` (`15 f`) + `T3` (`4 f`), `~14 ch/s` | Push-in `100→124%`, Pan cursor, Shake `0` | Glow `2%`, cursor `#FC416A` |
| 3 | `01.95–04.20` | `59–126` | Ponte | Tab aceita `outOf` (`2 f`); `(my.m` + `misery/memory` (`02.70 s`); Tab `03.50 s`; toast `me.requests 1` (`04.20 s`) | `T3` + hold `0.7 s` em `misery` | Pan dir. + Zoom-out `124→106%`, Shake `0` | Sublinhado `#FC416A` em `misery` |
| 4 | `05.40–09.70` | `162–291` | Ponte | Seleção azul linha 3 (`05.50 s`) → ghost text linha 5 (`06.20 s`) → `.again();` (`09.00 s`) + `me.requests 2` (`09.70 s`) | `T4` + `T3` silábico | Zoom `108→116%`, Roll `+1.5°`, Shake `0` | Glow `2%→8%` |
| 5 | `10.30–14.50` | `309–435` | Build | Scroll duplo (`10.30–10.47 s`) + `put(me)` / `.outOf(my.m\|isery);` com stutter freeze `12.50–13.30 s` | `T2` + freeze intencional `0.8 s` | Punch-in `126%`, Roll `-1.8°`, Shake `0` | Glow `12%→16%` |
| 6 | `14.50–16.95` | `435–509` | Build | `// f*cking misery` → `await voice.scream();` (`scream/speak` `16.45–16.93 s`) | `T3`, `18–20 ch/s` | Zoom `120%`, Roll `+1.6°`, Shake `0` | Glow `18%` |
| 7 | `17.00–17.20` | `510–516` | Clímax | `>` vermelho + faixa carmesim + Modal `PERFORMANCE` abre | `T5` open (`6 f`), timer linear | Tilt 3D `-2.0°`, **Shake inicia `6 px`** | Glow **`28%`**, modal **Âmbar `#F5A664`** |

### Exemplo 2 — Folhas Frame-a-Frame Reais (Profiler Open, Payoff & Terminal)
- **Entrada do Profiler (`16.93–17.20 s`):** `f508` (`16.933 s`) fecha `scream/speak` (`2 f`) → `f510` (`17.000 s`) acende `>` + faixa carmesim + inicia `PERFORMANCE` (`Opacity 0%`, `Y +18 px`) → `f516` (`17.200 s`) modal assentado (`6 f` Ease-Out), cronômetro `00:00.20 s`, shake `6 px`.
- **Expansões & Payoff (`21.63–35.00 s`):** `WATCH` expande em `21.63–22.03 s` (`12 f`); `TESTS` expande em `26.47–27.07 s` (`18 f`); `33.80–34.20 s` (`f1014–f1026`) pico de shake (`16–18 px`) e `4/4 passed` em `34.00 s`; **`34.20–34.27 s` (`f1026–f1028`, `2 f`) Snap-to-Green `#7CE8C0` + `COMPLETE/resolved` + `00:17.20 s` + Shake = `0`**; `34.27–34.80 s` (`16 f`) hold imóvel no silêncio `-35.6 dBFS`; `34.80–34.93 s` (`4 f`) dismiss rápido; `35.00 s` inicia `me.giveUp();`.
- **Terminal Slide-Up (`56.40–58.30 s`):** `f1692` (`56.400 s`) `sustain.js •` vira `sustain.js ×` e gaveta sobe (`T6`) → `f1710` (`57.000 s`, `18 f`) assentada em `> node sustain.js` → `f1715` (`57.167 s`) `Screams: 1` → `f1724` (`57.467 s`) `Held: 17.20 s` → `f1740–f1749` (`58.000–58.300 s`, `9 f`) `Chester Bennington` acende na caixa `#FC416A` (`14%`) com cursor piscando até `60.00 s`.

## Erros Comuns

- **Usar curvas lineares ou bounce exagerado:** o estilo exige `Cubic Ease-Out` limpo, com damping alto e quase zero quique.
- **Popups lentos (`15–20 f`) ou Snap-to-Green em crossfade longo:** micro-interações secas (`2–6 f`) e virada cromática em `2 f` definem o rigor técnico do estilo.
- **Esquecer margem no canvas 3D:** animar `1080×1920` diretamente em 3D expõe bordas vazias no tilt/shake; use pré-comp/canvas interno `1440×2400`.
- **Não segurar o payoff verde:** mantenha no mínimo `12–18 f` (`0.4–0.6 s`) de hold imóvel para leitura de `COMPLETE / resolved`.
