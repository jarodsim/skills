# Etapa 1 — Análise Musical

Transforma qualquer música (ou trecho de áudio) em um **Mapa Musical Técnico** para dirigir a digitação silábica, os impulsos de câmera 3D, o widget de clímax e o payoff de silêncio no estilo *Code-Editor Kinetic Lyric Edit*.

## Entradas Necessárias do Usuário

1. **Fonte da música:** caminho para arquivo `.mp3`, `.wav` ou `.mp4` **OU** nome exato da faixa + artista + trecho desejado (ex.: "ponte até refrão final").
2. **Duração alvo:** idealmente entre `25 s` e `60 s` (padrão Reels: `30–60 s`).
3. **Letra do trecho** (opcional — confirmar antes de travar os timestamps).
4. **FPS do projeto:** padrão `30 fps` (ou `60 fps`, se solicitado).

## Instruções Passo a Passo

1. **Inspeção técnica do áudio (quando houver arquivo):**
   - Extraia metadados com `ffprobe` (duração, sample rate, canais) e, se necessário, converta para WAV mono 44.1 kHz em um diretório temporário para medir BPM e curva de energia.
   - Calcule o **BPM real** (half-time e double-time), a duração exata de 1 batida (`60 / BPM`) e 1 compasso 4/4 (`240 / BPM`).
   - Meça o perfil de energia RMS por segundo (em `dBFS`) e destaque:
     - Quedas abruptas de energia (`< -24 dBFS` ou silêncios/respiros dramáticos).
     - Picos contínuos (gritos, solos, drops longos, builds).
     - Janela natural de saída para fade-out (`1.2–1.6 s`).
2. **Recorte do arco narrativo (`30–60 s`):**
   - Escolha um segmento contínuo que contenha obrigatoriamente: **Setup/Gancho (`0–3 s`) → Escalada/Build-Up → 1 Clímax Central Único → Respiro/Payoff → Fechamento/Outro**.
   - **Nunca** acelere ou altere o pitch da música sem pedido explícito; preserve a dinâmica original de estúdio.
3. **Mapeamento de seções e âncoras visuais:**
   - Divida o trecho em seções (`Intro`, `Ponte/Verso`, `Build-Up`, `Clímax`, `Break`, `Refrão`, `Outro`) com timestamp inicial, final e número de frame (`t * fps`).
   - Para cada frase vocal, identifique:
     - **Âncora de sílabas rápidas** → digitação elástica (`14–22 chars/s`).
     - **Palavras-chave/trocadilhos** → pontos de pop e aceite (`Tab`) do IntelliSense.
     - **Repetições literais** → candidatas a `Ctrl+C` + Ghost-Text Overtype.
     - **Hesitações/stutters** → candidatas a freeze intencional do cursor.
     - **Notas sustentadas (`> 0.6 s`)** → hold com highlight pill + sublinhado brilhante.
     - **O Momento Icônico Único** → âncora do modal de clímax (`PERFORMANCE` / `WATCH` / `TESTS` ou equivalente) + marcos internos (ex.: a cada `4–5 s`).
     - **O Respiro pós-clímax** → ponto exato do **Snap-to-Green + Shake = 0**.
4. **Validação da janela de gancho (`00:00.0–00:03.0`):**
   - Garanta que o primeiro evento visual (push-in + início da digitação + 1º IntelliSense) aconteça antes de `00:02.5`.

## Formato Exato da Saída

```markdown
## 1. Ficha Técnica do Áudio
- **Faixa:** <Artista – Música> (<trecho>)
- **Duração total:** <XX.XX s> (<XXXX frames> @ <30/60> fps)
- **BPM:** <BPM real> (batida = <0.XXX s> | compasso 4/4 = <X.XX s>)
- **Modificação de áudio:** Nenhuma (velocidade/tom originais) | Fade-out: <t_ini>–<t_fim>
- **Dinâmica (se medida):** RMS médio <XX dBFS> | Pico <XX dBFS> | Silêncios críticos em <timestamps>

## 2. Mapa de Seções
| Seção | Início–Fim (s) | Frames | Energia / Função Musical | Papel Visual no Edit |
|---|---|---|---|---|

## 3. Âncoras Críticas (Clímax, Pausas e Eventos)
- **Gancho (0–3 s):** <o que ocorre até 00:03.0>
- **Stutters / Fora da batida:** <timestamps ou "Nenhum">
- **Clímax Central (Widget):** <t_ini>–<t_fim> (<duração>), marcos internos em <timestamps>
- **Break / Payoff (Shake → 0):** <t_ini>–<t_fim> (<duração em frames>)
- **Entrada do Terminal (Outro):** <t_ini>–<t_fim>

## 4. Tabela de Frases Vocais para Digitação
| # | Timestamp (s) | Frase Vocal | Sílaba Forte (Tab) | Nota Longa (Hold) | Observação de Sincronia |
|---|---|---|---|---|---|
```

