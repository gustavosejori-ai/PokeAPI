# Pokémon API

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.167.0-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-4169E1?logo=postgresql)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.1-D71F00)
![Docker](https://img.shields.io/badge/Docker-Compatible-2496ED?logo=docker)
![Tests](https://img.shields.io/badge/Tests-Pytest-orange?logo=pytest)

[![Testes Python](https://github.com/gustavosejori-ai/PokeAPI/actions/workflows/python-app.yml/badge.svg?branch=main)](https://github.com/gustavosejori-ai/PokeAPI/actions/workflows/python-app.yml)

API REST desenvolvida em Python utilizando FastAPI, PostgreSQL e SQLAlchemy, com integração à [PokéAPI oficial](https://pokeapi.co/).

O projeto permite consultar, cadastrar, atualizar e remover Pokémon, além de importar dados da primeira geração para um banco de dados próprio.

---

## 1. Sobre o projeto

Este projeto foi desenvolvido como parte do projeto final do curso Full Stack Python da EBAC.

A proposta é construir uma API REST capaz de consumir informações da PokéAPI oficial, selecionar os dados necessários, armazená-los em um banco de dados relacional e disponibilizá-los por meio de endpoints próprios.

A aplicação utiliza PostgreSQL para persistência dos dados e SQLAlchemy como ORM para interação com o banco.

Além disso, o projeto possui testes automatizados com Pytest, containerização com Docker e integração contínua utilizando GitHub Actions.

### Objetivos principais

- Consumir dados da PokéAPI oficial.
- Selecionar e organizar as informações dos Pokémon.
- Armazenar os dados no PostgreSQL.
- Disponibilizar endpoints REST para consulta e gerenciamento.
- Implementar paginação na listagem.
- Tratar erros e respostas HTTP.
- Automatizar testes.
- Executar a aplicação utilizando containers.

## API publicada

A aplicação está hospedada na plataforma Render e utiliza PostgreSQL para armazenamento dos dados.

- **API online:** https://pokeapi-98q6.onrender.com
- **Documentação Swagger:** https://pokeapi-98q6.onrender.com/docs

A API possui os dados dos 151 Pokémon da primeira geração previamente importados para o banco de dados.
---

## 2. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python 3.14 | Linguagem principal |
| FastAPI | Desenvolvimento da API REST |
| PostgreSQL 17 | Banco de dados relacional |
| SQLAlchemy | ORM e comunicação com o banco |
| Pydantic | Validação dos dados recebidos |
| HTTPX | Requisições à PokéAPI oficial |
| Poetry | Gerenciamento de dependências |
| Pytest | Testes automatizados |
| Docker / Podman | Containerização |
| Docker Compose | Orquestração dos serviços |
| Git e GitHub | Controle de versão |
| GitHub Actions | Integração contínua (CI) |

---

## 3. Arquitetura do projeto

O funcionamento da aplicação pode ser representado pelo seguinte fluxo:

```text
              POKEAPI OFICIAL
                     |
                     v
             Busca dos Pokémon
                     |
                     v
             Filtro dos dados
                     |
                     v
                PostgreSQL
                     |
                     v
                SQLAlchemy
                     |
                     v
                  FastAPI
                     |
                     v
                Endpoints REST
                     |
                     v
             Cliente / Swagger
```

A aplicação utiliza a PokéAPI oficial como fonte de dados.

Os dados são filtrados para manter apenas as informações necessárias e, posteriormente, armazenados no PostgreSQL.

Depois da importação, as consultas realizadas pelos endpoints são feitas no banco de dados próprio da aplicação.

Isso evita a necessidade de consultar a API externa a cada requisição do usuário.

---

## 4. Estrutura de pastas

```text
PokeAPI/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   │
│   └── services/
│       ├── __init__.py
│       ├── pokeapi.py
│       └── pokemon_service.py
│
├── tests/
│   └── test_pokemon.py
│
├── .github/
│   └── workflows/
│       └── python-app.yml
│
├── .dockerignore
├── .env
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── poetry.lock
├── poetry.toml
├── pyproject.toml
├── teste_importacao.py
├── teste_pokemonapi.py
└── README.md
```

### Principais arquivos

**app/main.py**

Contém a configuração do FastAPI e os endpoints responsáveis pelas operações da API.

**app/database.py**

Responsável pela conexão com o PostgreSQL, criação do engine, configuração das sessões e disponibilização da dependência `get_db()`.

**app/models.py**

Define os modelos utilizados na aplicação:

- `Pokemon`: modelo SQLAlchemy responsável pela estrutura da tabela no PostgreSQL.
- `PokemonCreate`: modelo Pydantic responsável pela validação dos dados recebidos pela API.
- `PokemonResponse`: define a estrutura dos dados retornados nas respostas da API.
- `PokemonDeleteResponse`: define a estrutura da resposta de exclusão de um Pokémon.
**app/services/pokeapi.py**

Contém as funções responsáveis por consultar a PokéAPI oficial e extrair os dados necessários.

**app/services/pokemon_service.py**

Contém as operações de serviço relacionadas ao armazenamento e à importação dos Pokémon.

**tests/test_pokemon.py**

Contém os testes automatizados dos endpoints.

**teste_importacao.py**

Script utilizado para executar a importação da primeira geração.

**teste_pokemonapi.py**

Script auxiliar utilizado para testar a consulta à PokéAPI e o armazenamento de um Pokémon.

---

## 5. Modelo de dados

A aplicação utiliza uma tabela chamada `pokemons` no PostgreSQL.

A estrutura contém os seguintes campos:

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer | Identificador do Pokémon |
| name | String | Nome do Pokémon |
| height | Integer | Altura retornada pela PokéAPI |
| weight | Integer | Peso retornado pela PokéAPI |
| types | JSON | Tipos do Pokémon |
| sprites | JSON | URLs das imagens do Pokémon |

A PokéAPI fornece altura em decímetros e peso em hectogramas. Os valores são armazenados conforme retornados pela fonte oficial.

### Exemplo de registro

```json
{
  "id": 25,
  "name": "pikachu",
  "height": 4,
  "weight": 60,
  "types": [
    "electric"
  ],
  "sprites": {
    "front_default": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png",
    "back_default": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/back/25.png"
  }
}
```

---

## 6. Configuração do ambiente

### Pré-requisitos

Para executar o projeto localmente, são necessárias as seguintes ferramentas:

- Python 3.14.
- Poetry.
- Git.
- PostgreSQL 17 ou Podman/Docker com suporte ao Compose.

### 6.1. Clonar o repositório

```bash
git clone https://github.com/gustavosejori-ai/PokeAPI.git
```

Entrar na pasta:

```bash
cd PokeAPI
```

### 6.2. Instalar as dependências

```bash
poetry install
```

O Poetry utiliza os arquivos `pyproject.toml` e `poetry.lock` para instalar as dependências do projeto.

### 6.3. Configurar as variáveis de ambiente

Crie seu arquivo `.env` utilizando o `.env.example` como referência.

No PowerShell:

```powershell
Copy-Item .env.example .env
```

Configure as variáveis:

```dotenv
DB_USER=pokeapi
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
DB_NAME=pokeapi
```

As variáveis são utilizadas para configurar a conexão com o PostgreSQL.

**Importante:** o arquivo `.env` contém informações de configuração e credenciais. Ele não deve ser enviado ao GitHub.

---

## 7. Executando com Docker Compose

O projeto possui um arquivo `docker-compose.yml` responsável por executar os serviços da aplicação e do PostgreSQL.

O Compose configura a comunicação entre os containers e utiliza um volume para persistir os dados do banco.

### 7.1. Construir e iniciar os serviços

Utilizando Podman:

```powershell
podman compose up --build
```

Ou, utilizando Docker:

```bash
docker compose up --build
```

Esse comando:

1. Constrói a imagem da API.
2. Inicia o container do PostgreSQL.
3. Aguarda o banco ficar saudável.
4. Inicia o container da API.

### 7.2. Executar em segundo plano

```powershell
podman compose up --build -d
```

### 7.3. Verificar os containers

```powershell
podman compose ps
```

### 7.4. Consultar os logs

```powershell
podman compose logs -f
```

Para consultar somente os logs da API:

```powershell
podman compose logs -f api
```

### 7.5. Parar os serviços

```powershell
podman compose down
```

Esse comando interrompe e remove os containers, mas preserva o volume do PostgreSQL.

**Atenção:** não utilize `podman compose down -v` se quiser preservar os dados armazenados no banco.

---

## 8. Importação dos Pokémon

O projeto possui uma funcionalidade de importação dos Pokémon da primeira geração a partir da PokéAPI oficial.

A importação percorre os identificadores de 1 a 151, consulta os dados de cada Pokémon, filtra as informações necessárias e salva os registros no PostgreSQL.

A aplicação também verifica registros existentes para evitar duplicações.

### Executar a importação localmente

Com o PostgreSQL em execução e o ambiente configurado:

```powershell
poetry run python teste_importacao.py
```

### Executar a importação pelo container

Com os serviços do Compose em execução:

```powershell
podman compose exec api python teste_importacao.py
```

O script utiliza a função `importar_primeira_geracao()` do serviço de Pokémon.

A importação pode ser executada novamente sem cadastrar duplicatas.

### Verificar os registros no PostgreSQL

```powershell
podman exec -it pokeapi-db psql -U pokeapi -d pokeapi
```

Dentro do terminal do PostgreSQL:

```sql
SELECT id, name, height, weight
FROM pokemons
ORDER BY id;
```

Para contar os registros:

```sql
SELECT COUNT(*) FROM pokemons;
```

Para sair:

```sql
\q
```

---

## 9. Executando a aplicação localmente

Caso queira executar a aplicação diretamente pelo Python, sem iniciar a API pelo container:

```powershell
poetry run uvicorn app.main:app --reload
```

A opção `--reload` reinicia o servidor automaticamente quando alterações são realizadas no código durante o desenvolvimento.

A aplicação ficará disponível em:

```text
http://127.0.0.1:8000
```

---

## 10. Documentação da API

O projeto utiliza a documentação automática disponibilizada pelo FastAPI.

Após iniciar a aplicação, acesse:

**Swagger UI:**

http://localhost:8000/docs

**ReDoc:**

http://localhost:8000/redoc

A interface permite visualizar os endpoints, consultar os parâmetros, enviar requisições e verificar as respostas.

---

## 11. Endpoints disponíveis

A API disponibiliza cinco endpoints principais para gerenciamento dos Pokémon.

### 11.1. Listar Pokémon

```http
GET /pokemon
```

Retorna uma lista paginada de Pokémon cadastrados no banco de dados.

**Parâmetros:**

| Parâmetro | Tipo | Padrão | Descrição |
|---|---|---|---|
| page | Integer | 1 | Página desejada |
| size | Integer | 10 | Quantidade de registros por página |

**Exemplo:**

```http
GET /pokemon?page=1&size=10
```

Para solicitar os 151 registros em uma única página:

```http
GET /pokemon?page=1&size=151
```

**Resposta esperada:**

```json
[
  {
    "id": 1,
    "name": "bulbasaur",
    "height": 7,
    "weight": 69,
    "types": [
      "grass",
      "poison"
    ],
    "sprites": {
      "front_default": "URL_DA_IMAGEM",
      "back_default": "URL_DA_IMAGEM"
    }
  }
]
```

Se os parâmetros `page` ou `size` forem menores que 1, a API retorna HTTP 400.

### 11.2. Buscar Pokémon por ID

```http
GET /pokemon/{pokemon_id}
```

Busca um Pokémon específico utilizando seu identificador.

**Exemplo:**

```http
GET /pokemon/25
```

**Resposta esperada:**

```json
{
  "id": 25,
  "name": "pikachu",
  "height": 4,
  "weight": 60,
  "types": [
    "electric"
  ],
  "sprites": {
    "front_default": "URL_DA_IMAGEM",
    "back_default": "URL_DA_IMAGEM"
  }
}
```

Caso o Pokémon não exista, a API retorna HTTP 404.

### 11.3. Adicionar Pokémon

```http
POST /pokemon/adicionar
```

Permite cadastrar um novo Pokémon no banco de dados.

**Exemplo de corpo da requisição:**

```json
{
  "id": 150,
  "name": "mewtwo",
  "height": 20,
  "weight": 1220,
  "types": [
    "psychic"
  ],
  "sprites": {
    "front_default": "URL_DA_IMAGEM",
    "back_default": "URL_DA_IMAGEM"
  }
}
```

**Respostas possíveis:**

- HTTP 200: Pokémon cadastrado com sucesso.
- HTTP 409: Pokémon já cadastrado.

### 11.4. Atualizar Pokémon

```http
PUT /pokemon/atualiza/{pokemon_id}
```

Permite atualizar os dados de um Pokémon já cadastrado.

**Exemplo:**

```http
PUT /pokemon/atualiza/25
```

**Corpo da requisição:**

```json
{
  "id": 25,
  "name": "pikachu",
  "height": 4,
  "weight": 65,
  "types": [
    "electric"
  ],
  "sprites": {
    "front_default": "URL_DA_IMAGEM",
    "back_default": "URL_DA_IMAGEM"
  }
}
```

O identificador utilizado na URL determina qual registro será atualizado. O campo `id` enviado no corpo não altera o identificador do registro.

**Respostas possíveis:**

- HTTP 200: atualização realizada.
- HTTP 404: Pokémon não encontrado.

### 11.5. Deletar Pokémon

```http
DELETE /pokemon/deleta/{pokemon_id}
```

Remove um Pokémon do banco de dados.

**Exemplo:**

```http
DELETE /pokemon/deleta/25
```

**Resposta esperada:**

```json
{
  "message": "Pokemon deletado com sucesso."
}
```

**Respostas possíveis:**

- HTTP 200: exclusão realizada.
- HTTP 404: Pokémon não encontrado.

---

## 12. Testes automatizados

O projeto utiliza Pytest para verificar o funcionamento dos endpoints e o tratamento de erros.

Os testes utilizam um banco SQLite em memória, separado do PostgreSQL utilizado pela aplicação.

Isso permite executar os testes sem modificar os registros reais do banco de desenvolvimento.

### Executar os testes

```powershell
poetry run python -m pytest -v
```

### Executar os testes com cobertura

```powershell
poetry run python -m pytest --cov=app --cov-report=term-missing
```

### Cenários testados

### Cenários testados

O projeto possui 19 testes automatizados:

| Nº | Cenário |
|---|---|
| 1 | Listagem sem registros |
| 2 | Listagem com Pokémon cadastrados |
| 3 | Paginação de Pokémon |
| 4 | Busca de Pokémon por ID |
| 5 | Busca de Pokémon inexistente |
| 6 | Paginação com valor inválido |
| 7 | Paginação com tamanho inválido |
| 8 | Cadastro de Pokémon |
| 9 | Tentativa de cadastro com ID duplicado |
| 10 | Atualização de Pokémon |
| 11 | Atualização de Pokémon inexistente |
| 12 | Exclusão de Pokémon |
| 13 | Exclusão de Pokémon inexistente |
| 14 | Cadastro com nome vazio ou contendo apenas espaços |
| 15 | Cadastro com altura inválida |
| 16 | Cadastro com peso inválido |
| 17 | Atualização com nome vazio ou contendo apenas espaços |
| 18 | Atualização com altura inválida |
| 19 | Atualização com peso inválido |

Resultado da última execução: **19 testes aprovados**.
---

## 13. Integração contínua — GitHub Actions

O projeto utiliza GitHub Actions para automatizar a execução dos testes.

O workflow está localizado em:

```text
.github/workflows/python-app.yml
```

A execução é acionada automaticamente quando ocorre:

- Push na branch `main`.
- Pull Request direcionado à branch `main`.

### Etapas do workflow

1. Baixar o código do repositório.
2. Configurar o Python 3.14.
3. Instalar o Poetry.
4. Instalar as dependências do projeto.
5. Executar os testes automatizados com Pytest.

### Verificar as execuções

As execuções podem ser acompanhadas pela aba Actions do GitHub:

https://github.com/gustavosejori-ai/PokeAPI/actions

O objetivo é garantir que as alterações enviadas ao repositório não comprometam o funcionamento dos testes.

---

## 14. Controle de versão

O projeto utiliza Git para controle de versão e GitHub para armazenamento remoto do código.

### Verificar alterações

```powershell
git status
```

### Adicionar alterações

```powershell
git add .
```

### Criar um commit

```powershell
git commit -m "Descrição da alteração"
```

### Enviar alterações ao GitHub

```powershell
git push
```

Após o envio, o GitHub Actions executa automaticamente o workflow configurado.

---

## 15. Segurança e configuração

O projeto utiliza arquivos de ambiente para separar as configurações da aplicação.

O arquivo `.env` contém as variáveis utilizadas durante a execução local e não deve ser versionado.

O arquivo `.env.example` apresenta um modelo das variáveis necessárias para configurar o ambiente.

O `.gitignore` impede que arquivos como ambientes virtuais, caches, arquivos locais do banco e credenciais sejam adicionados ao repositório.

O `.dockerignore` impede que arquivos desnecessários sejam enviados ao contexto de construção da imagem.

---

## 16. Fonte dos dados

Os dados utilizados pelo projeto são obtidos por meio da PokéAPI oficial:

https://pokeapi.co/

A PokéAPI fornece informações sobre Pokémon, tipos, habilidades, sprites e outros elementos relacionados ao universo Pokémon.

Neste projeto, são utilizados os dados básicos necessários para a construção da API.

---

## 17. Autor

**Gustavo Sejori**

Projeto desenvolvido como parte do projeto final do curso Full Stack Python da EBAC.

**Repositório:**  
https://github.com/gustavosejori-ai/PokeAPI

---

## 18. Considerações finais

O desenvolvimento deste projeto permitiu aplicar conceitos importantes de desenvolvimento backend, incluindo:

- Criação de APIs REST.
- Integração com serviços externos.
- Modelagem e persistência de dados.
- Utilização de ORM.
- Validação de dados.
- Tratamento de erros HTTP.
- Paginação.
- Testes automatizados.
- Containerização.
- Integração contínua.

O projeto reúne diferentes tecnologias e práticas utilizadas no desenvolvimento de aplicações backend com Python.