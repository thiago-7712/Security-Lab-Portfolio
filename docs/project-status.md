# Estado do projeto

**Data de referência:** 20/12/2026  
**Progresso estimado:** 70% (estimativa provisória, não nota nem aprovação).  
**Ambiente de referência:** Kali Linux via WSL2, Python 3.14.10, pytest 9.1.1.  
**Última regressão completa registrada:** 25 passed in 0.51s.

## Fases

### Fase 1 — Reconhecimento

**Estado:** concluída documentalmente.

- Leitura dos módulos e políticas relevantes.
- Modelo de ameaças com ativos, atores, fronteiras e cenários.
- Dois problemas reproduzidos originalmente: SEC-001 e SEC-002.
- Hipóteses adicionais catalogadas com severidade preliminar e evidência necessária.

### Fase 2 — Prova e correção

**Estado:** principais correções locais testadas.

- SEC-001: chave pública confiável no verificador; teste contra chave do atacante passa. Limite: chave efêmera em memória.
- SEC-002: pix_key vinculada ao hash; teste de alteração isolada passa.
- H-003/H-004: Decimal e validação monetária; testes dos casos escritos passam.
- H-005: loader e PDP falham de forma segura nos cenários cobertos.
- H-006: token obrigatório no webhook e comparação segura; testes dos casos escritos passam.
- H-010: divergência de moeda é negada; alteração pós-emissão é rejeitada pelo hash.
- Os sete testes originais foram mantidos e continuam passando.

### Fase 3 — Desafios avançados

**Estado:** parcial.

- A — concorrência: mitigação com Lock testada para threads na mesma instância de PEP.
- C — falha após o efeito: consumo prévio do recibo evita retry duplicado no cenário local; não oferece idempotência distribuída.
- D — Observer/IAM: análise estática e proposta de policy mínima iniciadas; não há validação efetiva AWS.
- H-008 — replay entre instâncias/processos: pendente.
- B — entrada não confiável/IA: não selecionado nesta etapa.

## Entrega e apresentação

- README, RELATORIO, DESAFIO, threat model, findings e arquitetura documentados.
- ADR-001 é uma decisão provisória para a implementação local.
- Workflow CI foi atualizado para executar a suíte completa; resultado remoto deve ser confirmado na execução do GitHub Actions.
- Apresentação e entrevista simulada permanecem pendentes.

## Resultados de teste

Estado local de referência:

~~~text
collected 25 items
25 passed in 0.51s
~~~

Validação independente do snapshot publicado: 25 passed em Python 3.13.5 / pytest 9.0.2. CI remota precisa confirmar a execução da matriz e de eventuais testes adicionais de policy.

## Regra de evidência

Não transformar inspeção estática em confirmação de exploração. Não declarar correção sem teste. Não declarar segurança de produção a partir de testes locais. Manter explícitos os riscos de chave efêmera, replay entre processos, timeout e conciliação, webhook e IAM efetivo.
