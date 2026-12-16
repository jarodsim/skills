# Etapa 5 — Cor, Efeitos Ópticos, Áudio & Export

Fonte única da verdade para a **paleta HEX**, **arco cromático do clímax**, **efeitos ópticos/camera shake**, **política de áudio Clean Studio** e **especificações de exportação** no After Effects, CapCut e Remotion.

## Entradas Necessárias do Usuário

1. **Editor alvo:** `After Effects`, `CapCut` ou `Remotion`.
2. **Cor de acento desejada:** padrão **Crimson Neon (`#FC416A`)** ou variação adaptada ao gênero (ex.: Electric Cyan `#38BDF8`, Toxic Emerald `#34D399`, Solar Amber `#F59E0B`).
3. **Timestamps das seções** (Intro, Build-Up, Clímax, Break, Refrão, Outro) + gênero/densidade da música.
4. **Preferência de áudio:** confirmar **Clean Studio (`0 SFX`, padrão fiel)** ou **Micro-SFX ultra-sutil** (apenas para faixas minimalistas/calmas).

---

## Parte A — Paleta HEX & Arco Cromático (Fonte Única)

Mantenha o preto ancorado (`0–2%`) sem LUTs lavadas:

| Elemento | HEX de Referência | Uso / Comportamento |
|---|---|---|
| **Void / Vignette Externa** | `#010003` a `#06050A` | Bordas superior/inferior e cantos |
| **Fundo do Editor** | `#100F14` a `#16131E` | Canvas principal de código e terminal |
| **Cards / IntelliSense / Modal** | `#191925` a `#242230` (borda `1 px` `#3B384A`) | Popups, Watch toasts e modal de clímax |
| **Ambient Rim Glow (Top-Left)** | `#230D17` → `#4B1428` / `#FC285F` (`Screen`) | Halo difuso de tensão por seção |
| **Acento Principal (Cursor / Aba / Tensão)** | `#FC416A` (secundário `#F96889`) | Cursor bloco, aba ativa, palavras de dor/clímax |
| **Keywords (`async`, `function`, `await`)** | `#E4BCFF` / `#D7B8FC` | Lavanda pastel-neon |
| **Métodos / Funções (`put`, `outOf`, `take`, `tellMe`)** | `#B4CDFD` / `#BAD3FE` | Azul pervinca claro |
| **Variáveis / Parâmetros (`me`, `my`, `voice`, `feeling`)** | `#A2FAF1` / `#AEF4E5` | Ciano / Menta gelo |
| **Comentários & Sucesso (`// ...`, `COMPLETE`, `resolved`, `✓`)** | `#A4EFC5` / `#7CE8C0` / `#A7F5D6` | Verde menta / Esmeralda luminoso |
| **Chaves `{}` / Números / Constantes** | `#ECB16E` / `#F9C389` / `#D1965E` | Âmbar / Laranja dourado |
| **Ghost Text / Números de Linha** | `#6E7280` (gutter `#565466`) | Autocomplete inativo e referências |
| **Arco Cromático do Modal de Clímax** | **Âmbar `#F5A664`/`#FFE0AA`** (`0–30%`) → **Carmesim `#F8729A`/`#FC416A`** (`30–99%`) → **Esmeralda `#7CE8C0`** (`100%`, snap `2 f`) | Narrativa esforço → limite → resolução |

---

## Parte B — Receitas de Efeitos Ópticos & Camera Shake

### 1. Optical Bloom / Neon Cursor Glow
- **After Effects:** *Adjustment Layer global:* **Deep Glow** (`Radius: 140`, `Exposure: 0.60`, `Threshold: 58%`, `Gamma: 1.0`) — ou **Glow nativo** duplo (`Threshold 60% / Radius 24 / Intensity 0.45` + `Threshold 70% / Radius 95 / Intensity 0.22`). *Cursor:* `Drop Shadow` (`#FC416A`, `Distance 0`, `Softness 32`, `Opacity 90%`) + `Glow` (`Radius 45`, `Intensity 0.8`).
- **CapCut:** Camada de Ajuste → *Glow / Brilho* (`Intensidade: 20`, `Alcance: 40`, `Limite: 60`).
- **Remotion:** Cursor com `boxShadow: '0 0 18px #FC416A, 0 0 42px rgba(252,65,106,0.55)'`; palavras ativas com `textShadow: '0 0 14px currentColor'`.

