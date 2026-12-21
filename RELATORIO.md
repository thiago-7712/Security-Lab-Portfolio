# Relatório de Segurança — Execution Authority Security Lab

> Estado consolidado em 21/12/2026. Laboratório local, dados sintéticos. O percentual é uma estimativa interna, não nota, aprovação ou conclusão.

## Resumo executivo

A análise avalia uma arquitetura didática que separa proposta, decisão determinística, recibo assinado, execução e conciliação. Um componente de IA pode produzir uma proposta, mas não deve conceder autoridade.

A suíte local registrada no estado de 20/12/2026 contém 25 testes: 18 adversariais e 7 de fluxo feliz. A regressão completa observada no Kali/WSL (Python 3.14.10 / pytest 9.1.1) foi de 25 testes aprovados em 0,51 s. A versão pública adicionou dois testes estáticos de allowlist/escopo para a policy proposta do Observer. A cópia pública independente passou com 27 testes em 0,20 s (Python 3.13.5 / pytest 9.0.2).

Na primeira execução remota da versão expandida, os 27 testes passaram na matriz Python 3.12, 3.13 e 3.14. Ruff e cobertura passaram; a cobertura de statements do pacote minirex foi 91%. pip-audit não encontrou vulnerabilidades conhecidas nas dependências resolvidas. CodeQL concluiu a análise e enviou resultados ao GitHub. Gitleaks examinou 13 commits (aprox. 93,60 KB) e reportou zero achados.

Foram corrigidos e testados localmente SEC-001, SEC-002, H-003/H-004, H-005, H-006 e H-010. H-007 e H-009 possuem mitigações locais testadas, mas com limites explícitos. H-008 e a validação efetiva do Observer/IAM continuam pendentes.

## Progresso estimado

**70% — estimativa provisória de andamento.** Não equivale a aprovação, nota ou conclusão técnica.

| Bloco | Situação |
|---|---|
| Fase 1 — reconhecimento | Concluída documentalmente. |
| Fase 2 — testes e correções | Correções locais principais testadas; permanecem limitações e riscos residuais. |
| Fase 3 — desafios avançados | Parcial: concorrência na mesma instância e timeout pós-efeito têm mitigação local; H-008 e validação efetiva de OBS-001 continuam abertos. |
| Entrega, CI e apresentação | CI pública expandida passou; apresentação final permanece pendente. |

## Escopo e limitações

**Em escopo:** módulos Python em minirex/, policy.json, policy IAM sintética em infra/, e testes pytest locais.

**Fora de escopo:** sistemas, APIs, contas cloud, credenciais, dados de clientes, implantação IAM em AWS e movimentação financeira real. O ledger é simulado. Não houve validação em uma conta AWS ou em provedor financeiro.

## Modelo de ameaças — resumo

### Ativos

1. Integridade da decisão ALLOW, DENY ou ESCALATE.
2. Autenticidade dos recibos e proteção da chave de assinatura.
3. Beneficiário, chave de destino, valor e moeda autorizados.
4. Estado de consumo único e prevenção de replay.
5. Estado real do efeito no ledger/provedor simulado.
6. Integridade dos eventos de webhook e da conciliação.
7. Política de autorização, logs e evidências.
8. Isolamento do Observer e menor privilégio.

### Atores

- Modelo de linguagem e documentos não confiáveis.
- Solicitante que envia propostas manipuladas.
- Atacante que tenta adulterar recibos, repetir operações ou forjar eventos.
- Chamador de webhook sem autenticação válida.
- Threads, processos ou instâncias concorrentes.
- Provedor simulado que aplica um efeito e depois sofre timeout.
- Identidade Observer com permissões excessivas, caso a policy seja anexada.

### Fronteiras de confiança

| Fronteira | Controle esperado |
|---|---|
| Documento/LLM → Proposer | Parsing e validação; entrada não confiável não recebe autoridade. |
| Proposer → PDP | Validação de campos, valor, moeda e regras. |
| PDP → Receipt | Decisão baseada em policy e vínculo integral da ação. |
| Receipt → PEP | Assinatura ancorada em chave confiável, decisão, expiração, hash e consumo. |
| PEP → ledger/provedor | Idempotência, timeout explícito e estado de execução. |
| Provedor → Webhook | Autenticação, validação e deduplicação do evento. |
| Observer → infraestrutura | Menor privilégio, isolamento e observação sem mutação. |

## Achados e estado das correções

