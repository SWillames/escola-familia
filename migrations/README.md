# Migrações do banco

Esta pasta guarda as migrações do [Alembic](https://alembic.sqlalchemy.org/):
cada arquivo em `versions/` é uma mudança na estrutura ou nos dados do banco,
aplicada em ordem.

Comandos mais usados:

```bash
uv run alembic upgrade head      # aplica todas as migrações pendentes
uv run alembic downgrade -1      # desfaz a última migração
uv run alembic current           # mostra em qual migração o banco está
uv run alembic history           # lista todas as migrações
```

Para criar uma migração nova e conhecer as regras do projeto, veja a seção
"Mudanças no banco (migrações)" do [guia de contribuição](../CONTRIBUTING.md).