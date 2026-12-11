# Galeria: o que deve aparecer na tela

## 1. Prévia conferida antes de consumir cota

![Reconstituição visual do PowerShell com plano válido, dry-run verdadeiro e dois workers](imagens/01-previa.svg)

**Leia assim:** `valid: true` confirma que o plano tem formato aceito; `dryRun: true` informa que ninguém executou. `parallel` e `maxConcurrent: 2` são o modo e o limite planejados. Confira o modelo, o esforço e a worktree de cada trabalhador antes de executar.

## 2. Painel de acompanhamento para comparar workers

![Mockup horizontal com issues à esquerda, workers no meio e métricas à direita](imagens/02-acompanhamento.svg)

**Leia da esquerda para a direita:** card → worker → métricas. Este é um **mockup didático**, não o layout oficial do Alethe nem uma execução real. O relatório HTML da ferramenta pode ter outro visual. Registre modelo executado quando houver evidência, tokens somente quando forem informados e estado do card separado do estado do worker.

## 3. Evidência mínima antes de mover o card

- **In progress:** há uma execução identificada; o plano sozinho não basta.
- **In review:** há uma PR revisável, com escopo e evidências rastreáveis.
- **Done:** o aceite da issue inteira foi confirmado. Um worker pode terminar bem antes disso.

[Voltar ao README](../README.md) · [Executar o laboratório](LABORATORIO.md) · [Ler os diagramas](ARQUITETURA.md)
