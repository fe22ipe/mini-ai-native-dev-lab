# Mini AI-Native Dev Lab

Este projeto é um laboratório simples para aprender como um sistema full stack funciona na prática.

Ele mostra a comunicação entre:
- frontend: a parte que o usuário vê
- backend: a parte que processa as requisições
- API: a ponte entre frontend e backend
- banco de dados: onde os dados ficam salvos
- Docker Compose: como subir todos os serviços juntos

## Como executar

No terminal, dentro da pasta do projeto, execute:

```bash
docker compose up --build
```

Depois abra no navegador:
- Frontend: http://localhost:8080
- API: http://localhost:8000/projects
- Documentação da API: http://localhost:8000/docs

## Estrutura principal

- `frontend/`: arquivos da interface do usuário
- `backend/app/main.py`: aplicação da API
- `backend/app/database.py`: configuração do banco SQLite
- `docker-compose.yml`: define os serviços e as portas

## Objetivo didático

O projeto foi criado para ser simples, fácil de entender e bom para aprender conceitos básicos de desenvolvimento web local.