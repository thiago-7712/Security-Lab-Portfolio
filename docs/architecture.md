# Arquitetura do laboratório

## Objetivo

O código representa um fluxo de autorização e execução com dados sintéticos. O componente que prepara uma proposta não decide se ela pode ser executada.

## Componentes

| Componente | Arquivo | Papel |
|---|---|---|
| Proposer | `minirex/proposer.py` | Faz parsing de um único objeto JSON e cria a proposta. |
| Domínio | `minirex/domain.py` | Define `Proposal` e converte valor em unidades menores. |
| Policy | `minirex/policy.py`, `policy.json` | Carrega as regras locais. |
| PDP | `minirex/pdp.py` | Aplica as regras e retorna ALLOW, DENY ou ESCALATE. |
| Receipt | `minirex/receipt.py` | Emite recibo assinado e calcula o hash da ação. |
| PEP | `minirex/pep.py` | Verifica o recibo e controla o consumo local antes de chamar o ledger. |
| Ledger | `minirex/ledger.py` | Registra um efeito simulado e pode lançar timeout após o registro. |
| Webhook | `minirex/webhook.py` | Processa evento sintético para conciliação. |
| Observer | `infra/observer-role-policy*.json` | Material para análise estática de IAM, não implantado. |

## Fluxo

```mermaid
flowchart TD
 A["Entrada não confiável"] --> B["Proposer"]
 B --> C["PDP + policy"]
 C --> D["Receipt assinado"]
 D --> E["PEP"]
 E --> F["Ledger simulado"]
 F --> G["Webhook / conciliação"]
 H["Observer"] -.-> I["Eventos e evidências"]
```

## Controles observados

- A proposta não tem autoridade para liberar a própria execução.
- O PDP aplica limites e lista de beneficiários.
- O recibo é verificado com chave pública derivada da chave privada confiável do emissor local.
- O hash inclui beneficiário, chave Pix, valor e moeda.
- O PEP valida assinatura, decisão, expiração, correspondência da ação e replay.
- O `threading.Lock` coordena threads que usam a mesma instância de PEP.
- O recibo é marcado como consumido antes da chamada ao ledger.

## Limitações

A chave de assinatura e os identificadores consumidos vivem em memória. O lock não coordena processos ou instâncias independentes. O consumo prévio evita repetição após timeout em alguns cenários, mas pode impedir retry quando nenhum efeito foi aplicado. O ledger é local. O webhook não demonstra assinatura do corpo nem deduplicação. A policy do Observer não foi aplicada nem avaliada em uma conta AWS.
