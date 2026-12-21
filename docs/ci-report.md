# Relatório de CI e verificações automatizadas

**Commit analisado:** `d27ee043cba5743a0c3ab829f525e66959eb367e`  
**Data da execução:** 21/12/2026  
**Repositório:** https://github.com/thiago-7712/Security-Lab-Portfolio

Todos os cinco workflows abaixo terminaram com conclusão `success` para o mesmo commit.

| Controle | Resultado | Evidência |
|---|---|---|
| Python CI | Sucesso em Python 3.12, 3.13 e 3.14; suíte completa | [Execução #1](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120082) |
| Code Quality | Ruff aprovado; cobertura de statements de `minirex` em 91% | [Execução #1](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120087) |
| Dependency Audit | `pip-audit`: nenhum advisory conhecido encontrado nas dependências declaradas na execução | [Execução #1](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120119) |
| CodeQL | Análise concluída e SARIF enviado ao GitHub; 12/12 arquivos Python e 5/5 workflows examinados | [Execução #1](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120031) |
| Gitleaks History Audit | 13 commits, aproximadamente 93,60 KB, zero achados | [Execução #1](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024) |

## Testes pytest

A execução da suíte completa na matriz Python 3.12, 3.13 e 3.14 concluiu com sucesso. A suíte pública contém 27 testes:

- 18 testes adversariais em `tests/test_ataques.py`;
- 7 testes originais de fluxo feliz em `tests/test_fluxo_feliz.py`;
- 2 testes estáticos da proposta de policy IAM em `tests/test_observer_policy.py`.

A validação independente local da mesma cópia pública também retornou `27 passed` em Python 3.13.5 / pytest 9.0.2.

## Interpretação e limites

- CI verde confirma que os comandos configurados terminaram sem falha nos ambientes daquela execução; não é certificação de segurança.
- Cobertura de 91% é cobertura de statements para o pacote `minirex`, não percentual de segurança nem cobertura de todos os comportamentos possíveis.
- `pip-audit` não encontrou vulnerabilidades conhecidas nas dependências resolvidas naquela execução; isso não garante ausência futura de vulnerabilidades.
- CodeQL concluiu e publicou resultados para o GitHub. O estado de alertas deve ser consultado na aba Security/Code scanning; sucesso do workflow, por si só, não significa zero alertas.
- Gitleaks encontrou zero padrões de segredo nos 13 commits que o workflow baixou com histórico completo. Isso não examina cópias privadas, caches, forks ou todo objeto retido pelo provedor.
- Os testes IAM verificam apenas a estrutura da policy proposta. Nenhum IAM Policy Simulator, Access Analyzer, CloudTrail ou conta AWS foi utilizado.
