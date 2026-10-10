# Arquitetura do Mini Laboratório

Este projeto é uma aplicação simples com 4 partes principais:

- Frontend: é a interface que o usuário vê no navegador. Fica em `frontend/` e mostra os dados na tela.
- Backend: é a lógica da aplicação. Fica em `backend/app/` e recebe pedidos do frontend.
- API: é o ponto de comunicação entre o frontend e o backend. No projeto, ela é criada com FastAPI e expõe endpoints como `/projects`.
- Banco de dados: guarda os dados persistentes. Neste projeto, o banco é SQLite e armazena os projetos.

## Como os dados fluem

1. O usuário abre o frontend em `http://localhost:8080`.
2. O frontend chama a API em `http://localhost:8000/projects`.
3. O backend recebe a requisição.
4. O backend consulta o banco de dados.
5. O banco retorna as informações dos projetos.
6. A API envia os dados em formato JSON.
7. O frontend recebe esses dados e os mostra na tela.

## Docker Compose

O arquivo `docker-compose.yml` organiza e inicia todos os serviços do projeto:

- backend: executa a API
- frontend: serve a interface HTML/JavaScript
- volume `lab_data`: mantém o banco salvo entre reinicializações

## Objetivo didático

A ideia é mostrar, de forma simples, como uma aplicação web real é organizada: interface, lógica, API, banco e infraestrutura de execução.
