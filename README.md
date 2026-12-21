# Execution Authority Security Lab

Projeto de estudo em Python sobre autorização e execução segura de ações propostas por um componente de IA.

A ideia central é simples: o componente que sugere uma ação não pode decidir sozinho se ela será executada. Neste laboratório, a proposta passa por uma política determinística (PDP), recebe um recibo assinado e só então chega ao ponto de enforcement (PEP). O ledger é local e simulado; nenhuma transação real é feita.

## O que está implementado

| Componente | Função |
|---|---|
| Proposer | Lê uma saída JSON e a transforma em proposta. Não autoriza a operação. |
| PDP | Aplica os limites e beneficiários definidos em `policy.json`; retorna ALLOW, DENY ou ESCALATE. |
| Receipt | Emite um recibo assinado e vincula os campos relevantes da ação por hash. |
| PEP | Verifica assinatura, decisão, validade, integridade da ação e reutilização do recibo. |
| Ledger | Simula o efeito para que os testes possam observar se houve execução. |
| Webhook | Recebe um evento sintético e atualiza a inbox de conciliação. |
| Observer | A policy em `infra/` é um exemplo para exercício de menor privilégio, não uma role implantada. |

## Estado atual

O escopo avançado não está concluído. Os principais resultados e limitações estão registrados em [RELATORIO.md](RELATORIO.md) e [docs/findings.md](docs/findings.md).

- A verificação do recibo usa uma chave pública confiável mantida pelo emissor local, em vez de confiar numa chave fornecida pelo próprio recibo.
- O hash da ação inclui beneficiário, chave de destino, valor e moeda.
- A conversão monetária usa `Decimal` e rejeita entradas inválidas cobertas pelos testes.
- O loader e o PDP rejeitam configurações inválidas nos cenários testados.
- O webhook exige um token configurado; assinatura do corpo e proteção contra replay ainda não foram demonstradas.
- O PEP usa `threading.Lock` para serializar o consumo e o efeito entre threads que compartilham a mesma instância.
- O consumo é mantido em memória. Replay entre instâncias/processos e recuperação após reinício continuam pendentes.
- A proteção após timeout evita nova tentativa na mesma instância, mas pode consumir o recibo mesmo quando o efeito não ocorreu. Não é exactly-once.
- A policy do Observer foi analisada estaticamente; não houve implantação nem teste em AWS.
- Nesta revisão, o Proposer passou a exigir um único objeto JSON completo. Os novos testes estão em `tests/test_proposer.py`; a execução completa após essa mudança ainda precisa ser feita.

## Executar localmente

Requisitos: Python 3.12 ou superior.

Linux / Kali / WSL:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
```

## Estrutura

- `minirex/`: implementação do laboratório.
- `tests/`: testes de fluxo, cenários adversariais e validação estática da policy do Observer.
- `infra/`: policy ampla de exemplo e proposta com recursos placeholder.
- `docs/`: arquitetura, modelo de ameaças, achados, decisões, estado e evidências de CI.
- `DESAFIO.md`: resumo público sanitizado dos requisitos.
- `RELATORIO.md`: relatório técnico dos testes, correções e riscos restantes.

## Integração contínua

Os workflows publicados no commit anterior executaram a suíte de 27 testes na matriz Python 3.12, 3.13 e 3.14. Ruff, cobertura, pip-audit, CodeQL e Gitleaks também concluíram naquela revisão. Esses resultados são históricos: a alteração desta branch ainda precisa passar novamente pela CI.

- [Python CI](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120082)
- [Code Quality](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120087)
- [Dependency Audit](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120119)
- [CodeQL](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120031)
- [Gitleaks](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024)

Consulte [docs/ci-report.md](docs/ci-report.md) para as limitações de cada verificação.

## Escopo e segurança

Este é um exercício educacional local. Use somente dados sintéticos. Não conecte o código a serviços financeiros, contas cloud ou sistemas de terceiros. Os testes demonstram os cenários implementados, não uma garantia de segurança de produção.

O código inicial do desafio e os materiais de terceiros continuam sujeitos aos direitos e termos de seus autores. Consulte [LICENSE](LICENSE), [NOTICE.md](NOTICE.md) e [docs/sanitization.md](docs/sanitization.md).

**Maintainer:** Thiago
