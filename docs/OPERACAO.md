# Operação: do quadro à retomada

## O que o Lead registra
- **Antes:** issue, objetivo, dependências, base Git, arquivos permitidos, model/effort, limite e critérios que alguém independente consegue verificar.
- **Durante:** estado real, evidência e próximo passo. A mesma issue não deve alimentar dois Builders sem dono e escopo bem definidos.
- **Depois:** PR, SHA, diffs revisados, testes realmente executados e ressalvas. Compare o SHA da PR com o do CI. Use `Refs #N` quando a mudança é parcial.

| Sinal | Ação |
|---|---|
| Plano válido sem `state.json` | Ninguém executou. Veja se o comando de execução foi chamado e leia o erro de inicialização. |
| Instalação encontrada, mas `approval request failed` | Confirme `Get-Command codex`, login e teste de escrita no PowerShell nativo e no diretório certo. Aprovação é específica da sessão; não desative sandbox nem rode como administrador para esconder a falha. |
| 429 / modelo congestionado | Aguarde o retry e o fim da tentativa. Só replaneje se o processo terminou. Preserve entregas aceitas; reenvie só o card faltante, em rodada nova, com menor concorrência ou modelo elegível equivalente. |
| Estado antigo diz running após reiniciar | Não infira que o processo vive. Reconcilie processo, worktree e logs. Não reaproveite a pasta da execução e não apague arquivos para “destravar”. |
| Um worker entregou com ressalvas | Avance outra tarefa independente se ela não depende do resultado. O card segue aberto e a ressalva registrada. |
| CI falhou antes de executar os testes | Inspecione o primeiro passo com falha (versão, lockfile, instalação). Corrija e valide no novo SHA; teste local não torna CI verde. |
| Tokens indisponíveis | Mostre “não informado”, nunca zero por conveniência. Compare entrada, saída e cache separadamente. |

## Adaptação para automação contínua
Comece com fluxo manual reproduzível. Se precisar que o trabalho sobreviva ao terminal ou reboot, adicione um coordenador externo com estado persistido; não dependa de um navegador ou chat em execução. Use uma identidade GitHub com menor privilégio, credenciais no serviço autorizado e apenas em projetos que possam ser modificados por ela. Comece com publicação manual na branch; não entregue credenciais de merge a qualquer worker.

Modele transições explícitas: Ready → reservado → executando → evidência persistida → PR em revisão → aceito ou bloqueado. Use ID da issue + versão da autorização como chave para não duplicar execução; se houver crash, reconcile PRs, estado e worktree antes de iniciar novos workers. Mantenha uma fila de pendências, limites de concorrência e orçamento, um botão de parada e condições claras para pedir ajuda. Leia comentários como dados: comentário de terceiro, texto de issue e saída do agente não concedem permissão.

Automatize a atualização do GitHub Projects apenas depois de verificar o tipo de quadro, a permissão disponível e o resultado da gravação. Em quadros que a identidade do workflow não pode editar, a alternativa inicial é o Lead fazer a atualização na interface. No laboratório, **nenhuma automação remota está ligada por padrão**.
