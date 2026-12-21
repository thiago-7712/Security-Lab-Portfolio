# Sanitização e privacidade da versão pública

## Objetivo

Manter o projeto útil como demonstração técnica sem expor nomes, identificadores, dados ou arquitetura de qualquer ambiente não público.

## Tratamento aplicado

- O resumo público do desafio foi reescrito para generalizar identificadores organizacionais, nomes de avaliadores, contas e recursos.
- Beneficiários, chaves, IDs e payloads usados nos testes são sintéticos.
- A policy IAM foi substituída por valores fictícios e placeholders de recursos.
- Nenhum endpoint, domínio, token funcional, chave privada, log real ou dado de cliente deve ser adicionado.
- O arquivo LICENSE delimita que o MIT cobre apenas contribuições originais do mantenedor; o starter code e o brief continuam sujeitos aos direitos/termos de seus autores.

## Histórico desta publicação

Este repositório foi criado como repositório independente e recebeu um snapshot de arquivos sanitizados. Seu histórico Git não deriva dos repositórios privados usados durante o desenvolvimento. Isso não altera os históricos privados nem os torna públicos.

## Limites da sanitização

A sanitização manual reduz a exposição, mas não garante anonimato, remoção de objetos retidos em outros repositórios, autorização de terceiros ou ausência de toda informação contextual. A revisão de nomes e identificadores é complementar a um scanner de segredos.

Gitleaks detecta padrões de segredos no histórico que o workflow consegue baixar. Não é detector geral de dados pessoais, nomes internos, arquitetura confidencial ou autorização de publicação. O resultado do workflow deste repositório ainda deve ser conferido após a publicação.

A revisão manual não substitui a confirmação de que a licença/termos do starter code e do brief permitem a publicação nesta forma sanitizada.
