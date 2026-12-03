# Sistema Escola-Família

Sistema de acompanhamento escola-família: a escola registra ocorrências dos alunos
(comportamento, incidentes, elogios) e os responsáveis acompanham e respondem.

Projeto desenvolvido com alunos para a feira de ciências.

> **Status:** em desenvolvimento (MVP para a feira de ciências).

## Tecnologias

- Python 3.14
- FastAPI
- SQLAlchemy 2 + Alembic
- PostgreSQL 18
- uv (gerenciador de dependências e ambiente)
- Docker e Docker Compose
- GitHub Actions (CI)
- Render (deploy)

## Como rodar localmente

Pré-requisitos: [uv](https://docs.astral.sh/uv/) e Docker (para o banco).

```bash
uv sync
cp .env.example .env
docker compose up -d db
uv run alembic upgrade head
uv run fastapi dev app/main.py
```

A documentação interativa da API fica em http://127.0.0.1:8000/docs.

Sem Docker? Veja a seção "Sem Docker" no [guia de contribuição](CONTRIBUTING.md).

## Como rodar com Docker

Para rodar a API e o banco, os dois em containers:

```bash
cp .env.example .env
docker compose up --build
```

A API fica em http://127.0.0.1:8000/docs e o PostgreSQL em `localhost:5432`.
Para parar: `docker compose down`.

## Testes e qualidade de código

Os testes precisam do PostgreSQL rodando e com as migrações aplicadas
(`docker compose up -d db` e `uv run alembic upgrade head`).

```bash
uv run pytest              # testes
uv run ruff check .        # lint
uv run ruff format .       # formatação
```

## Deploy

O deploy é automático: cada merge na `main` com o CI verde é publicado no
[Render](https://render.com), conforme o arquivo `render.yaml`.

- API: https://escola-familia-api.onrender.com/docs

O plano gratuito desliga a API depois de 15 minutos sem acesso. A primeira
requisição depois disso demora cerca de um minuto.

## Documentação

- [Como contribuir](CONTRIBUTING.md)
- [Requisitos](docs/requisitos.md)
- [Diagrama de classes](docs/diagramas/classes.md)
- [Casos de uso](docs/diagramas/casos-de-uso.png)
- [Decisões técnicas](docs/decisoes/)