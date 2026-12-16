# Agent Skills

Repositório pessoal de skills compatíveis com o padrão aberto [agentskills.io](https://agentskills.io/specification), organizadas para uso em múltiplos computadores e diferentes agentes/CLIs de IA.

## Estrutura

```text
.
├── README.md
└── skills/
    └── <nome-da-skill>/
        ├── SKILL.md          # Obrigatório (frontmatter + instruções)
        ├── references/       # Opcional: documentação carregada sob demanda
        ├── scripts/          # Opcional: scripts auxiliares
        ├── templates/        # Opcional: modelos de arquivos
        └── assets/           # Opcional: recursos estáticos
```

Cada pasta dentro de `skills/` é autocontida e segue a convenção:
- `name` no frontmatter YAML igual ao nome da pasta (minúsculas e hifens).
- `description` curta e objetiva indicando quando a skill deve ser acionada.

## Como usar em outro PC

### 1. Via pasta padrão compartilhada (`~/.agents/skills/`)
Convenção suportada pela maioria dos agentes e CLIs modernos:

```bash
git clone https://github.com/jarodsim/skills.git ~/agent-skills
mkdir -p ~/.agents/skills
ln -sfn ~/agent-skills/skills/* ~/.agents/skills/
```

Para atualizar depois:

```bash
cd ~/agent-skills && git pull
```

> **Windows (PowerShell como Administrador ou Modo Desenvolvedor ativo):**
> ```powershell
> git clone https://github.com/jarodsim/skills.git "$HOME\agent-skills"
> New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
> Get-ChildItem "$HOME\agent-skills\skills" -Directory | ForEach-Object {
>   New-Item -ItemType SymbolicLink -Path "$HOME\.agents\skills\$($_.Name)" -Target $_.FullName -Force
> }
> ```

### 2. Via projeto específico
Para usar uma skill apenas dentro de um repositório de projeto, copie ou linke a pasta desejada para:
- `.agents/skills/<nome-da-skill>` (padrão multi-ferramenta)

### 3. Via Hermes Agent (tap)
Se estiver usando o Hermes e quiser instalar sob demanda sem clonar manualmente:

```bash
hermes skills tap add jarodsim/skills
hermes skills install jarodsim/skills/<nome-da-skill>
```

## Adicionando novas skills

1. Crie `skills/<nome-da-skill>/SKILL.md` com o frontmatter mínimo:
   ```yaml
   ---
   name: nome-da-skill
   description: Descreva em 1 frase o que faz e quando usar.
   ---
   ```
2. Mantenha o `SKILL.md` enxuto e mova tabelas extensas, exemplos longos ou especificações detalhadas para `references/`.
3. Evite caminhos absolutos locais, tokens, IPs internos ou dependências exclusivas de um único agente.
