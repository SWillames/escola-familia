# 0001 — FastAPI como framework da API

**Data:** 2026-12-01
**Status:** aceita

## Contexto

O projeto é uma API consumida por um front separado. A turma já conhece Flask
(projeto do petshop).

## Decisão

Usar FastAPI.

## Motivos

- Documentação interativa automática em `/docs`, usada para testar as rotas sem
  ferramentas extras.
- Validação automática dos dados pelos modelos Pydantic: valores inválidos de enums
  como `Momento` são recusados sem código manual.
- Regras de acesso centralizadas com `Depends()`.

## Consequências

- A turma precisa aprender type hints e Pydantic.
- As rotas usam `def` normal (não `async def`), porque o banco é acessado de forma
  síncrona.
