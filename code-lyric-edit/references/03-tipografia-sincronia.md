# Etapa 3 — Tipografia e Sincronia de Letra em Código

Define a tipografia monoespaçada, hierarquia de tamanhos, comportamento do cursor bloco, destaques de palavra ativa, cronômetros tabulares e integração da marca d'água diegética.

> Para a paleta completa de cores HEX e parâmetros de glow, consulte [05-cor-efeitos-audio.md](05-cor-efeitos-audio.md). Para os limites de Safe Zone (`1080×1920`), siga a definição única em `SKILL.md`.

## Entradas Necessárias do Usuário

1. **Roteiro de Código + Timestamps Vocais** (saídas das Etapas 1 e 2).
2. **Resolução do projeto:** padrão `1080×1920` (com canvas interno `1440×2400` para câmera 3D).
3. **Handle do criador** para a aba diegética (`>♪ handle.env|`).

## Instruções Passo a Passo

1. **Configure a Fonte Monoespaçada:**
   - **Fonte primária:** `JetBrains Mono` (preferencial — `0` com ponto interno, alta altura-x, chaves `{}` bem desenhadas). Alternativas fiéis: `Fira Code` ou `Geist Mono`.
   - **Pesos por função:**
     - `500` (Medium): código padrão, abas, breadcrumbs, terminal.
     - `600–700` (SemiBold/Bold): palavra ativa destacada, header `PERFORMANCE`, tributo final.
     - `800` (ExtraBold) + `font-variant-numeric: tabular-nums`: cronômetro grande do modal (`00:17.20`).
   - **Anti-pulo numérico:** nunca anime contadores ou cronômetros sem `tabular-nums` (evita trepidação horizontal dos dígitos).

2. **Aplique a Escala Tipográfica (Referência `1080×1920` com zoom médio `115%`):**
   - **Código principal:** `46–52 px`, `line-height: 1.55`, `letter-spacing: -0.01em`.
   - **Cronômetro de clímax:** inteiros `118–128 px` (`#FFFFFF`), decimais `.XX` `88–96 px` (cor dinâmica do arco), unidade `s` `42 px` (`#B8B5C4`).
   - **Abas / Dropdown IntelliSense / Watch Toast / Terminal:** `28–34 px`.
   - **Micro-labels (`PERFORMANCE`, `RECORDING`, `WATCH`, `TESTS`):** `22–25 px`, `UPPERCASE`, `letter-spacing: 0.08em`.
   - **Números de linha no Gutter:** `28–30 px`, `#565466`, alinhados à direita.

3. **Configure o Cursor Bloco Neon & Destaque de Palavra Ativa:**
   - **Cursor:** retângulo sólido `~0.58em` de largura × `1.18em` de altura, na cor de acento (`#FC416A`), com halo de glow externo suave (valores em [05-cor-efeitos-audio.md](05-cor-efeitos-audio.md)).
   - **Blink:** durante digitação ativa, o cursor fica **100% sólido** (sem piscar); só pisca (`~1.0–1.5 Hz`, `15 f` aceso / `15 f` apagado a 30 fps) em pausas longas ou no hold final do terminal (`58.3–60.0 s`).
   - **Active-Word Highlight Pill + Underline:** enquanto uma palavra-chave é cantada ou sustentada:
     - Fundo retangular atrás da palavra com `14%–22%` de opacidade da cor do próprio token.
     - Linha inferior sólida de `2–3 px` na mesma cor brilhante diretamente sob a palavra (acompanha o cursor ou acende inteira no aceite de `Tab` e desvanece em `6–8 f` quando o cursor avança).

4. **Aplique as Regras de Sincronia Silábica:**
   - **Ancoragem vocal:** alinhe a **1ª letra** da palavra exatamente ao ataque consonantal da voz e o **último caractere (ou aceite `Tab`)** ao pico da sílaba tônica.
   - **Sustentações vocais:** mantenha o cursor parado logo após a palavra com pill + underline acesos durante toda a vogal sustentada; nunca inicie a próxima linha antes da voz respirar.
   - **Censura limpa:** suavize termos pesados com `*` (`f*ck`, `f*cking`) dentro de comentários verdes `// ...`.

