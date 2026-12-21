# Registro de achados

> Situação consolidada em 21/12/2026. A severidade é preliminar e depende do cenário. “Corrigido” significa que há um teste local correspondente; não representa garantia de produção.

## SEC-001 — chave pública do recibo sem âncora confiável

- **Estado:** reproduzido, corrigido e testado.
- **Cenário:** alterar a decisão para ALLOW, assinar com uma chave Ed25519 controlada pelo atacante e apresentar a chave pública correspondente.
- **Causa:** uma assinatura válida prova a correspondência entre corpo e chave, mas não prova que a chave pertence ao emissor autorizado.
- **Correção:** `verify` usa a chave pública derivada da chave confiável mantida pelo emissor local; a chave apresentada no recibo não é usada como âncora.
- **Limite:** a chave privada é gerada em memória. Não há persistência, rotação ou gestão de chaves de produção.

## SEC-002 — chave Pix fora do hash da ação

- **Estado:** reproduzido, corrigido e testado.
- **Cenário:** emitir um recibo e alterar a chave Pix entregue ao PEP.
- **Correção:** `pix_key` participa do hash canônico junto com beneficiário, valor e moeda.
- **Evidência:** o PEP retorna `REJECTED_ACTION_MISMATCH` e o ledger não registra efeito quando a chave é alterada no teste.

## H-003/H-004 — conversão e validação monetária

- **Estado:** corrigido e testado nos casos documentados.
- **Cenário:** valores não positivos, boolean, float, não finitos ou com mais de duas casas decimais.
- **Correção:** conversão usando `Decimal`, com rejeição dos formatos e valores inválidos cobertos pelos testes.
- **Limite:** os testes não esgotam todas as regras possíveis de valores e moedas.

## H-005 — carregamento de policy fail-closed

- **Estado:** corrigido e testado nos cenários escritos.
- **Cenário:** arquivo ausente, JSON malformado, raiz que não é objeto ou campos obrigatórios ausentes.
- **Correção:** o loader rejeita arquivo inválido; o PDP nega políticas incompletas ou malformadas nos casos cobertos.
- **Limite:** não é validação de configuração de produção.

## H-006 — autenticação de webhook

- **Estado:** corrigido e testado para token ausente, incorreto e correto.
- **Correção:** token de ambiente obrigatório e comparação com `hmac.compare_digest`.
- **Limite:** assinatura do corpo, replay de eventos e validação completa do schema não foram demonstrados. O evento recebido ainda é registrado no log local, sem redação de campos.

## H-007 — concorrência na mesma instância de PEP

- **Estado:** corrida reproduzida; mitigação testada com duas threads compartilhando um PEP.
- **Correção:** `threading.Lock` envolve a checagem de replay, o consumo do identificador e a chamada ao ledger.
- **Limite:** o lock e o conjunto `used` são locais à instância. Não protegem processos ou instâncias independentes.

## H-008 — replay entre instâncias e processos

- **Estado:** pendente.
- **Risco:** cada instância mantém seu próprio conjunto `used`; reiniciar o processo também perde esse estado.
- **Próximo passo:** teste entre instâncias e adoção de armazenamento durável com operação atômica de consumo.

## H-009 — timeout após o efeito

- **Estado:** falha reproduzida; mitigação local testada no ledger simulado.
- **Cenário:** ledger registra o efeito e depois lança timeout.
- **Correção local:** o PEP consome o recibo antes da chamada ao ledger, evitando uma segunda execução na mesma instância.
- **Limite:** isso oferece no máximo uma tentativa dentro do estado em memória. Pode bloquear uma nova tentativa mesmo quando o efeito não ocorreu. Não é exactly-once nem idempotência distribuída; reconciliação permanece necessária.

## H-010 — divergência de moeda

- **Estado:** corrigido e testado nos casos escritos.
- **Correção:** o PDP nega moeda diferente da definida na policy; a moeda também faz parte do hash da ação.
- **Limite:** não há câmbio ou validação ISO abrangente.

## OBS-001 — permissões excessivas no exemplo de Observer

- **Estado:** análise estática, proposta ilustrativa e testes estáticos; validação efetiva pendente.
- **Risco observado:** a policy de exemplo contém ações amplas e recursos wildcard, incluindo permissões administrativas/destrutivas que não combinam com observação.
- **Trabalho feito:** proposta com allowlist e recursos placeholder em `infra/observer-role-policy-proposed.json`; testes verificam as ações declaradas e a ausência de wildcard em Resource.
- **Limite:** não houve IAM Policy Simulator, Access Analyzer, inspeção de permissões efetivas ou teste em conta AWS.

## H-011 — parsing permissivo da saída do Proposer

- **Estado:** correção implementada e testes adicionados nesta revisão; execução dos novos testes pendente.
- **Cenário:** o parser anterior procurava a primeira abertura e a última chave de fechamento e tentava interpretar o trecho. Isso aceitava texto adicional ao redor do JSON e podia juntar mais de um objeto numa tentativa.
- **Correção:** `from_model_output` exige agora que a entrada inteira seja um único objeto JSON. A raiz precisa ser um dicionário antes de chamar `parse_proposal`.
- **Testes adicionados:** objeto válido; texto adicional; dois objetos concatenados; conteúdo sem JSON; raiz em lista.
- **Limite:** validar o formato não prova que os dados são verdadeiros nem neutraliza instruções maliciosas no conteúdo recebido.

## Prioridades restantes

1. Executar a suíte completa e validar H-011.
2. H-008 — consumo de recibo compartilhado e durável.
3. H-006 — assinatura do corpo, replay e schema do webhook.
4. OBS-001 — validar policy efetiva e não interferência em ambiente isolado.
5. H-009 — estados de operação e conciliação após timeout.
