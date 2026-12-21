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

## 20/12/2026 — publicação do snapshot sanitizado

- Criado repositório público independente para o portfólio.
- Código e testes publicados a partir do snapshot local de referência, sem importar histórico Git dos repositórios privados.
- Identificadores de recursos AWS foram substituídos por placeholders sintéticos.
- A suíte da cópia independente passou em Python 3.13.5 / pytest 9.0.2.
- CI remota configurada para executar a suíte completa em Python 3.12, 3.13 e 3.14; resultado depende da execução do GitHub Actions.
- Nenhum teste contra AWS, sistemas financeiros ou infraestrutura real foi executado.
