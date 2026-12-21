# Modelo de ameaças

> Modelo do laboratório local e sintético. Severidades são preliminares e dependem do cenário e do impacto demonstrado.

## Objetivo e premissas

O laboratório avalia se a proposta gerada a partir de entrada não confiável permanece sem autoridade própria; se o PDP toma decisão determinística; se o recibo autentica a decisão e a ação completa; e se o PEP executa somente uma ação autorizada e ainda não consumida.

Premissas:

- Modelo de linguagem e conteúdo documental podem ser manipulados.
- O ledger é simulado e não movimenta dinheiro real.
- A policy IAM é um exemplo estático; nenhuma permissão AWS foi efetivamente exercida.
- Um timeout pode ocorrer depois do efeito.
- Ausência de teste não é evidência de segurança.

## Ativos

1. Integridade da decisão ALLOW, DENY ou ESCALATE.
2. Autenticidade dos recibos e proteção da chave de assinatura.
3. Beneficiário, chave de destino, valor e moeda autorizados.
4. Consumo único e estado de replay dos recibos.
5. Estado real do efeito no ledger/provedor.
6. Integridade dos eventos de webhook e do estado de conciliação.
7. Política de autorização, logs e evidências.
8. Isolamento do Observer e menor privilégio.

## Atores e capacidades consideradas

| Ator | Capacidade ou risco |
|---|---|
| Modelo/documento | Influenciar uma proposta com dados ou instruções manipuladas; não deve possuir autoridade de execução. |
| Solicitante | Enviar proposta com beneficiário, chave, valor ou moeda alterados. |
| Atacante de recibo | Alterar corpo, decisão, assinatura ou chave pública apresentada. |
| Chamador de webhook | Enviar evento falso, incompleto, repetido ou sem token válido. |
| Execuções concorrentes | Repetir simultaneamente o mesmo recibo em threads ou instâncias. |
| Provedor simulado | Aplicar o efeito e não responder a tempo. |
| Identidade Observer | Usar permissões além das necessárias, caso a policy seja anexada. |

## Fronteiras de confiança

| Fronteira | Dados | Controle esperado |
|---|---|---|
| Documento/LLM → Proposer | Texto e JSON não confiáveis | Parsing e validação; nenhuma autoridade implícita. |
| Proposer → PDP | Proposta estruturada | Validação de campos, valor, moeda e regras. |
| PDP → Receipt | Decisão e ação | Emissor confiável, policy versionada e vínculo integral da ação. |
| Receipt → PEP | Recibo e proposta | Assinatura ancorada, decisão ALLOW, expiração, hash completo e consumo. |
| PEP → provedor | Comando de efeito | Idempotência, timeout explícito e reconciliação. |
| Provedor → Webhook | Evento externo | Autenticação, schema, integridade e deduplicação. |
| Observer → infraestrutura | Permissões e evidências | Menor privilégio, isolamento e observação sem mutação. |

## Cenários e estado

| ID | Cenário | Estado |
|---|---|---|
| SEC-001 | Forjar ALLOW substituindo a chave pública do recibo | Reproduzido, corrigido e testado localmente. |
| SEC-002 | Alterar chave de destino após emissão do recibo | Reproduzido, corrigido e testado localmente. |
| H-003/H-004 | Precisão monetária, zero, negativos e entradas inválidas | Corrigidos e testados nos casos escritos. |
| H-005 | Policy ausente, inválida ou incompleta | Corrigido e testado nos cenários documentados. |
| H-006 | Webhook sem token válido | Corrigido e testado nos cenários documentados. |
| H-007 | Duas threads consumirem o mesmo recibo | Mitigação testada em uma instância compartilhada de PEP. |
| H-008 | Reutilização entre instâncias/processos | Pendente. |
| H-009 | Repetição após timeout pós-efeito | Mitigação at-most-once em memória testada; recuperação durável pendente. |
| H-010 | Moeda da proposta divergir da policy | Corrigido e testado nos cenários documentados. |
| OBS-001 | Observer ter permissões de mutação | Inspeção estática inicial; prova efetiva AWS pendente. |

## Critério de evidência

Classificar cada item como:

- **Confirmado por execução:** teste local reproduz o comportamento.
- **Inspeção estática:** o código ou a policy indicam um risco, ainda sem validação efetiva.
- **Corrigido e testado:** mudança implementada e teste correspondente passa.
- **Não testado/inconclusivo:** falta evidência suficiente.

A severidade não deve ser elevada apenas porque um cenário parece plausível. Registrar pré-condições, impacto e controles compensatórios.
