# Trabalho_BD
Repositório contendo trabalho de Banco de Dados BSI 2026/1

## Estrutura e Funcionamento

A aplicação utiliza o módulo nativo os para manipulação de variáveis de ambiente e a biblioteca psycopg2-binary, incluindo o submódulo OperationalError, para gerenciar a comunicação e o tratamento de falhas críticas de conexão com o banco de dados. O pacote python-dotenv é utilizado para realizar a leitura das credenciais de acesso. 

## Configuração do Ambiente

O programa depende de um arquivo `.env` contendo as variáveis `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` e `DB_PASSWORD`. 

Para referência de estrutura, o repositório disponibiliza o arquivo `.env.example`, que serve de modelo para o preenchimento das credenciais do banco de dados local.

## Execução

O funcionamento do sistema exige a instalação prévia das dependências contidas no ecossistema Python (python-dotenv e psycopg2-binary) e um servidor PostgreSQL ativo com a base de dados devidamente restaurada. A inicialização da aplicação ocorre através do interpretador Python executando o arquivo principal `trabalho_db.py`.
