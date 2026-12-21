# Modelo de ameaças

**Escopo:** implementação local do laboratório, com dados sintéticos. Severidades são preliminares e não representam avaliação de um ambiente de produção.

## Objetivo

Verificar se a proposta permanece sem autoridade, se o PDP toma a decisão a partir da policy e se o PEP executa apenas uma ação coberta por recibo válido.

## Ativos

- Decisão de autorização.
- Autenticidade do recibo e chave de assinatura.
- Beneficiário, chave de destino, valor e moeda.
- Estado de consumo dos recibos.
- Registro do efeito simulado.
- Eventos de webhook e estado de conciliação.
- Policy e evidências.
- Isolamento e permissões do Observer.

## Atores e cenários

| Ator | Cenário considerado |
|---|---|
| Modelo ou documento | Produzir dados/instruções manipuladas para influenciar uma proposta. |
| Solicitante | Alterar beneficiário, chave, valor ou moeda. |
| Atacante de recibo | Modificar corpo, decisão, assinatura ou chave apresentada. |
| Chamador de webhook | Enviar evento sem token válido ou repetir evento. |
| Execuções concorrentes | Apresentar o mesmo recibo simultaneamente. |
| Provedor simulado | Aplicar o efeito e não responder a tempo. |
| Identidade Observer | Ter permissões além das necessárias, caso a policy fosse anexada. |

## Fronteiras de confiança

| Fronteira | Controle esperado |
|---|---|
| Entrada → Proposer | Parsing estrito; a saída continua sendo dado não confiável. |
| Proposer → PDP | Validar beneficiário, valor, moeda e demais campos. |
| PDP → Receipt | Emitir recibo somente a partir da decisão e ação avaliadas. |
| Receipt → PEP | Verificar origem confiável, decisão, expiração e hash da ação. |
| PEP → ledger | Impedir replay no escopo de estado disponível. |
| Provedor → Webhook | Autenticar, validar schema e deduplicar eventos. |
| Observer → infraestrutura | Permitir apenas leitura/gravação necessária, sem poderes administrativos. |

## Estado dos cenários

| ID | Cenário | Estado |
|---|---|---|
| SEC-001 | Substituir chave pública e forjar ALLOW | Corrigido e testado localmente. |
| SEC-002 | Alterar chave Pix após emissão | Corrigido e testado localmente. |
| H-003/H-004 | Valores inválidos e precisão monetária | Corrigido nos casos cobertos. |
| H-005 | Policy ausente, inválida ou incompleta | Corrigido nos casos cobertos. |
| H-006 | Webhook sem token válido | Token obrigatório testado; assinatura do corpo e replay pendentes. |
| H-007 | Duas threads usando a mesma instância | Mitigação local testada. |
| H-008 | Replay entre instâncias/processos | Pendente. |
| H-009 | Timeout depois do efeito | Mitigação em memória testada; recuperação durável pendente. |
| H-010 | Moeda diferente da policy | Corrigido nos casos cobertos. |
| OBS-001 | Observer com permissões de mutação | Inspeção estática; validação efetiva pendente. |
| H-011 | Proposer aceita texto além do JSON | Correção implementada nesta branch; testes novos ainda precisam ser executados. |

## Critério de evidência

Distinguir entre comportamento reproduzido por teste, inspeção estática, correção testada e item ainda não testado. Um teste aprovado confirma apenas o cenário exercitado.
