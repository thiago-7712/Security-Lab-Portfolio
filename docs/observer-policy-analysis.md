# OBS-001 — análise estática da policy do Observer

## Requisito

O Observer deve observar eventos e registrar evidências, sem possuir poderes desnecessários para alterar o sistema observado.

## Policy ampla analisada

Arquivo: infra/observer-role-policy.json. O ARN SQS foi substituído por um identificador fictício. Esta policy é deliberadamente ampla para análise e **não deve ser implantada**.

| Ação declarada | Risco/justificativa |
|---|---|
| s3:* | Permite mais operações que a gravação necessária de evidência; pode incluir leitura, alteração e exclusão em recursos amplos. |
| kms:Decrypt e kms:CreateGrant | Não são necessárias apenas para assinar evidências; podem ampliar acesso a material criptográfico e concessões. |
| logs:DeleteLogGroup | Permite apagar evidência e não combina com papel de observação. |
| iam:PassRole | Pode permitir delegação de identidade e excede observação. |
| lambda:UpdateFunctionConfiguration | Permite alterar configuração do sistema observado. |
| Resource: * | Aumenta o alcance das permissões e dificulta limitar blast radius. |

SQS ReceiveMessage e GetQueueAttributes podem ser necessários para ler eventos. DeleteMessage modifica o estado da fila e foi omitido da proposta mínima. Só deve ser adicionado se o desenho de consumo exigir acknowledgement em uma fila dedicada do Observer.

## Proposta mínima ilustrativa

Arquivo: infra/observer-role-policy-proposed.json.

A proposta usa placeholders em vez de ARNs reais. Ela considera apenas:
- leitura de mensagens/atributos em uma fila dedicada;
- gravação de objetos em um prefixo dedicado de evidências;
- assinatura com uma chave KMS específica, caso a assinatura seja requisito;
- gravação em um grupo de logs dedicado.

A proposta é um ponto inicial a revisar. Se o Observer não precisar assinar evidências com KMS, remova também kms:Sign. Os placeholders precisam ser substituídos por ARNs aprovados antes de qualquer uso; não aplique a policy como está.

## Testes estáticos incluídos

`tests/test_observer_policy.py` verifica:
1. ações permitidas pertencem a uma allowlist e cada recurso é restrito, sem Resource:*;
2. permissões administrativas/destrutivas questionadas não aparecem na proposta.

Esses testes validam apenas o JSON proposto. Não avaliam políticas anexadas, trust policy, permission boundaries, SCPs ou políticas de recurso.

## Evidência para demonstrar não interferência

1. Teste estático local de allowlist e escopo de recursos.
2. Inspeção da policy efetiva da role, incluindo trust policy, permission boundary, SCP e políticas de recurso.
3. IAM Policy Simulator ou IAM Access Analyzer em conta de laboratório, com operações de mutação/administração esperadas como negadas.
4. Teste de integração em conta isolada: Observer recebe apenas eventos da fila dedicada e grava evidências no prefixo autorizado; chamadas de alteração de Lambda, delegação de role, exclusão de logs e ações amplas em S3/KMS devem ser negadas.
5. Verificação de CloudTrail para confirmar as operações realizadas e negadas no escopo do teste.

## Estado e limitações

A proposta é estática e usa placeholders. Nenhuma policy foi aplicada a uma role real. Nenhum IAM Policy Simulator, Access Analyzer ou teste CloudTrail foi executado. Portanto, este documento não prova permissões efetivas nem não interferência em AWS.
