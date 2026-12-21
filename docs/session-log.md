# Registro de sessões

## 20/12/2026 — consolidação local

- Ambiente: Kali Linux via WSL2, Python 3.14.10 e pytest 9.1.1.
- Regressão registrada: 25 testes aprovados em 0,51 s.
- H-007: teste de duas threads reproduziu a corrida; Lock no PEP limitou a uma execução quando as threads compartilham a mesma instância.
- H-009: teste simulou o ledger registrando o efeito e depois lançando timeout; o recibo consumido impediu uma segunda execução na mesma instância.
- H-008 e validação efetiva de OBS-001 permaneceram pendentes.

## 21/12/2026 — publicação do snapshot público

- Publicado um snapshot sanitizado do código e da documentação, com histórico Git independente.
- A cópia pública adicionou dois testes estáticos para a proposta de policy IAM do Observer.
- A suíte pública anterior passou com 27 testes em Python 3.13.5 / pytest 9.0.2.
- Cinco workflows do GitHub Actions concluíram com sucesso no commit `d27ee043cba5743a0c3ab829f525e66959eb367e`: CI, Code Quality, Dependency Audit, CodeQL e Gitleaks.
- A evidência desses workflows é específica daquele commit; não se estende a alterações posteriores.
- Nenhum teste em AWS, sistema financeiro ou infraestrutura real foi executado.

## 21/12/2026 — revisão de parsing e documentação

- Criada a branch `review/portfolio-authenticity` para isolar as mudanças da revisão.
- O parser do Proposer foi alterado para aceitar somente um objeto JSON completo, sem texto adicional.
- Adicionado `tests/test_proposer.py` para cobrir objeto válido, texto adicional, objetos concatenados, conteúdo sem JSON e raiz que não seja objeto.
- Ajustada a documentação para distinguir os testes do commit anterior dos testes ainda pendentes nesta branch.
- A execução da suíte e os workflows desta branch ainda precisam ser confirmados.
