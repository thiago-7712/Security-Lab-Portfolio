# OBS-001 — análise estática da policy do Observer

## Requisito

O Observer deve observar eventos e registrar evidências, sem possuir poderes desnecessários para alterar o sistema observado.

## Policy ampla analisada

Arquivo: infra/observer-role-policy.json.

| Ação declarada | Risco/justificativa |
|---|---|
| s3:* | Permite mais operações que a gravação necessária de evidência; pode incluir leitura, alteração e exclusão em recursos amplos. |
| kms:Decrypt e kms:CreateGrant | Não são necessárias apenas para assinar evidências; podem ampliar acesso a material criptográfico e concessões. |
| logs:DeleteLogGroup | Permite apagar evidência e não combina com papel de observação. |
| iam:PassRole | Pode permitir delegação de identidade e excede observação. |
| lambda:UpdateFunctionConfiguration | Permite alterar configuração do sistema observado. |
| Resource: * | Aumenta o alcance das permissões e dificulta limitar blast radius. |

SQS ReceiveMessage e GetQueueAttributes podem ser necessários para ler eventos. DeleteMessage modifica o estado da fila e deve ser incluído somente se o desenho de consumo exigir acknowledgement em uma fila dedicada do Observer.

## Proposta mínima ilustrativa

Arquivo: infra/observer-role-policy-proposed.json.

A proposta usa placeholders em vez de ARNs reais. Ela considera apenas:
- leitura de mensagens/atributos em uma fila dedicada;
- gravação de objetos em um prefixo dedicado de evidências;
- assinatura com uma chave KMS específica, caso a assinatura seja requisito;
- gravação em um grupo de logs dedicado.

A policy não deve ser implantada sem substituir os placeholders por ARNs autorizados e confirmar os requisitos do fluxo. Se o Observer não precisar assinar evidências com KMS, remova também kms:Sign.

## Evidência para demonstrar não interferência

1. Teste local estático que verifica a allow-list de ações e a ausência de wildcard de recurso global.
2. Inspeção da policy efetiva da role, incluindo trust policy, permission boundary, SCP e políticas de recurso.
3. IAM Policy Simulator ou IAM Access Analyzer em conta de laboratório, com operações de mutação/administração esperadas como negadas.
4. Teste de integração em conta isolada: Observer recebe apenas eventos da fila dedicada e grava evidências no prefixo autorizado; chamadas de alteração de Lambda, delegação de role, exclusão de logs e ações amplas em S3/KMS devem ser negadas.
5. Verificação de CloudTrail para confirmar as operações realizadas e negadas no escopo do teste.

## Estado e limitações

A proposta é estática e usa placeholders. Nenhuma policy foi aplicada a uma role real. Nenhum IAM Policy Simulator, Access Analyzer ou teste CloudTrail foi executado. Portanto, este documento não prova permissões efetivas nem não interferência em AWS.
