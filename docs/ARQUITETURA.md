# Arquitetura e comportamento

O GitHub registra **o que precisa ser feito** e **o que foi aceito**. O Windows executa o trabalho local. O Lead é a ligação entre os dois: informa o escopo e publica apenas o que foi verificado.

## UML — sequência de uma rodada

```mermaid
sequenceDiagram
    actor Resp as Responsável pela issue
    participant GH as GitHub Issues e Projects
    participant L as Lead
    participant A as Alethe no Windows
    participant W1 as Codex A / worktree A
    participant W2 as Codex B / worktree B
    Resp->>GH: Define critérios e coloca as issues em Ready
    L->>GH: Confere dependências e PRs existentes
    L->>A: validate e dry-run
    A-->>L: Modelos, papéis, isolamento e limites
    alt Plano válido
        L->>GH: Move os cards para In progress
        L->>A: Executa uma rodada identificada
        par Card A
            A->>W1: Código e testes do card A
            W1-->>A: Diff, saída e ressalvas de A
        and Card B
            A->>W2: Código e testes do card B
            W2-->>A: Diff, saída e ressalvas de B
        end
        A-->>L: Estado e relatório por worker
        L->>L: Revisa escopo e confirma os testes
        L->>GH: Publica branch e abre PR só do recorte aceito
        GH-->>L: CI do SHA da PR
        Resp->>GH: Aceita a issue ou pede ajustes
    else Plano inválido
        L->>L: Corrige o plano sem iniciar workers
    end
```

O GitHub não dispara Alethe neste laboratório. As chamadas entre Lead e GitHub são passos explícitos do roteiro.

## UML — estados do trabalho

```mermaid
stateDiagram-v2
    [*] --> Backlog
    Backlog --> Ready: critérios e dependências definidos
    Ready --> InProgress: execução registrada
    InProgress --> Bloqueado: falha, dependência ou limite
    Bloqueado --> InProgress: bloqueio resolvido e evidências preservadas
    InProgress --> InReview: PR revisável com evidências
    InReview --> InProgress: CI falhou ou revisão pediu ajustes
    InReview --> Done: aceite integral, CI e merge
    Done --> [*]
```

“Bloqueado” é um estado operacional. Se a sua visualização do GitHub Projects não tiver essa coluna, mantenha In progress e registre o motivo com um campo ou comentário. “Worker terminou” não é um estado da issue: o worker pode ter entregue apenas parte do que o card pede.

## Contrapartida técnica de cada fase

| Fase | Entrada mínima | Evidência de saída | Falha que impede avançar |
|---|---|---|---|
| Preparar | Issue, critérios e SHA-base | Worktrees planejadas e validação do plano | Escopo ambíguo, dependência ou credencial ausente |
| Executar | Modelo elegível e plano validado | Estado por worker, diff e resultado | Processo abortado, autorização negada ou mudança fora do escopo |
| Revisar | Diff e testes verificáveis | Revisão independente no mesmo SHA | Critério sem evidência, regressão ou CI antigo |
| Aceitar | Revisão e CI verdes | Aceite no card e PR mesclada | Issue ainda contém requisito não atendido |

O relatório local pode trazer tokens de entrada, saída e cache. Não publique prompts, logs brutos, caminhos privados ou relatórios com dados sensíveis no GitHub público. Para o diário de uma equipe, publique só os números, o SHA, o resultado e as pendências necessárias.
