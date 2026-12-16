# Etapa 2 — Roteiro de Código (Seleção e Construção do Material)

Neste estilo, o material visual não são clipes externos de vídeo — é a **arquitetura de código e micro-interações de IDE** que reinterpretam a música com precisão técnica e carga emocional.

## Entradas Necessárias do Usuário

1. **Mapa Musical** gerado na Etapa 1 (ou letra completa + seções + momento de clímax).
2. **Linguagem desejada:** padrão `JavaScript` (`.js` / `.ts`), ou alternativa (`Python`, `Rust`, `C++`, `Go`).
3. **Handle / marca do criador** para a aba diegética de marca d'água (ex.: `lyrics.env`, `meuhandle.env`).
4. **Número do episódio / série** (opcional, para o comentário da linha 1, ex.: `// ARTISTA - 008`).
5. **Restrição de plataforma:** confirmar censura leve de palavrões (`f*ck`, `sh*t`) para evitar limitação de alcance em plataformas verticais.

## Instruções Passo a Passo

1. **Defina a metáfora técnica central (Arquivo + Função):**
   - Escolha um **nome de arquivo curto (1 palavra)** que resuma o tema ou o feito técnico da música (ex.: `sustain.js`, `heartbeat.ts`, `echo.py`).
   - Envolva o trecho em uma função com o nome da música em `camelCase` (`async function givenUp() { ... }`), usando `async` sempre que houver espera/clímax (`await`).
   - Defina o comentário de gancho na linha 1: `// ARTISTA - NNN` (identificação imediata em `< 0.5 s`).
2. **Converta cada verso em código idiomático (nunca texto corrido):**
   - **Proibido** despejar versos em `console.log("...")` repetidos.
   - Use **encadeamento de métodos** (`sujeito.verbo(objeto).complemento()`), argumentos expressivos, propriedades aninhadas (`my.misery`), comentários inline (`// f*cking misery`) e `await` no clímax.
   - Mantenha cada linha curta (**`18–32 caracteres` no máximo**) para permanecer grande e legível no enquadramento vertical `9:16` sob zoom de `125%`. Quebre cadeias longas em 2 linhas indentadas (`.outOf(...)`, `.allAway();`).
3. **Crie os dispositivos de *rewatch* (recompensa para quem reassiste):**
   - **IntelliSense com 2ª opção inteligente (`4 a 8` por minuto):** cada popup traz a palavra cantada em 1º lugar (`[Tab]`) e uma **2ª opção semanticamente irônica, oposta ou técnica** começando com o mesmo prefixo (ex.: `giveUp` / `giveIn`, `nothing` / `null`, `scream` / `speak`, `again` / `abort`).
   - **Watch Toasts inline (`2 a 4` por minuto):** pequenas caixas `variavel   valor` exibidas após versos de impacto para traduzir o estado emocional em dado objetivo (`me.requests   1`, `me.givenUp   true`, `me.breath   0`).
   - **Ghost Text (`Ctrl+C`) em repetições:** sempre que um verso se repetir literalmente, sinalize seleção na linha anterior + ghost text cinza na linha seguinte.
4. **Projete o Widget de Clímax Único:**
   - Escolha a metáfora de painel de IDE que melhor traduz o momento icônico da faixa:
     - Grito / nota longa / solo sustentado → **`PERFORMANCE` Profiler** (timer + waveform + `WATCH` + `TESTS`).
     - Drop explosivo / caos rítmico → **`CPU / MEMORY OVERLOAD`** ou **`AUDIO BUFFER`** evoluindo de âmbar → carmesim → verde.
     - Queda emocional / silêncio / quebra → **`RUNTIME EXCEPTION` / `STACK TRACE`** resolvendo para estado estável.
   - Planeje **2 a 3 sub-revelações progressivas** dentro do widget (a cada `4–5 s`) para manter o olhar engajado durante clímax longos.
