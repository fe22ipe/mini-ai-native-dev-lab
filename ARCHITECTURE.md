# Arquitetura do Central Escolar

Este projeto possui uma arquitetura simples de aplicação web full stack, orientada a eventos e especializada para o domínio escolar.

## Frontend
O frontend foi construído com HTML, CSS e JavaScript puro.
Ele exibe o formulário de cadastro, a lista de demandas, o painel resumo e a lista de eventos recebidos.

## Backend
O backend foi construído com FastAPI.
Ele oferece rotas para listar, criar, atualizar, excluir demandas, gerar resumo e receber eventos externos.

## Banco de dados
O banco utilizado é SQLite.
Ele armazena as demandas cadastradas e os eventos recebidos pelo sistema.

## Infraestrutura
O sistema roda localmente com Docker e Docker Compose.
Isso permite que o ambiente funcione de forma reproduzível.

## Fluxo de Eventos
O sistema agora é orientado a eventos. Um evento externo (ex: chegada de material da secretaria) é enviado para a rota `POST /event`. O backend registra esse evento no banco de dados e, através da função `convert_event_to_demand`, transforma o evento em uma nova demanda no sistema, que é exibida no frontend.

## Papel da IA
A IA pode ser usada como apoio para explicar, revisar e comparar soluções.
Nesta etapa, a referência principal é o gabarito oficial do projeto.