## Exemplos do Estudo de Caso (`lp_givenup.mp4`)

### Exemplo 1 — Mapa de Seções (*Linkin Park – Given Up*, `60.0 s` @ `30 fps`, `99.86 BPM`)
- **Intro / Gancho (`00:00.00–00:00.90`, `f0–f27`):** Riff de guitarra já entrando cheio (`-18.5 dBFS`); câmera posicionada no cabeçalho `// LINKIN PARK - 008` inicia push-in em `00:00.70` para a linha 3.
- **Ponte Pt.1 (`00:00.90–00:10.30`, `f27–f309`):** Dois ciclos de `"Put me out of my misery"` (`~4.7 s` cada). O 2º ciclo aproveita a repetição literal para usar `Ctrl+C` (`05.50 s`) + ghost-text overtype (`06.20 s`) e `.again();` (`09.00 s`).
- **Build-Up / Stutter (`00:10.30–00:17.00`, `f309–f510`):** Scroll-punch em `10.30 s`; stutter vocal em `12.50–13.90 s` congela o cursor em `my.m|isery`; `// f*cking misery` (`14.60 s`) prepara `await voice.scream();` (`16.15–16.95 s`).
- **Clímax — Grito 17.20 s (`00:17.00–00:34.20`, `f510–f1026`):** `Low` cai em `17.5–25.5 s` (só voz + bateria/palmas, `-20.5 dBFS`), depois explode de volta em `26.5 s` (`-17.8 dBFS`). Marcos visuais: `05.0 s` (`22.0 s` → abre `WATCH`), `10.0 s` (`27.0 s` → abre `TESTS`), `15.0 s` (`32.0 s` → shake máximo).
- **Break / Payoff (`00:34.20–00:34.93`, `f1026–f1048`):** Queda abrupta para `-35.6 dBFS` em `34.50 s`. Snap de `2 frames` para verde esmeralda + `shake = 0` por `16 frames` (`0.53 s`).
- **Refrão Final (`00:34.93–00:56.40`, `f1048–f1692`):** Energia máxima constante (`-16.8 dBFS`), 7 scrolls curtos e 2 watch toasts (`me.givenUp true`, `me.breath 0`).
- **Outro / Terminal (`00:56.40–01:00.00`, `f1692–f1800`):** Últimos ataques instrumentais guiam `> node sustain.js`, `Screams: 1`, `Held: 17.20 s`, `Chester Bennington`; fade-out limpo `58.20–59.80 s`.

### Exemplo 2 — Mapeamento de Frase para Sincronia Vocal
- `00:00.90–00:04.20`: `"Put me out of my misery"` → `put(me)` (`0.90–1.40 s`, rápida) → `.outOf(` (popup `1.50 s`, Tab em `1.95 s`) → `my.misery);` (popup `2.70 s`, Tab em `3.50 s`, hold + sublinhado vermelho em `misery` de `3.50–4.20 s` + toast `me.requests 1` em `4.20 s`).

## Erros Comuns

- **Escolher um trecho sem arco de clímax + respiro:** sem uma quebra dinâmica clara (caos → calma), o estilo perde seu principal gatilho emocional.
- **Mapear apenas a batida da bateria e ignorar a voz:** neste estilo, a digitação segue o **vocal**, não o kick; sincronizar letras só no kick deixa o texto travado e dessincronizado.
- **Esquecer o tempo de reação do olho nos primeiros 3 s:** colocar 6 segundos de instrumental vazio antes da primeira letra derruba a retenção no Reels.
- **Cortar o áudio seco no último frame:** sempre reserve `1.2–1.6 s` de fade-out natural sobre o hold final do terminal.