5. **Integre a Marca d'Água Diegética:**
   - Insira a marca do criador exclusivamente como **segunda aba inativa** no topo do editor: ícone musical + `<handle>.env|` (extensão `.env` e pipe `|` na cor de acento). Nunca coloque `@usuario` solto sobre o código.

6. **Valide Safe Zone e Comprimento de Linha:**
   - Confirme que todas as linhas respeitam `<= 32 chars`, permanecem dentro da **Safe Zone Externa** (`X: 80–940 px`, `Y: 180–1580 px`) e que a linha ativa permanece na **Zona Focal Nobre** (`Y = 38%–64%`).

## Formato Exato da Saída

```markdown
## 1. Especificação Tipográfica
- Fonte, pesos, tamanhos em px (para 1080×1920) e configurações de cursor/highlight.

## 2. Tabela de Sincronia Palavra-a-Palavra (Vocal → Código)
| Timestamp (s) | Letra Cantada | Token no Código | Cor HEX | Modo de Entrada (Digitado / Tab / Ghost / Bloco) | Highlight Pill + Underline? |
|---|---|---|---|---|---|

## 3. Checagem de Legibilidade & Safe Zone
- Maior linha em caracteres (alvo `≤ 32 chars`) + confirmação da Safe Zone Externa e da Zona Focal Nobre.
```

## Exemplos do Estudo de Caso (`lp_givenup.mp4`)

### Exemplo 1 — Sincronia Palavra-a-Palavra da Linha 3 (`00.90–04.20 s`)
| Timestamp (s) | Letra Cantada | Token no Código | Cor HEX | Modo de Entrada | Highlight Pill + Underline |
|---|---|---|---|---|---|
| `00.90–01.15` | *"Put"* | `put` | `#B4CDFD` | Digitado (`~12 ch/s`) | Sim (azul `#B4CDFD`) |
| `01.15–01.45` | *"me"* | `(me).` | `#A2FAF1` | Digitado (`~16 ch/s`) | Não (passagem rápida) |
| `01.50–01.95` | *"out of"* | `outOf` | `#B4CDFD` | Digita `out` + **`Tab`** em `1.95 s` | Sim (azul `#B4CDFD`) |
| `02.05–02.60` | *"my"* | `(my.` | `#A2FAF1` | Digitado (`~12 ch/s`) | Não |
| `02.70–04.20` | *"mi-se-ryyy"* | `misery);` | `#FC416A` | Digita `mise` + **`Tab`** em `3.50 s` + hold `0.7 s` | **Sim (carmesim `#FC416A` sustentado)** |

### Exemplo 2 — Formatação do Terminal Final (`56.60–60.00 s`)
- `> node sustain.js` → `#E2E0EC` (Medium `30 px`, entra no slide-up)
- `Screams: 1` → `#B4C9F7` (SemiBold `34 px`, entra em `57.17 s`)
- `Held: 17.20 s` → `#A7F5D6` (SemiBold `34 px`, entra em `57.46 s`, `tabular-nums`)
- `Chester Bennington` → `#FFFFFF` (Bold `38 px`, caixa `rgba(252,65,106,0.14)`, cursor bloco `#FC416A` piscando `58.30–60.00 s`)

## Erros Comuns

- **Usar fontes proporcionais (Inter, Roboto, Montserrat) no código:** destrói a autenticidade de IDE; o código deve ser estritamente monoespaçado.
- **Cursor piscando durante a digitação:** em IDEs reais, o cursor só pisca quando parado; piscar enquanto digita parece efeito amador.
- **Esquecer `tabular-nums` no cronômetro:** faz `00:17.20 s` vibrar horizontalmente a cada frame.
- **Linhas compridas demais (`> 35 chars`):** forçam fonte pequena e comprometem a leitura no feed mobile.