### 2. Shallow Depth of Field (Desfoque de Lente)
- **Objetivo:** Faixa focal central (`Y = 35%–68%`) 100% nítida; barra de abas no topo e linhas roladas desfocam suavemente (`3–6 px`).
- **After Effects:** Na Câmera 3D, `Depth of Field = On`, `Aperture = 50–65 px`, `Blur Level = 100%`, `Focus Distance` travado na linha ativa (ou `Camera Lens Blur` com mapa de gradiente vertical, `Blur Radius 6–10 px`).
- **CapCut:** Camada de Ajuste → *Desfoque de Inclinação (Tilt-Shift)* (`Intensidade: 16–22`, faixa central limpa).
- **Remotion:** `filter: blur(...)` progressivo (`0 px` na linha ativa, `1.5–4 px` nas linhas distantes e no header).

### 3. Subtle Chromatic Aberration (Lente, não Glitch)
- **Regra:** Apenas `1–2 px` radiais nas bordas desfocadas; centro do texto 100% limpo.
- **After Effects:** `VR Chromatic Aberration` (`Red: +1.5`, `Green: 0`, `Blue: -1.5`, `Falloff Distance: 45%`).
- **CapCut:** *Aberração Cromática* (`Intensidade: 5–8`, `Desfoque: 0`).
- **Remotion:** `textShadow: '-1px 0 rgba(0,255,255,0.22), 1px 0 rgba(255,0,80,0.22)'` apenas no header/elementos fora de foco.

### 4. Ambient Top-Left Rim Glow + Vignette Profunda
- **Curva padrão do Rim Glow (`Opacity`):** Intro `0%` → Ponte `8%` → Build-Up `18%` → Clímax **`28%`** → Break `14%` → Refrão `20%` → Terminal `10%`.
- **After Effects:** Solid `1080×1920` `#FC285F` com máscara elíptica no canto superior esquerdo (`Feather: 420 px`, Blend `Screen`) + Vignette Solid `#010003` com máscara invertida (`Feather: 320 px`, `Opacity: 75%`).
- **CapCut:** Overlay de gradiente radial vermelho no canto superior esquerdo em modo *Tela (Screen)* (`0% → 28% → 10%`) + Ajuste *Vinheta: +48*.
- **Remotion:** `radial-gradient(circle at 8% 10%, rgba(252,40,95,var(--glow)), transparent 55%)` + overlay de vignette radial `#010003`.

### 5. Progressive Camera Shake (Exclusivo do Clímax)
- **Curva padrão (`1080×1920`):** `0 px` fora do clímax → início `6 px` → metade `10 px` → últimos 25% **`16–18 px`** (`±1.5°` roll) → Hold **`0 px`** em `1 frame` no Snap-to-Green.
- **After Effects:** `Slider Control` (`shakeAmp`) no Null da câmera + expressão na `Position`: `wiggle(12, effect("shakeAmp")("Slider"))`.
- **CapCut:** *Agitação (Shake)* apenas no clímax em 3 subclipes crescentes (`Intensidade 6 → 11 → 18`, `Velocidade 60`), cortado a seco no break.
- **Remotion:** `noise2D('x', frame * 0.35, 0) * shakeAmp` com `shakeAmp` zerado imediatamente para `frame >= resolveFrame`.

---

## Parte C — Áudio, Política Anti-Poluição de SFX & Export

1. **Integridade Musical:** Mantenha velocidade `100%` e pitch `0 semitons` (salvo pedido explícito). Aplique micro fade-in de `15–30 ms` (`0.5–1 f`) no `00:00.00` para evitar clique digital.
2. **Política de SFX por Densidade Musical:**
   - **Músicas densas (Rock, Metal, Pop pesado, Trap, EDM):** **`0 SFX`** (fidelidade total ao estudo de caso). Cliques mecânicos e whooshes competem com `2–8 kHz` da música e degradam o acabamento.
   - **Músicas minimalistas/calmas (Piano solo, Violão, Lo-fi suave — *variação opcional*):** somente se o usuário pedir, use no máximo 2 micro-SFX entre **`-24 dB` e `-30 dB` abaixo da faixa**: soft switch abafado (Low-Pass `3.5 kHz`, `0.05 s`) apenas nos aceites de `Tab` e soft sub-thump (`60–90 Hz`, `-22 dB`) na abertura do modal. Nunca clique letra por letra.