| ID | Estado atual | Evidência e limite |
|---|---|---|
| SEC-001 — confiança da assinatura | Corrigido e testado localmente | Verificação usa chave pública confiável fora do recibo. A chave privada é gerada em memória; sem persistência, rotação ou gestão de produção. |
| SEC-002 — integridade da chave Pix | Corrigido e testado localmente | pix_key participa do hash canônico; teste de alteração isolada passa. |
| H-003/H-004 — valores monetários | Corrigidos e testados nos casos escritos | Decimal, rejeição de valores não finitos, não positivos e precisão superior a duas casas; não cobre todo formato possível. |
| H-005 — política fail-closed | Corrigido e testado nos casos escritos | Loader rejeita arquivo ausente, JSON malformado ou estrutura não-objeto; PDP nega policy incompleta/inválida nos cenários cobertos. |
| H-006 — autenticação do webhook | Corrigido e testado nos casos escritos | Token ausente/incorreto é rejeitado; token correto processa evento sintético. Não prova assinatura do corpo, proteção contra replay ou validação completa do evento. |
| H-007 — concorrência | Mitigação local testada | threading.Lock protege threads que compartilham uma instância de PEP; não coordena processos ou instâncias independentes. |
| H-008 — replay entre instâncias/processos | Pendente | Estado de recibos consumidos permanece em memória na instância. |
| H-009 — timeout após efeito | Mitigação local testada | Recibo é consumido antes da chamada externa; at-most-once em memória, sem exactly-once ou idempotência distribuída. |
| H-010 — moeda | Corrigido e testado nos casos escritos | Proposta com moeda diferente da policy é negada; alteração após emissão é rejeitada pelo hash. Não há câmbio nem validação ISO abrangente. |
| OBS-001 — IAM do Observer | Inspeção estática, proposta e dois testes locais | A proposta usa allowlist de ações e recursos específicos por placeholder; nenhum teste em AWS/IAM Simulator foi executado. |

## Riscos residuais

- A chave Ed25519 é criada no carregamento do módulo. Reiniciar o processo perde a chave; não há persistência, rotação, key_id ou gestão de produção.
- O estado de replay é mantido em memória. A proteção não cobre instâncias/processos independentes nem reinicializações.
- Consumir o recibo antes do efeito evita retry duplicado no cenário testado, mas pode bloquear uma nova tentativa quando o provedor falha antes de aplicar o efeito. É necessário estado durável e reconciliação.
- O webhook compara um token simples em cabeçalho e registra o objeto completo do evento. Assinatura do corpo, replay, schema completo e minimização/redação de logs não foram demonstrados.
- A policy IAM é um exemplo estático. A policy isolada não prova permissões efetivas; trust policy, permission boundaries, SCPs e políticas de recurso também influenciam a autorização.

## Observer e IAM

A policy ampla de exemplo contém permissões como s3:*, kms:Decrypt, kms:CreateGrant, logs:DeleteLogGroup, iam:PassRole e lambda:UpdateFunctionConfiguration, além de recursos wildcard.

A proposta em infra/observer-role-policy-proposed.json restringe as ações a receber eventos em uma fila dedicada, gravar objetos num prefixo de evidências, assinar com uma chave específica (se necessário) e gravar em um grupo de logs dedicado. Todos os recursos usam placeholders e precisam ser substituídos por ARNs aprovados. DeleteMessage foi omitido: só deve ser adicionado se o desenho de consumo exigir acknowledgement em uma fila dedicada do Observer.

Dois testes pytest verificam a allowlist de ações, a ausência de Resource:* e a exclusão de permissões administrativas/destrutivas. Esses testes validam o JSON proposto, não as permissões efetivas de uma role. Não houve AWS IAM Policy Simulator, IAM Access Analyzer, CloudTrail ou conta cloud de laboratório.

## Resultados de teste

Regressão de referência no laboratório local:

~~~text
25 passed in 0.51s
~~~

Validação independente da cópia pública:

~~~text
27 passed in 0.20s
~~~

CI pública expandida: 27 testes passaram em Python 3.12, 3.13 e 3.14.

## Workflows remotos

Todos os workflows abaixo terminaram com sucesso no commit `d27ee043cba5743a0c3ab829f525e66959eb367e`:

| Controle | Resultado | Execução |
|---|---|---|
| Python CI | Sucesso — matriz 3.12/3.13/3.14 | [50707120082](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120082) |
| Ruff e cobertura | Sucesso — 91% de cobertura de statements em minirex | [50707120087](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120087) |
| Dependency Audit | pip-audit sem vulnerabilidades conhecidas encontradas | [50707120119](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120119) |
| CodeQL | Análise concluída e resultados enviados ao GitHub | [50707120031](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120031) |
| Gitleaks | 13 commits / 93,60 KB / 0 achados | [50707120024](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024) |

O sucesso do CodeQL workflow não significa, isoladamente, ausência de alertas; revisar a aba Security/Code scanning. Gitleaks cobre o histórico/ref alcançável baixado pelo workflow, não todos os caches, forks ou clones antigos.

Detalhes adicionais: [docs/ci-report.md](docs/ci-report.md) e [docs/gitleaks-report.md](docs/gitleaks-report.md).

## Critério de conclusão

Manter a cadeia código → hipótese → reprodução RED → correção → teste GREEN → risco residual. Não declarar segurança de produção com base em testes locais. Antes de encerrar o desafio, concluir H-008, validar OBS-001, finalizar os tópicos avançados e apresentação técnica.
