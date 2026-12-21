# Estado do projeto

**Data de referência:** 21/12/2026  
**Progresso estimado:** 70% (estimativa provisória, não nota nem aprovação).  
**Ambiente de referência:** Kali Linux via WSL2, Python 3.14.10, pytest 9.1.1.  
**Regressão local de referência:** 25 passed in 0.51s.  
**Snapshot público independente:** 27 passed in 0.20s (Python 3.13.5 / pytest 9.0.2).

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
- D — Observer/IAM: análise estática, proposta mínima ilustrativa e dois testes locais da allowlist; validação efetiva em AWS não realizada.
- H-008 — replay entre instâncias/processos: pendente.
- B — entrada não confiável/IA: não selecionado nesta etapa.

### Entrega e CI

- README, RELATORIO, DESAFIO, threat model, findings, arquitetura, ADR provisória e relatório de CI publicados.
- Testes públicos: 27 passaram na validação independente.
- CI remota passou em Python 3.12, 3.13 e 3.14.
- Ruff e cobertura passaram; cobertura de statements de minirex: 91%.
- pip-audit não encontrou vulnerabilidades conhecidas nas dependências resolvidas.
- CodeQL concluiu e enviou resultados ao GitHub; alertas devem ser revisados na aba Security.
- Gitleaks examinou 13 commits / aprox. 93,60 KB e reportou zero achados.
- Apresentação e entrevista simulada permanecem pendentes.

## Evidências de CI

Todos os workflows foram concluídos com sucesso no commit `d27ee043cba5743a0c3ab829f525e66959eb367e`:

- [Python CI](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120082)
- [Code Quality](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120087)
- [Dependency Audit](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120119)
- [CodeQL](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120031)
- [Gitleaks](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024)

## Regra de evidência

Não transformar inspeção estática em confirmação de exploração. Não declarar correção sem teste. Não declarar segurança de produção a partir de testes locais. Manter explícitos os riscos de chave efêmera, replay entre processos, timeout e conciliação, webhook e IAM efetivo.
