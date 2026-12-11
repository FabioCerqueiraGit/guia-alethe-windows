# Alethe no Windows: da issue à PR

Laboratório em português para usar **Codex + Alethe + GitHub Projects** em um projeto de exemplo, sem acesso a dados reais, sem produção e sem API paga obrigatória. A conta usada no Codex precisa ter acesso e cota disponível. O Alethe é um projeto independente, não um recurso nativo do GitHub nem da OpenAI.

**Trilha:** instalar → provar que o Codex consegue escrever → criar dois cards → executar dois workers → revisar → abrir PR → acompanhar o quadro.

## 1. Faça sua cópia
Use **Fork** no GitHub ou clone o original e publique em um repositório seu. O original é uma edição de referência: para mudar, experimentar ou abrir issues, use sua cópia. Clonar/baixar não copia o quadro, as issues ou as permissões.

```powershell
git clone https://github.com/SEU-USUARIO/guia-alethe-windows.git
Set-Location guia-alethe-windows
```

Troque `SEU-USUARIO` pelo dono do fork. Rode os comandos seguintes na raiz da **sua cópia**, em PowerShell normal, sem Administrador.

## 2. Prepare o Windows

- Instale [Git for Windows](https://git-scm.com/download/win), [Python para Windows](https://www.python.org/downloads/windows/) (3.11 ou mais recente) e [Codex CLI](https://learn.chatgpt.com/docs/codex/cli), pela opção Windows da documentação. Node.js só é necessário se você escolher uma instalação por npm/npx.
- Abra um novo PowerShell para atualizar o PATH. Se algum comando não for encontrado, use o instalador oficial, ajuste o PATH da sua conta ou reabra o terminal. Não desative antivírus, sandbox ou proteções globais.
- Confirme ferramentas e login:

```powershell
git --version
python --version
Get-Command codex | Select-Object Source
codex --version
codex login status
```

Se não estiver conectado, rode `codex login` e conclua pelo navegador. Antes de orquestrar, crie a pasta com `New-Item -ItemType Directory -Force .local | Out-Null`, abra `codex` no diretório do laboratório e peça: “Crie apenas `.local/prova-codex.txt` com o texto `ESCRITA-OK`. Não altere mais nada.” Confirme o conteúdo com `Get-Content .local/prova-codex.txt`. Se falhar, resolva a escrita nesse contexto antes de gastar cota em vários workers.

## 3. Instale a skill no projeto, não no computador inteiro

O [upstream do Alethe](https://github.com/Kc1t/alethe-orchestrate-skill) oferece formas de instalação por plugin e por pacote. Neste laboratório, use uma cópia local, com versão verificável:

```powershell
New-Item -ItemType Directory -Force .local, .agents/skills | Out-Null
git clone https://github.com/Kc1t/alethe-orchestrate-skill.git .local/alethe-upstream
git -C .local/alethe-upstream log -1 --format='%H %s'
```

Confira a origem, o commit e as notas de versão. Guarde o SHA em suas anotações; em outra máquina, use `git -C .local/alethe-upstream checkout --detach SHA_CONFERIDO` antes de copiar. Leia o `SKILL.md` e revise a ferramenta de terceiros antes de executá-la. Na primeira instalação, a pasta de destino deve estar vazia:

```powershell
if (Test-Path .agents/skills/alethe) { throw 'A skill já existe. Revise a versão antes de atualizar.' }
Copy-Item .local/alethe-upstream/skills/alethe .agents/skills/alethe -Recurse
$Alethe = (Resolve-Path .agents/skills/alethe/scripts/orchestrate.py).Path
$env:ALETHE_ORCHESTRATE_HOME = Join-Path (Get-Location).Path '.local/alethe'
$env:ALETHE_ORCHESTRATE_POLICY = Join-Path (Get-Location).Path 'exemplos/policy.json'
python $Alethe --help
python $Alethe probe
python $Alethe models
python $Alethe usage
```

Se fechar o PowerShell, reexecute as três atribuições a partir de `$Alethe`. A pasta do Alethe fica ignorada pelo Git; este repositório não redistribui seu código. O arquivo de política de exemplo oferece limites de partida, não é garantia de custo ou duração no provedor.

## 4. Crie duas issues e rode a primeira dupla

Abra [o passo a passo do laboratório](docs/LABORATORIO.md). Nele estão as duas issues prontas para copiar, a montagem do plano, os comandos de revisão e o caminho até a PR. Para adaptar a um projeto real, leia [a operação do quadro e da fila](docs/OPERACAO.md).

| Papel | O que faz | Modelo |
|---|---|---|
| Lead | Divide escopo, escolhe modelos e revisa a entrega | Mais robusto só quando a decisão exige |
| Scout | Encontra fontes, dependências e lacunas; não escreve | Leve, esforço baixo |
| Builder | Implementa em worktree isolada e testa | Leve em tarefa mecânica; intermediário em lógica |
| Revisor | Compara o diff com os critérios e valida o commit | Independente do autor; aumenta o esforço se houver risco |

Não fixe nomes de modelos de outra conta: confira os elegíveis no seu Codex. Comece com **dois workers no máximo**, escopos sem arquivos compartilhados e uma alternativa mais leve ou sequencial quando houver congestionamento. Não trate estimativa do prompt, tokens de cache, uso da assinatura e custo de API como a mesma coisa. Não autorize troca automática de provedor por padrão.

## O que fica manual nesta edição

O Alethe inicia workers, separa worktrees, registra resultados e pode gerar relatório. O laboratório **não** é um serviço permanente, não lê o GitHub Projects automaticamente, não empurra código por conta própria e não recupera qualquer interrupção sozinho. O Lead verifica a evidência, publica o trabalho revisado e atualiza o quadro. Nada aqui faz deploy. O roteiro ensina como evoluir esse processo sem fingir que uma simulação é execução real.

Fontes: [Alethe em português](https://github.com/Kc1t/alethe-orchestrate-skill/blob/main/README.pt-BR.md) · [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects) · [Git worktree](https://git-scm.com/docs/git-worktree) · [Repositório arquivado](https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories).
