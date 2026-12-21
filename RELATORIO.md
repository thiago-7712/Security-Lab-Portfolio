# Relatório técnico — Execution Authority Security Lab

**Atualizado:** 21/12/2026  
**Ambiente:** execução local em Python / pytest; os resultados citados abaixo são identificados por snapshot.  
**Escopo:** código e dados sintéticos. O ledger não movimenta dinheiro.

## Objetivo

Avaliar a separação entre uma proposta gerada a partir de entrada não confiável, uma decisão determinística, um recibo autenticado e um ponto de execução. O componente de IA pode propor dados; a decisão de autorização é do PDP, e o PEP deve aplicar essa decisão antes de chamar o ledger.

## Componentes

- **Proposer:** transforma a saída JSON em uma proposta. Nesta revisão, passou a rejeitar texto adicional, múltiplos objetos e raízes JSON que não sejam objetos.
- **PDP:** verifica a proposta contra a policy local e retorna ALLOW, DENY ou ESCALATE.
- **Receipt:** assina a decisão e um hash dos campos usados na ação.
- **PEP:** verifica o recibo e controla o consumo local do identificador antes do efeito.
- **Ledger:** registra efeitos simulados.
- **Webhook:** recebe eventos sintéticos para conciliação.
- **Observer:** tema de análise estática de IAM; nenhuma role real foi criada ou validada.

## Evidências de teste

Antes desta revisão, o snapshot público continha 27 testes e havia passado localmente e na CI descrita em [docs/ci-report.md](docs/ci-report.md). Esses resultados pertencem ao commit anterior, não à branch de revisão.

Nesta branch foram adicionados cinco casos para o Proposer:
- aceita um objeto JSON isolado;
- rejeita texto antes/depois do objeto;
- rejeita dois objetos concatenados;
- rejeita conteúdo sem JSON;
- rejeita uma raiz JSON que seja lista.

A suíte completa e os novos testes ainda precisam ser executados após estas mudanças. Não trate o estado anterior como validação da branch atual.

## Achados

| ID | Tema | Situação |
|---|---|---|
| SEC-001 | Chave pública do recibo fornecida pelo próprio recibo | Corrigido e testado anteriormente. A chave do verificador é derivada da chave local confiável. |
| SEC-002 | Chave Pix não incluída no hash | Corrigido e testado anteriormente. |
| H-003/H-004 | Validação monetária | Corrigido e testado para os casos escritos, com Decimal. |
| H-005 | Policy ausente/inválida/incompleta | Corrigido e testado nos cenários documentados. |
| H-006 | Token de webhook | Token obrigatório e comparação segura; assinatura do corpo, replay e schema completo ainda não cobertos. |
| H-007 | Concorrência na mesma instância | Mitigação testada entre threads que compartilham um PEP. |
| H-008 | Replay entre instâncias/processos | Pendente; estado é mantido em memória. |
| H-009 | Timeout após o efeito | Mitigação em memória; não oferece exactly-once e pode bloquear retry quando o efeito não ocorreu. |
| H-010 | Moeda diferente da policy | Corrigido e testado nos casos escritos. |
| OBS-001 | Permissões do Observer | Análise estática e testes da policy proposta; validação efetiva em AWS pendente. |
| H-011 | Parsing permissivo do Proposer | Correção implementada nesta branch; execução dos testes novos pendente. |

## Riscos residuais

1. A chave Ed25519 é criada em memória e não há persistência, rotação ou gestão de chaves.
2. O conjunto de recibos consumidos é local à instância e desaparece no reinício. Não protege múltiplos processos.
3. Consumir o recibo antes do efeito evita repetição após timeout pós-efeito, mas também pode deixar a operação sem possibilidade de retry automático quando o provedor falha antes de aplicar o efeito. Uma solução robusta exige idempotência durável e reconciliação.
4. O webhook usa token simples em cabeçalho. Assinatura do corpo, prevenção de replay e validação completa do evento não foram demonstradas. O código registra o evento recebido no log.
5. A proposta IAM usa placeholders e não foi aplicada. Testes estáticos da policy não determinam permissões efetivas.
6. A correção do Proposer restringe o formato de entrada, mas não verifica a veracidade dos campos nem constitui defesa completa contra prompt injection.

## Observer / IAM

A policy ampla em `infra/observer-role-policy.json` é material de análise e não deve ser implantada. A proposta em `infra/observer-role-policy-proposed.json` limita as ações declaradas e os recursos a placeholders específicos. Os testes estáticos verificam a allowlist e ausência de `Resource: "*"`.

Não foram executados IAM Policy Simulator, IAM Access Analyzer, CloudTrail ou testes em conta AWS. A validação efetiva permanece em aberto.

## Próximos passos

1. Executar todos os testes e a CI nesta branch.
2. Implementar consumo de recibos durável e compartilhado para tratar H-008.
3. Definir assinatura, schema e deduplicação dos webhooks.
4. Definir estados de operação e reconciliação após timeout.
5. Validar as permissões efetivas do Observer em ambiente AWS isolado, caso haja autorização e conta de laboratório.
