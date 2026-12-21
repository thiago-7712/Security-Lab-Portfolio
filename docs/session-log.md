# Registro de sessões

## 20/12/2026 — consolidação local em 70%

- Ambiente: Kali Linux via WSL2.
- Python 3.14.10 e pytest 9.1.1.
- Regressão completa: 25 testes aprovados em 0,51 s.
- Total: 18 testes em test_ataques.py e 7 em test_fluxo_feliz.py.
- H-007: concorrência reproduzida com duas threads; Lock aplicado no PEP; um efeito e uma rejeição de replay na mesma instância.
- H-009: timeout após efeito reproduzido; consumo do recibo antes da chamada ao ledger impediu duplicidade no cenário local.
- OBS-001: policy IAM ampla inspecionada; proposta mínima e prova efetiva ainda precisam ser concluídas.
- H-008 e OBS-001 continuam abertos; sem alegação de segurança distribuída ou cloud real.
- Percentual de progresso registrado em 70%, provisório.

## 21/12/2026 — publicação do snapshot sanitizado do desafio

- Publicado o código do pacote minirex e os 25 testes do snapshot local.
- Repositório público criado com histórico Git independente; nenhum histórico dos repositórios privados foi importado.
- Documentação pública inclui enunciado sanitizado, relatório, arquitetura, threat model, findings, ADR provisória, status e notas de sanitização.
- A policy IAM ampla usa um ARN de fila fictício, sem conta/região/recurso identificável.
- Dois testes estáticos adicionais foram criados para validar a allowlist/escopo da proposta IAM.
- A suíte independente da cópia pública passou com 27 testes em 0,20 s (Python 3.13.5 / pytest 9.0.2).
- Cinco workflows remotos passaram no commit `d27ee043cba5743a0c3ab829f525e66959eb367e`: CI (3 runtimes), Code Quality (Ruff e 91% de cobertura statement em minirex), Dependency Audit, CodeQL e Gitleaks.
- Gitleaks analisou 13 commits (aprox. 93,60 KB), sem achados.
- pip-audit não encontrou vulnerabilidades conhecidas nas dependências resolvidas naquela execução.
- CodeQL examinou 12 arquivos Python e 5 workflows; SARIF foi enviado ao GitHub. Alertas devem ser revisados na aba Security.
- Nenhum teste contra AWS, sistemas financeiros ou infraestrutura real foi executado.
