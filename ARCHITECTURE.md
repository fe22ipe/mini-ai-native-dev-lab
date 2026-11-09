# Arquitetura do Painel de Demandas e Ações

Este projeto possui uma arquitetura simples de aplicação web full stack.

## Frontend
O frontend foi construído com HTML, CSS e JavaScript puro.
Ele exibe o formulário de cadastro, a lista de demandas e o painel resumo.

## Backend
O backend foi construído com FastAPI.
Ele oferece rotas para listar, criar, atualizar, excluir demandas e gerar resumo.

## Banco de dados
O banco utilizado é SQLite.
Ele armazena as demandas cadastradas no sistema.

## Infraestrutura
O sistema roda localmente com Docker e Docker Compose.
Isso permite que o ambiente funcione de forma reproduzível.

## Fluxo de Eventos
O sistema agora é orientado a eventos. Um evento externo é enviado para a rota `POST /event`. O backend registra esse evento no banco de dados e, através da função `convert_event_to_demand`, transforma o evento em uma nova demanda no sistema, que é exibida no frontend.

## Papel da IA
A IA pode ser usada como apoio para explicar, revisar e comparar soluções.
Nesta etapa, a referência principal é o gabarito oficial do projeto.