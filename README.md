# Sistema Escola-Família

Sistema de acompanhamento escola-família: a escola registra ocorrências dos alunos
(comportamento, incidentes, elogios) e os responsáveis acompanham e respondem.

Projeto desenvolvido com alunos para a feira de ciências.

> **Status:** em desenvolvimento, etapa 1 (esqueleto da API).

## Tecnologias

- Python 3.14
- FastAPI
- SQLAlchemy 2 + Alembic
- PostgreSQL
- uv (gerenciador de dependências e ambiente)

## Como rodar localmente

Pré-requisito: [uv](https://docs.astral.sh/uv/) instalado.

```bash
uv sync
uv run fastapi dev app/main.py
```

A documentação interativa da API fica em http://127.0.0.1:8000/docs.

## Testes e qualidade de código

```bash
uv run pytest              # testes
uv run ruff check .        # lint
uv run ruff format .       # formatação
```

## Documentação

- [Requisitos](docs/requisitos.md)
- [Diagrama de classes](docs/diagramas/classes.md)
- [Casos de uso](docs/diagramas/casos-de-uso.png)
- [Decisões técnicas](docs/decisoes/)