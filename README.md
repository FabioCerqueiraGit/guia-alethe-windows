<div align="center">

# Alethe no Windows
### Da issue no GitHub à primeira PR revisada com Codex

**Guia prático em português · Laboratório fictício · Windows + PowerShell**

[Começar do zero](#comece-aqui) · [Ver o fluxo](#visão-do-fluxo) · [Executar o laboratório](docs/LABORATORIO.md) · [Solucionar problemas](docs/OPERACAO.md)

</div>

## E se o projeto continuasse enquanto você aproveita o fim de semana?

Imagine a cena. É sexta-feira. Você já documentou seu software web ou mobile: objetivos, regras de negócio, requisitos e critérios de aceite. Definiu as frentes de trabalho, distribuiu os cards entre os perfis de front-end, back-end, UX/UI e qualidade de software (SQA) e conectou a IA escolhida. Com o trabalho bem definido, você deixa a execução em um ambiente que continua ligado e vai curtir o fim de semana com a família.

No domingo à noite, em vez de abrir várias conversas para descobrir onde cada agente parou, você recebe uma notícia: **“A versão está pronta para você testar. As funcionalidades previstas estão operacionais, e aqui estão as PRs e os testes que comprovam a entrega.”** Você volta para validar o produto, não para repassar instruções de um chat para outro.

É esse o patamar que quero ajudar você a construir na engenharia de software na era da IA. Neste guia, uso o Alethe e o Codex no Windows para mostrar o caminho: transformar documentação em tarefas executáveis, coordenar agentes e skills, revisar o que eles produzem e acompanhar os resultados no GitHub. Você pode avaliar alternativas como Claude Code ou ferramentas que usam DeepSeek, conforme a compatibilidade com o seu ambiente. O laboratório começa com duas issues e revisão explícita. A operação autônoma do cenário acima exige uma fila persistente, retomada após falhas e validação das entregas; não vem pronta nesta edição.

**E os benefícios não param por aí.** Você também vai aprender a fazer os tokens renderem mais. Em vez de colocar o modelo mais robusto em todos os agentes, escolha, entre os modelos disponíveis, aquele que melhor atende a cada tarefa. Um modelo leve pode mapear arquivos e dependências; um intermediário pode implementar e testar uma mudança bem definida; e um mais robusto pode ficar reservado para decisões de arquitetura, bugs difíceis ou revisões críticas. A ideia é variar o modelo e o esforço de raciocínio **de uma tarefa para outra**, conferir o consumo no relatório e subir de nível só quando a qualidade da entrega exigir.

Preparei este material com cuidado para usar nos meus próprios projetos e estou compartilhando com vocês. **A cada descoberta, pretendo incorporar o que funcionar.** Acompanhe o [histórico de atualizações](https://github.com/FabioCerqueiraGit/guia-alethe-windows/commits/main/) para ver o que evoluiu. Bom laboratório!

![Painel Alethe fictício: cinco cards, cinco agentes por função, cinco status, modelos e evidências](docs/imagens/painel-rodada-descaracterizado.svg)

*Demonstração inspirada no painel de uma rodada Alethe: Dev, QA, UX/UI, Revisor e Release em estados diferentes. Projeto, cards, PRs e métricas são fictícios. Os valores não representam consumo real nem demonstram economia entre modelos.*

> **Você vai fazer:** preparar o Windows, criar duas issues na sua cópia, atribuir um modelo e um escopo a cada worker, rodar em paralelo e levar o resultado revisado até uma PR. O código da loja fictícia não precisa de banco de dados, Docker nem serviços externos.

> **Você não vai fazer:** publicar em produção, passar credenciais aos workers nem deixar um bot fazer merge só porque ele disse que terminou. A execução usa a conta e a cota disponíveis no seu Codex.

## Comece aqui

| Se você quer… | Vá direto para… | Como sabe que deu certo |
|---|---|---|
| Entender a solução antes de instalar | [Visão do fluxo](#visão-do-fluxo) e [diagramas UML](docs/ARQUITETURA.md) | Você distingue quem prepara, executa, revisa e publica |
| Configurar um Windows novo | [Instalação](#1-faça-sua-cópia) | O Codex grava `ESCRITA-OK` e o Alethe reconhece a CLI |
| Fazer uma primeira entrega real | [Laboratório guiado](docs/LABORATORIO.md) | Dois arquivos isolados, testes conferidos e PRs na sua cópia |
| Entender uma tela ou mensagem | [Galeria comentada](docs/GALERIA.md) | Você sabe distinguir plano, execução, entrega e aceite |
| Adaptar para a equipe | [Operação e falhas](docs/OPERACAO.md) | O quadro reflete o trabalho real, sem reexecutar cards aceitos |

## Visão do fluxo

```mermaid
flowchart LR
    I["1 · Issue pronta<br/>Objetivo e critérios de aceite"] --> L["2 · Lead planeja<br/>Escopo, modelo e esforço"]
    L --> D{"3 · Prévia válida?"}
    D -->|Não| L
    D -->|Sim| A["4 · Alethe inicia<br/>dois workers"]
    A --> W1["Worker A<br/>Worktree de desconto"]
    A --> W2["Worker B<br/>Worktree de estoque"]
    W1 --> R["5 · Revisão<br/>Diff, testes e ressalvas"]
    W2 --> R
    R -->|Ajustes| L
    R -->|Aprovada| P["6 · PR e CI<br/>Verificação do commit"]
    P --> K["7 · GitHub Projects<br/>Done só após o aceite"]
```

**Issue** é o card que descreve o resultado e o aceite. **Worker** é a execução de um agente em uma tarefa. **Skill** é um guia de como fazer uma tarefa; não é outro worker. **Worktree** é outra pasta com o mesmo histórico Git, usada para isolar alterações. **PR** é o pedido de revisão de uma mudança. **CI** é a bateria de verificações automatizadas da PR.

<table>
<tr><th>Papel</th><th>Responsabilidade</th><th>Escolha de modelo</th></tr>
<tr><td>Lead</td><td>Delimita escopo, resolve dependências e decide o que aproveitar.</td><td>Suba o esforço só para decisões complexas.</td></tr>
<tr><td>Scout</td><td>Lê código e aponta fontes, riscos e dependências. Não escreve.</td><td>Modelo leve, esforço baixo.</td></tr>
<tr><td>Builder</td><td>Implementa e testa dentro de uma worktree isolada.</td><td>Leve para mudanças mecânicas, intermediário para lógica.</td></tr>
<tr><td>Revisor</td><td>Confere se o diff e os testes provam os critérios. Não revisa sua própria entrega.</td><td>Use esforço maior quando o impacto justificar.</td></tr>
</table>

O [Alethe](https://github.com/Kc1t/alethe-orchestrate-skill) é uma ferramenta independente: organiza execuções e evidências locais. Ele não substitui o Codex, não cria credenciais e não mantém o GitHub Projects atualizado sozinho.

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

## 4. Rode a primeira dupla

As duas issues do exercício são independentes: **calcular desconto** e **avisar quando repor estoque**. Cada worker altera um arquivo diferente. A [receita completa do laboratório](docs/LABORATORIO.md) tem os critérios de aceite, comandos para montar o plano, revisão de diff, testes e abertura das PRs na sua cópia.

| Verificação | Onde olhar | Erro comum |
|---|---|---|
| Ambiente | `codex --version`, login e arquivo de prova | CLI encontrada, mas a sessão não consegue gravar |
| Plano | `validate` e `dry-run`: dois workers, modelos definidos, isolamento ativo | Confundir prévia com execução |
| Execução | `state.json`, diff e relatório HTML | Ver “concluído” no worker e fechar o card sem revisar |
| Publicação | Arquivos esperados, testes, PR e CI no mesmo commit | Publicar mudança fora do escopo ou usar CI de SHA antigo |
| Quadro | Status confirmado no GitHub Projects | Marcar Done quando ainda falta aceite |

### O que você deve ver no PowerShell

![Painel de evidência do laboratório: plano válido, dois workers em paralelo e sem execução iniciada](docs/imagens/01-previa.svg)

*Painel reconstituído da prévia verificada no Windows. Não contém logs de conta. Para ler a evidência e ver a próxima tela, abra a [galeria comentada](docs/GALERIA.md).*

## 5. Leve a entrega para o GitHub

1. **Revise a worktree**: confira o diff, arquivos novos e o resultado dos testes. Se o worker reportou ressalvas, registre-as no card.
2. **Publique só o recorte aceito** em uma branch da sua cópia, abra PR e associe a issue com `Refs #N`.
3. **Atualize o quadro**: Ready antes de começar, In progress enquanto executa, In review com PR pronta para avaliação. Done apenas quando a issue inteira for aceita.
4. **Depois do merge**, confira a evidência final e feche a issue, se todos os critérios tiverem sido cumpridos. A próxima fase pode depender dessa prova.

Nesta edição, a leitura do quadro, a publicação e a mudança de status **são feitas pelo Lead**. Não há serviço em segundo plano ou retomada automática após reinício. Se uma tentativa falhar, mantenha as evidências e retome só o card não entregue. A [documentação de operação](docs/OPERACAO.md) explica como evoluir para uma fila persistente sem duplicar trabalho.

## Mapa do repositório

| Caminho | Conteúdo |
|---|---|
| [docs/LABORATORIO.md](docs/LABORATORIO.md) | Exercício reproduzível com duas issues e critérios de aceite |
| [docs/ARQUITETURA.md](docs/ARQUITETURA.md) | Diagramas UML de sequência e estados; responsabilidades e limites |
| [docs/GALERIA.md](docs/GALERIA.md) | Telas explicadas, com evidência de prévia e exemplo de acompanhamento |
| [docs/OPERACAO.md](docs/OPERACAO.md) | Troubleshooting, retomada, orçamento, permissão e operação contínua |
| [AGENTS.md](AGENTS.md) e [skill do lab](.agents/skills/lab-qualidade/SKILL.md) | Instruções de escopo, qualidade e entrega |
| [lab/](lab/) e [exemplos/](exemplos/) | Lojinha fictícia, política local e exemplo opcional de CI |

## O que foi verificado

- Clone sem credencial do repositório público em Windows, em pasta separada.
- Os dois doctests iniciais do exercício passaram.
- O plano passou em `validate` e `dry-run` com dois workers isolados e modelos diferentes. **Não foram disparados workers no laboratório público.** A conta, os modelos e as cotas ainda precisam ser validados por quem reproduzir o exercício.

Referências: [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) · [Alethe em português](https://github.com/Kc1t/alethe-orchestrate-skill/blob/main/README.pt-BR.md) · [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects) · [Git worktree](https://git-scm.com/docs/git-worktree).
