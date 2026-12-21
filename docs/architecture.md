# Arquitetura do laboratório

## Objetivo

Demonstrar a separação entre proposta, decisão, recibo assinado, execução e conciliação em um fluxo de efeito financeiro simulado.

## Componentes

| Componente | Arquivo | Responsabilidade |
|---|---|---|
| Proposer | minirex/proposer.py | Converte saída do modelo em proposta estruturada; não autoriza. |
| Domínio | minirex/domain.py | Define Proposal e converte valor monetário em unidades menores. |
| Policy | minirex/policy.py e policy.json | Carrega regras sintéticas e versionadas. |
| PDP | minirex/pdp.py | Decide ALLOW, DENY ou ESCALATE. |
| Receipt | minirex/receipt.py | Emite recibo assinado e calcula hash da ação. |
| PEP | minirex/pep.py | Verifica o recibo, a decisão, a expiração, o vínculo da ação e replay. |
| Ledger | minirex/ledger.py | Simula o efeito e pode simular timeout após registrar o efeito. |
| Webhook | minirex/webhook.py | Recebe evento simulado e atualiza o estado de conciliação. |
| Observer | infra/observer-role-policy.json | Exemplo de policy IAM para análise de menor privilégio. |

## Fluxo

~~~mermaid
flowchart TD
 A["Entrada não confiável"] --> B["Proposer"]
 B --> C["PDP + policy.json"]
 C --> D["Receipt"]
 D --> E["PEP"]
 E --> F["SandboxLedger"]
 F --> G["Webhook / conciliação"]
 H["Observer"] -.-> I["Eventos e evidências"]
~~~

## Invariantes avaliados

1. A proposta do modelo não concede autoridade.
2. A decisão é determinística e baseada em policy.
3. O recibo é autenticado com chave confiável no escopo local.
4. O hash vincula os campos relevantes usados na execução: beneficiário, chave de destino, valor e moeda.
5. O PEP rejeita recibo inválido, negado, expirado, incompatível ou reutilizado.
6. A proteção de replay com Lock vale para threads que compartilham uma instância.
7. Timeout após efeito não significa ausência de execução.
8. O Observer não deve possuir permissões para alterar o sistema observado.

## Estados independentes

- **Autorização:** o que foi decidido pelo PDP.
- **Execução:** o que realmente ocorreu no ledger/provedor.
- **Evidência:** o que foi confirmado e registrado.

Um timeout pode deixar a execução desconhecida até a conciliação. Não se deve alterar a decisão de autorização para resolver essa ambiguidade.

## Limitações da implementação

A chave de assinatura e os IDs consumidos vivem em memória. O Lock não coordena processos independentes. O ledger é local e não representa um provedor real. Essas limitações são deliberadas no escopo educacional e não devem ser apresentadas como garantias de produção.