3. **Preservação dos Silêncios Naturais:** Jamais comprima a ponto de levantar ruído de fundo nos breaks; o silêncio natural é o que potencializa o Snap-to-Green + Shake = `0`.
4. **Fade-Out Final:** Aplique **fade-out exponencial/logarítmico de `1.2–1.6 s`** sobre o hold do terminal, atingindo silêncio total `0.1–0.2 s` antes do último frame.
5. **Especificações de Exportação (Reels / Shorts / TikTok):**
   - **Vídeo:** `.mp4`, H.264 High Profile L4.2, `1080×1920`, `30 fps` (ou `60 fps`), `yuv420p`, `bt709`, `12–16 Mbps` (VBR 2-pass para evitar banding nos fundos escuros `#06050A`).
   - **Áudio:** AAC-LC, `44.1 kHz` ou `48 kHz`, Estéreo, `320 kbps`, Loudness integrado alvo **`-14 LUFS`** (ou RMS médio `-16` a `-18 dBFS`), True Peak máximo **`-1.0 dBTP`**.

---

## Formato Exato da Saída

```markdown
## 1. Paleta HEX Aplicada (Personalizada ou Padrão)
<tabela de tokens + arco cromático do clímax>

## 2. Pilha de Camadas & Efeitos (<editor>)
<ordem exata de baixo para cima + parâmetros numéricos>

## 3. Curva de Keyframes (Rim Glow %, Camera Shake px & Áudio)
| Timestamp | Seção | Rim Glow (%) | Shake (px) | Diretriz de Áudio / Dinâmica |
|---|---|---|---|---|

## 4. Checklist de Export (Vídeo + Áudio)
- Codec, resolução, fps, bitrate, LUFS e True Peak.
```

## Exemplos do Estudo de Caso (`lp_givenup.mp4`)

### Exemplo 1 — Progressão Medida de Cor & Rim Glow
- `01.00 s` (Intro): Canto TL `#06050A` (`redGlow = 0.00`), sintaxe fria + cursor `#FC416A`.
- `11.00 s` (Build-Up): `redGlow = 6.17`, brilho carmesim começa a aquecer o canto superior esquerdo.
- `17.50 s` (Início do Grito): Canto TL `#230D17` (`redGlow = 10.76`), modal abre em âmbar `#FFE0AA` / `#F5C8A7`.
- `27.50 s` (Meio do Grito): `redGlow = 11.40`, modal migra para rosa-carmesim `#F8729A` (`26.165 px` vibrantes).
- `34.27 s` (Payoff): `redGlow` cai bruscamente (`10.3 → 6.6`), modal explode em verde esmeralda `#7CE8C0` e shake vai a `0`.
- `58.50 s` (Terminal): Canto TL `#250F1A` (`redGlow = 5.28`), `#B4C9F7` (`Screams: 1`) e `#A7F5D6` (`Held: 17.20 s`).

### Exemplo 2 — Perfil de Áudio Medido (*Clean Studio*, `0 SFX`)
- **Faixa:** `60.00 s` exatos em `99.86 BPM` (`100%` velocidade, pitch `0`), RMS médio `-17.97 dBFS`, pico `-5.61 dBFS` (pós-recompressão HE-AAC).
- **Dinâmica preservada:** Ponte `-17.5 dBFS` → Grito pt.1 `-20.5 dBFS` (queda natural dos graves) → Retorno bateria em `26.5 s` (`-17.8 dBFS`) → Break em `34.50 s` (`-35.6 dBFS`, zero SFX) → Fade-out exponencial `58.20–59.80 s` (`-19.2 dB` → `-36.2 dB` em `58.5 s` → `-48.0 dB` em `59.0 s` → `-73.6 dB` em `59.5 s` → silêncio em `59.9 s`).

## Erros Comuns

- **Adicionar grain pesado ou scanlines CRT:** o estilo de referência tem ruído quase nulo (`std dev = 0.51`); texturas pesadas destroem a nitidez da fonte fina após compressão mobile.
- **Estourar o Bloom (`Intensity > 1.2`) ou usar fundo cinza (`#282C34`):** tira o contraste cinematográfico e prejudica leitura rápida.
- **Aberração cromática `> 4 px` no texto central:** gera fadiga visual e quebra o aspecto clínico.
- **Colocar SFX de teclado mecânico em rock/pop ou cortar o áudio seco no fim:** polui o espectro agudo e cria encerramento abrupto.
- **Exportar com bitrate baixo (`< 8 Mbps`) ou picos `> -1.0 dBTP`:** causa banding visível nos gradientes escuros e distorção no encoder das plataformas.
