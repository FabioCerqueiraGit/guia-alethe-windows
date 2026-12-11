# Laboratório: dois cards e duas PRs

O projeto fictício é uma lojinha. Dois arquivos pequenos evitam que os workers façam a mesma mudança. Confira a base com `python -m doctest -v lab/precos.py lab/estoque.py`.

## Crie os cards na sua cópia

| Card | Título | Critérios de aceite do exercício |
|---|---|---|
| A | Calcular desconto do pedido | Em `lab/precos.py`, implemente `total_com_desconto(centavos, percentual)` com inteiros. Aceite 0 a 100%, proíba entrada negativa e arredonde meia unidade para cima. Prove em doctests: 1000 a 10% → 900; 105 a 50% → 53; 100% → 0; percentual 101 ou valor negativo → ValueError. Preserve o teste existente. |
| B | Avisar quando repor estoque | Em `lab/estoque.py`, implemente `precisa_repor(quantidade, minimo)`: verdadeiro se quantidade for menor ou igual ao mínimo. Rejeite valores negativos. Prove em doctests: (2,3) → True, (3,3) → True, (4,3) → False e negativo → ValueError. Preserve o teste existente. |

Crie as duas issues no GitHub da sua cópia, anote os números reais, faça um quadro com as colunas Backlog, Ready, In progress, In review e Done e adicione os cards. Mova para Ready só depois de conferir critérios e dependências. Use os números reais nos prompts e nas PRs, não invente um número a partir do título.

## Monte e valide o plano sem começar a execução

Abra o PowerShell da sua cópia e carregue as variáveis do [README](../README.md). A árvore deve estar limpa: `git status --short` não deve listar mudanças. O instalador e os relatórios ficam em pastas ignoradas. Crie o plano assim:

```powershell
$issueA = [int](Read-Host 'Número da issue de desconto')
$issueB = [int](Read-Host 'Número da issue de reposição')
if ($issueA -lt 1 -or $issueB -lt 1 -or $issueA -eq $issueB) { throw 'Informe duas issues diferentes.' }
$modeloA = Read-Host 'Modelo Codex para a regra de desconto'
$modeloB = Read-Host 'Modelo Codex para a regra de estoque'
if (-not $modeloA -or -not $modeloB) { throw 'Selecione modelos disponíveis no seu Codex.' }

$base = (Get-Location).Path
$sha = git rev-parse HEAD
if ($LASTEXITCODE -ne 0 -or (git status --porcelain)) { throw 'Use um checkout limpo do laboratório.' }
$comum = "Leia AGENTS.md e .agents/skills/lab-qualidade/SKILL.md, atue como Builder, use somente dados fictícios. Base: $sha. Não use rede, credenciais, Git write ou deploy. Mostre os testes realmente executados e as pendências."
$plan = @{
  version = 1; strategy = 'parallel'; workers = @(
    @{ id = "card-$issueA"; provider = 'codex'; mode = 'write'; isolate = $true; cwd = $base
       model = $modeloA; effort = 'medium'
       task = "Issue #${issueA}: siga o card A em docs/LABORATORIO.md. Altere somente lab/precos.py, acrescente os doctests e rode python -m doctest -v lab/precos.py. $comum" }
    @{ id = "card-$issueB"; provider = 'codex'; mode = 'write'; isolate = $true; cwd = $base
       model = $modeloB; effort = 'low'
       task = "Issue #${issueB}: siga o card B em docs/LABORATORIO.md. Altere somente lab/estoque.py, acrescente os doctests e rode python -m doctest -v lab/estoque.py. $comum" }
  )
}
$planFile = Join-Path $base '.local/plano-lab.json'
[IO.File]::WriteAllText($planFile, ($plan | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
python $Alethe validate $planFile
if ($LASTEXITCODE -ne 0) { throw 'Plano inválido.' }
python $Alethe dry-run $planFile
if ($LASTEXITCODE -ne 0) { throw 'A prévia falhou. Não inicie os workers.' }
```

Na prévia, confirme dois workers, os modelos e o isolamento. `dryRun: true` confirma somente a prévia, não que alguém trabalhou. Se o seu catálogo só tiver um modelo elegível, mantenha o mesmo e diferencie o esforço. Não cole logs de autenticação nem credenciais.

## Execute e acompanhe

Mova os cards para In progress e rode **uma única vez**:

```powershell
$rodada = Join-Path (Get-Location).Path ('.local/rodada-' + (Get-Date -Format 'yyyyMMdd-HHmmss-fff'))
if (Test-Path $rodada) { throw 'A rodada já existe.' }
python $Alethe run $planFile --run-dir $rodada
$saidaAlethe = $LASTEXITCODE
if (Test-Path (Join-Path $rodada 'state.json')) {
    python $Alethe report $rodada --format html --write (Join-Path $rodada 'report.html') --no-open
}
"Saída do Alethe: $saidaAlethe | Pasta: $rodada"
```

Enquanto roda, abra outro PowerShell e leia o `state.json` daquela pasta, sem iniciar outra cópia. Quando acabar, abra `report.html` no navegador. Compare estado, saída, modelo registrado quando disponível, tokens, resultado e diff. Um worker pode sinalizar “done” e ainda não atender à issue; trate como material para revisão.

## Da worktree à PR

1. No estado da rodada, encontre `workers → card-N → worktree`. Use `git -C "$wt" status --short` e `git -C "$wt" diff HEAD`; leia também os arquivos novos, que podem não aparecer nesse diff. Rejeite mudanças fora do escopo.
2. Rode os doctests do arquivo nessa worktree. Confira os casos de borda, não apenas a mensagem do agente. Uma worktree em detached HEAD é normal; use a sua cópia principal e uma **branch nova** para publicar o arquivo revisado.
3. Na cópia limpa, crie a branch (`git switch -c feat/desconto`), confira que está no commit-base esperado, e copie somente `lab/precos.py` da worktree A para a sua cópia. Faça `git add -- lab/precos.py`, `git diff --cached`, rode os testes, faça commit e envie `git push -u origin feat/desconto`. Abra PR na sua cópia e escreva `Refs #N` com o número real. Para a segunda PR, volte à base limpa e crie outra branch (por exemplo `feat/reposicao`), usando somente `lab/estoque.py`.
4. Mova para In review. Pode copiar [o workflow de exemplo](../exemplos/ci.yml) para `.github/workflows/lab.yml` na sua cópia para rodar o mesmo teste em PRs. Habilite Actions se necessário. CI verde deve corresponder ao commit que será mesclado.
5. Após revisão de outro agente ou pessoa, critérios aceitos e CI verde, faça o merge na sua cópia. **Done** só quando a issue toda, e não só a PR, estiver aceita. Registre a evidência no card e feche a issue.

Não rode o Git contra o repositório original arquivado. Não faça merge de uma sugestão só porque ela compilou.
