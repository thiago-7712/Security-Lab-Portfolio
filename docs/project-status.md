# Estado do projeto

**Atualizado:** 21/12/2026  
**Branch desta revisão:** `review/portfolio-authenticity`

## Estado por etapa

| Etapa | Situação |
|---|---|
| Reconhecimento e threat model | Documentado no escopo local e sintético. |
| Correções SEC-001 / SEC-002 | Implementadas e testadas antes desta revisão. |
| Validação monetária, policy, webhook e moeda | Testada para os casos escritos; limites descritos em `docs/findings.md`. |
| Concorrência H-007 | Mitigação testada entre threads na mesma instância de PEP. |
| Timeout H-009 | Mitigação local em memória; não é exactly-once. |
| Observer / IAM | Análise estática e testes do documento JSON proposto; sem validação efetiva AWS. |
| H-008 | Pendente: replay entre instâncias/processos. |
| H-011 | Parser do Proposer endurecido; testes adicionados nesta branch, execução pendente. |

## Evidências anteriores à revisão

O commit anterior continha 27 testes aprovados em execução local e CI nas versões Python 3.12, 3.13 e 3.14. Os workflows de Ruff/cobertura, pip-audit, CodeQL e Gitleaks também concluíram naquela revisão. Esses resultados não validam automaticamente os novos commits desta branch.

Consulte `docs/ci-report.md` para os links e limitações.

## Ambiente de desenvolvimento registrado

- Kali Linux via WSL2.
- Python 3.14.10 e pytest 9.1.1.
- A suíte local de 25 testes foi registrada antes da publicação do snapshot público.
- A cópia pública anterior recebeu dois testes estáticos da policy IAM, chegando a 27 testes.

## Próximos passos

1. Executar a suíte completa e Ruff nesta branch.
2. Atualizar o relatório com o resultado real.
3. Tratar H-008 com estado durável e compartilhado.
4. Completar a validação do webhook e os estados de conciliação.
5. Validar a policy do Observer apenas em ambiente autorizado e isolado.
6. Preparar uma apresentação técnica alinhada às evidências e limitações do repositório.


## Nota sobre a revisão de 21/12/2026

A branch `review/portfolio-authenticity` adiciona o finding H-011 sobre parsing permissivo do Proposer e testes específicos em `tests/test_proposer.py`. A execução desses testes e a CI da branch ainda não foram confirmadas. O relatório desta branch separa essas mudanças das evidências do commit anterior.
