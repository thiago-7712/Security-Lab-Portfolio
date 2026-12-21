# Registro de achados

> Estado consolidado em 20/12/2026. Reproduzido significa que houve execução observada; candidato por inspeção não deve ser descrito como comportamento confirmado.

## SEC-001 — chave pública do recibo não ancorada em fonte confiável

- **Severidade preliminar:** Alta.
- **Estado:** reproduzido, corrigido e testado no laboratório.
- **Cenário:** um recibo inicialmente DENY é alterado para ALLOW, assinado com uma chave Ed25519 criada pelo atacante e substituído pela chave pública correspondente.
- **Evidência:** o teste adversarial verifica que a assinatura do atacante é rejeitada.
- **Causa:** a assinatura só demonstra que o corpo corresponde à chave usada; não prova que essa chave pertence ao emissor autorizado.
- **Correção local:** a verificação usa a chave pública derivada da chave confiável local, e não uma chave fornecida no recibo.
- **Risco residual:** a chave privada é gerada em memória. Não há persistência, rotação, key_id ou gestão de chaves de produção.

## SEC-002 — chave Pix fora do hash da ação

- **Severidade preliminar:** Alta.
- **Estado:** reproduzido, corrigido e testado localmente.
- **Cenário:** emitir recibo para uma chave sintética e entregar ao PEP uma proposta equivalente com a chave alterada.
- **Evidência:** o PEP retorna REJECTED_ACTION_MISMATCH e o ledger permanece sem efeitos.
- **Causa:** o destino efetivo não estava integralmente vinculado ao hash da ação.
- **Correção local:** pix_key foi incluída no hash canônico junto com beneficiário, valor e moeda.
- **Limite:** a cobertura automatizada verifica a alteração isolada da chave de destino.

## H-003/H-004 — precisão monetária e validação de valores

- **Severidade preliminar:** Média.
- **Estado:** corrigido e testado para os casos escritos.
- **Cenário:** valores de ponto flutuante, boolean, zero, negativos, não finitos e com precisão superior a duas casas.
- **Evidência:** testes verificam conversão exata para unidades menores e rejeição de entradas inválidas.
- **Correção local:** conversão com Decimal; exige valor positivo, finito e no máximo duas casas decimais.
- **Limite:** os testes não cobrem todas as entradas ou regras monetárias possíveis.

## H-005 — carregamento de policy fail-closed

- **Severidade preliminar:** Alta.
- **Estado:** corrigido e testado nos casos escritos.
- **Cenário:** arquivo ausente, JSON malformado, JSON cujo topo não é objeto, policy vazia ou campos obrigatórios ausentes.
- **Evidência:** loader rejeita arquivo ausente, JSON malformado e estrutura não-objeto; PDP nega policy incompleta ou sem beneficiários.
- **Correção local:** o loader não substitui configuração inválida por policy permissiva; o PDP verifica estrutura e campos obrigatórios.
- **Limite:** a validação cobre cenários locais específicos, não uma configuração de produção.

## H-006 — autenticação do webhook

- **Severidade preliminar:** Alta.
- **Estado:** corrigido e testado nos casos escritos.
- **Cenário:** token de ambiente ausente, token apresentado incorreto e token correto.
- **Evidência:** os dois primeiros cenários retornam 401 sem alterar a inbox; o token correto processa evento sintético.
- **Correção local:** token é obrigatório e a comparação usa hmac.compare_digest.
- **Risco residual:** assinatura do corpo, replay de eventos, validação completa do schema e minimização/redação de logs não foram demonstrados. O webhook registra o objeto recebido no log local.

## H-007 — concorrência no consumo do mesmo recibo

- **Severidade preliminar:** Alta.
- **Estado:** falha reproduzida; mitigação local testada para threads que compartilham a mesma instância de PEP.
- **Cenário:** duas threads executam simultaneamente o mesmo recibo.
- **Evidência:** antes da correção, duas execuções foram observadas; depois, uma thread executa e a outra recebe REJECTED_REPLAY. O ledger registra um efeito.
- **Correção local:** threading.Lock protege a verificação do conjunto usado, a marcação de consumo e a chamada ao ledger.
- **Limite:** o Lock só coordena threads que compartilham a mesma instância de Pep.

## H-008 — replay entre instâncias e processos

- **Severidade preliminar:** Alta.
- **Estado:** pendente.
- **Cenário:** consumir um recibo em PEP A e tentar reutilizá-lo em PEP B ou após reinício.
- **Risco:** self.used é local à instância e vive em memória; não é armazenamento compartilhado durável.
- **Próximo passo:** teste com duas instâncias e avaliação de armazenamento durável/atômico. Não declarar proteção distribuída.

## H-009 — timeout depois do efeito

- **Severidade preliminar:** Alta.
- **Estado:** falha reproduzida; mitigação local testada para o simulador.
- **Cenário:** ledger registra o efeito e depois lança ProviderTimeout; uma tentativa repetida poderia duplicá-lo.
- **Evidência:** antes da correção, duas entradas no ledger; depois, o recibo permanece consumido e a segunda tentativa não gera outro efeito.
- **Correção local:** PEP marca receipt_id como usado antes da chamada externa, dentro da seção crítica.
- **Limites:** at-most-once em memória, não exactly-once. Reinício perde estado; se timeout ocorrer antes do efeito, o recibo também fica consumido; conciliação e idempotência durável ainda são necessárias.

## H-010 — moeda da proposta diferente da policy

- **Severidade preliminar:** Média.
- **Estado:** reproduzido, corrigido e testado nos cenários escritos.
- **Cenário:** proposta em USD com policy em BRL.
- **Evidência:** o PDP nega a divergência; alteração de moeda depois da emissão é rejeitada pelo PEP por mismatch de hash.
- **Correção local:** comparação explícita da moeda no PDP; a moeda já participa do hash da ação.
- **Limite:** não há câmbio, múltiplas moedas operacionais ou validação ISO abrangente.

## OBS-001 — permissões amplas na policy do Observer

- **Severidade preliminar:** Alta, caso a policy seja efetivamente anexada a uma identidade do Observer.
- **Estado:** inspeção estática, proposta mínima ilustrativa e dois testes locais de allowlist; validação efetiva pendente.
- **Permissões questionadas:** s3:*, kms:Decrypt, kms:CreateGrant, logs:DeleteLogGroup, iam:PassRole e lambda:UpdateFunctionConfiguration; também há escopo de recurso wildcard.
- **Impacto potencial:** permitir capacidades de leitura/alteração, delegação ou administração que excedem o papel observador.
- **Ação:** comparar a policy ampla com infra/observer-role-policy-proposed.json e testar a lista de ações/recursos da proposta.
- **Limite:** não houve AWS IAM Policy Simulator, Access Analyzer ou validação de permissões efetivas. A policy isolada não prova permissões efetivas, que também dependem de trust policy, permission boundaries, SCPs e políticas de recurso.

## Prioridade restante

1. H-008 — replay entre instâncias/processos.
2. OBS-001 — validar os requisitos reais de recursos e provar não interferência.
3. Confirmar CI e scanners na branch pública.
4. Finalizar apresentação técnica.