5. **Escreva o Fechamento do Terminal (3–4 linhas):**
   - Comando de execução (`> node <arquivo>.js`) + 2 linhas de telemetria real da música + 1 linha final destacada (tributo, nome do artista ou punchline emocional).

## Formato Exato da Saída

```markdown
## 1. Identidade da IDE
- **Aba 1 (Ativa):** `<arquivo.ext>` (inicia com `•`, vira `×` no terminal)
- **Aba 2 (Marca d'água):** `>♪ <handle>.env|`
- **Breadcrumbs:** `src > <LANG> <arquivo.ext> > ⬡ <nomeFuncao>`
- **Linha 1 (Gancho):** `// <ARTISTA> - <NNN>`

## 2. Código Completo Roteirizado (com Micro-Interações)
```<linguagem>
// código completo numerado linha a linha
```

## 3. Inventário de Micro-Interações
### A. Dropdowns IntelliSense
| Linha | Timestamp | Opção 1 (Selecionada / Tab) | Opção 2 (Distrator Irônico/Técnico) | Motivo Narrativo |
|---|---|---|---|---|

### B. Watch Toasts & Ghost Text
| Timestamp | Tipo | Conteúdo Exato | Gatilho na Letra |
|---|---|---|---|

### C. Especificação do Widget de Clímax
- **Tipo / Título:** <ex.: PERFORMANCE>
- **Linha acionadora:** `<ex.: await voice.scream();>`
- **Sub-estados progressivos:** <0%, 30%, 60%, 100% (Snap Verde)>

### D. Saída do Terminal (Outro)
```text
> <comando>
<linha métrica 1>
<linha métrica 2>
<linha destaque final>
```
```

## Exemplos do Estudo de Caso (`lp_givenup.mp4`)

### Exemplo 1 — Seleção de IntelliSense Irônico/Técnico
| Linha | Timestamp | Opção 1 (`Tab`) | Opção 2 (Distrator) | Por que funciona |
|---|---|---|---|---|
| 3 | `01.50 s` | `outOf` | `output` | Contraste entre drama humano e termo padrão de JS |
| 3 | `02.70 s` | `misery` | `memory` | Semelhança ortográfica (`m...y`) + significado poético |
| 6 | `09.00 s` | `again` | `abort` | Oposição emocional direta (insistir vs. desistir) |
| 11 | `16.45 s` | `scream` | `speak` | Contraste de intensidade antes do grito de 17 s |
| 13 | `35.25 s` | `giveUp` | `giveIn` | Sinônimo próximo que reforça o título da faixa |
| 15 | `43.00 s` | `nothing` | `null` | Tradução direta de vazio humano para primitivo JS |
| 17 | `46.20 s` | `allAway` | `allSettled` | Referência direta a `Promise.allSettled()` (easter egg dev) |

### Exemplo 2 — Watch Toasts & Terminal
- **Watch Toasts:** `me.requests   1` (`04.20 s`) → `me.requests   2` (`09.70 s`) → `me.givenUp   true` (`37.50 s`) → `me.breath   0` (`50.70 s`).
- **Terminal (`56.60–58.30 s`):**
  ```text
  > node sustain.js
  Screams: 1
  Held: 17.20 s
  Chester Bennington
  ```

## Erros Comuns

- **Código longo demais na horizontal (`> 34 chars`):** obriga a câmera a dar zoom-out excessivo e deixa a fonte minúscula no celular.
- **Usar `console.log("frase da letra")`:** destrói o charme da tradução criativa e faz parecer legenda comum.
- **Distratores aleatórios sem relação com o prefixo:** a 2ª opção do IntelliSense deve compartilhar o início da palavra (`giveUp`/`giveIn`, `nothing`/`null`) para soar como autocomplete real.
- **Palavrões explícitos sem asterisco:** suavize termos pesados (`f*cking`, `f*ck`) dentro de comentários verdes para evitar queda de alcance.
- **Excesso de popups simultâneos:** nunca abra IntelliSense e Watch Toast ao mesmo tempo; alterne para preservar respiro visual.
