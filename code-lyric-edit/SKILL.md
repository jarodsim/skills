---
name: code-lyric-edit
description: Produz e revisa edits musicais verticais no estilo Code-Editor Kinetic Lyric Edit (IDE 3D sem cortes secos) para After Effects, CapCut e Remotion.
---

# Code-Editor Kinetic Lyric Edit

Skill modular para planejar, construir e auditar edits musicais verticais (`9:16`, `1080×1920`, `30 fps`) em plano-sequência 3D contínuo que traduzem trechos musicais em código-fonte estilizado dentro de uma IDE escura cinematográfica.

> **Nota sobre o estudo de caso:** Os parâmetros numéricos, durações em frames, paletas HEX e exemplos citados nesta skill foram extraídos por engenharia reversa de um vídeo de referência externo identificado como `lp_givenup.mp4` (*Linkin Park – Given Up*, 60 s, 30 fps, 99.86 BPM). Esse arquivo é apenas um estudo de caso de referência e **não** faz parte deste repositório.

## Regras Inegociáveis do Estilo

1. **Zero cortes secos (One-Take 3D):** Toda transição ocorre dentro da interface (scrolls, popups IntelliSense, expansão de modal, gaveta de terminal) ou por movimento contínuo de câmera 3D. Nunca use cortes secos nem transições genéricas (flash branco, glitch VHS, whip pan borrado, zoom spin).
2. **Sincronia vocal elástica:** A digitação segue as sílabas da voz (`14–22 chars/s` em passagens rápidas, aceite instantâneo via `Tab` na sílaba forte e pausa com highlight pill + sublinhado em notas sustentadas), nunca velocidade linear robótica.
3. **Código narrativo (nunca texto corrido):** Traduza versos em funções, métodos encadeados, comentários inline, distratores irônicos no IntelliSense e Watch toasts. Evite despejar a letra literal em `console.log("...")`.
4. **Clímax evolutivo + Payoff físico (`Snap-to-Green` + `Shake = 0`):** O clímax usa um widget de telemetria em tempo real com escalada de cor (âmbar → carmesim) e tremor de câmera crescente, encerrado por corte seco cromático (`2 frames`) para verde esmeralda + imobilidade total (`Shake = 0`) no respiro da música.
5. **Áudio limpo (*Clean Studio*):** **Zero SFX artificiais** em músicas densas (sem cliques de teclado mecânico, whooshes ou risers). Preserve os silêncios naturais e finalize com fade-out exponencial (`1.2–1.6 s`).
6. **Look óptico consistente:** Fundo ultra-escuro (`#06050A–#100F14`), fonte monoespaçada limpa (`JetBrains Mono`), bloom suave sem estourar, Depth of Field raso, aberração cromática contida (`1–2 px`), Ambient Rim Glow dinâmico e vignette profunda.

## Fonte Única da Verdade — Safe Zone (`1080×1920`)

Distinga sempre duas camadas de enquadramento vertical:

- **Safe Zone Externa da UI (Reels / TikTok / Shorts):**
  - Margem superior livre: mínimo `180 px` (`Y >= 180 px`).
  - Margem inferior livre: mínimo `320 px` (recomendado `340 px`, ou seja `Y <= 1580–1600 px`).
  - Margem lateral livre: mínimo `80 px` à esquerda (`X >= 80 px`) e `140 px` à direita (`X <= 940 px`).
  - **Regra:** Nenhum código legível, popup, modal ou linha de terminal pode invadir essa zona externa.
- **Zona Focal Nobre da Linha Ativa (exclusiva deste estilo):**
  - Faixa central nítida (onde o Depth of Field é `0 px`): **`Y = 38% a 64%`** (`730–1228 px`), com modais e terminal contidos em `Y = 20%–74%` (`384–1420 px`).
  - **Regra:** Dispare um scroll suave (`T2`) sempre **antes** de a linha sendo digitada ultrapassar **`Y = 65%`** (`1248 px`).

## Fluxo de Trabalho (6 Etapas)

Carregue cada arquivo de `references/` sob demanda conforme a etapa solicitada pelo usuário:

| Etapa | Objetivo | Referência |
|---|---|---|
| **1. Análise Musical** | Mapear BPM, seções, frases vocais, picos sustentados e pausas de silêncio. | [references/01-analise-musical.md](references/01-analise-musical.md) |
| **2. Roteiro de Código** | Traduzir a letra em código idiomático, IntelliSense irônico, Watch toasts, widget de clímax e terminal. | [references/02-roteiro-codigo.md](references/02-roteiro-codigo.md) |
| **3. Tipografia & Sincronia** | Definir fonte, escala tipográfica, cursor bloco, highlight pill + underline, cronômetro tabular e aba de marca d'água. | [references/03-tipografia-sincronia.md](references/03-tipografia-sincronia.md) |
| **4. Timeline & Transições** | Montar a folha de produção contínua 3D e aplicar as receitas `T1–T6` (AE, CapCut e Remotion). | [references/04-timeline-transicoes.md](references/04-timeline-transicoes.md) |
| **5. Cor, Efeitos & Áudio** | Configurar a paleta HEX, arco cromático, bloom, DoF, rim glow, shake, política Clean Studio e export. | [references/05-cor-efeitos-audio.md](references/05-cor-efeitos-audio.md) |
| **6. Revisão de Fidelidade** | Auditar um vídeo pronto ou rascunho com `ffprobe`/`ffmpeg`, nota `0–10` e ajustes `P0/P1/P2` por timestamp. | [references/06-revisao-fidelidade.md](references/06-revisao-fidelidade.md) |

## Condução Recomendada

- **Entradas mínimas para começar:** arquivo de áudio (`.mp3`/`.wav`/`.mp4`) ou nome da música + trecho desejado, editor alvo (**After Effects**, **CapCut** ou **Remotion**) e, opcionalmente, handle para a aba `>♪ handle.env|`, linguagem de código e cor de acento.
- **Fluxo com validação:** Ao iniciar um novo edit do zero, execute primeiro as **Etapas 1 e 2** e aguarde aprovação sobre o recorte musical, as metáforas de código e o widget de clímax antes de gerar a timeline detalhada ou implementar o vídeo.
- **Uso pontual:** Para tarefas isoladas (ex.: auditar um `.mp4` pronto ou ajustar cor/efeitos), carregue diretamente a referência correspondente na tabela acima.
- **Múltiplas referências:** Se o usuário enviar novos vídeos de referência, compare-os com os parâmetros destas referências para separar o que é constante do que varia por música.

## O que é Flexível por Projeto

Enquanto as 6 regras acima definem a assinatura, os elementos abaixo podem ser adaptados livremente sem perder fidelidade:
- **Linguagem de programação:** JavaScript/TypeScript (padrão), Python, Rust, C++ ou Go.
- **Cor de acento principal:** Carmesim neon (`#FC416A`, padrão) ou alternativa coerente com o gênero da faixa (ciano, esmeralda, âmbar).
- **Widget de clímax:** `PERFORMANCE` Profiler (padrão para sustentações/gritos/solos), `CPU/MEMORY OVERLOAD`, `AUDIO BUFFER` ou `STACK TRACE`.
- **Duração e FPS:** `25–60 s` em `30 fps` (padrão) ou `60 fps` (dobrando durações em frames para manter os mesmos segundos).

## Checklist Rápido Antes de Exportar

- [ ] **Gancho `< 2 s`:** comentário da linha 1, push-in inicial e 1º elemento interativo antes de `00:02.0`.
- [ ] **Safe Zone respeitada:** nenhum texto, modal ou terminal fora de `X: 80–940 px` e `Y: 180–1580 px`; linha ativa sempre rolando antes de `Y = 65%`.
- [ ] **Payoff físico no clímax:** virada cromática em `2 f` + `Shake = 0` + hold legível (`12–18 f`) no respiro da música.
- [ ] **Acabamento diegético:** aba ativa troca `•` → `×` ao abrir o terminal; cronômetros usam `tabular-nums`; áudio sem SFX poluentes e com fade-out exponencial (`1.2–1.6 s`).
