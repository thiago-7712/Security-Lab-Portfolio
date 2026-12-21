# Sanitização e privacidade da versão pública

## Objetivo

Manter o projeto útil como demonstração técnica sem expor nomes, identificadores, dados ou arquitetura de qualquer ambiente não público.

## Tratamento aplicado

- O resumo público do desafio foi reescrito para generalizar identificadores organizacionais, nomes de avaliadores, contas e recursos.
- Beneficiários, chaves, IDs e payloads usados nos testes são sintéticos.
- A policy IAM ampla usa um ARN SQS fictício (`us-east-1:000000000000:example-events-queue`); a proposta mínima usa placeholders de recursos.
- Nenhum endpoint, domínio, token funcional, chave privada, log real ou dado de cliente deve ser adicionado.
- O arquivo LICENSE delimita que o MIT cobre apenas contribuições originais do mantenedor; o starter code e o brief continuam sujeitos aos direitos/termos de seus autores.

## Histórico desta publicação

Este repositório foi criado como repositório independente e recebeu um snapshot de arquivos sanitizados. Seu histórico Git não deriva dos repositórios privados usados durante o desenvolvimento. Isso não altera os históricos privados nem os torna públicos.

## Verificação de segredos

O [Gitleaks History Audit](https://github.com/thiago-7712/Security-Lab-Portfolio/actions/runs/50707120024) analisou 13 commits (aprox. 93,60 KB) em checkout completo e reportou zero achados. Somente a contagem agregada foi publicada; o relatório detalhado foi apagado no job.

Gitleaks detecta padrões de segredos. Não é detector geral de dados pessoais, nomes internos, arquitetura confidencial ou autorização de publicação. A execução cobre o histórico/ref alcançável baixado pelo workflow, não necessariamente caches, forks, clones locais antigos ou objetos retidos internamente pelo provedor.

## Limites e atribuição

Sanitização manual reduz exposição, mas não garante anonimato, remoção de objetos retidos em outros repositórios, autorização de terceiros ou ausência de toda informação contextual. A revisão de nomes e identificadores é complementar a um scanner de segredos.

Starter source code e materiais de desafio permanecem sujeitos aos direitos e termos de seus autores. A existência deste repositório público não amplia as permissões concedidas para os materiais originais. O mantenedor deve manter a publicação dentro da autorização recebida.
