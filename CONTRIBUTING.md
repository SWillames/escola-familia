# Como contribuir

## Preparar o ambiente

1. Instale o [uv](https://docs.astral.sh/uv/) e o Docker (com o plugin Compose).
   No Windows, instale também o [Git for Windows](https://git-scm.com/) e use o
   **Git Bash** para rodar os comandos deste guia.
2. Clone o repositório e instale as dependências:

```bash
git clone git@github.com:SWillames/escola-familia.git
cd escola-familia
uv sync
cp .env.example .env
```

3. Suba o banco, aplique as migrações e confira se está tudo certo:

```bash
docker compose up -d --wait db
uv run alembic upgrade head
uv run pytest
```

O `--wait` faz o comando esperar o banco ficar pronto antes de devolver o
terminal. Sem ele, o Alembic pode tentar conectar num banco que ainda está
inicializando.

### Sem Docker

Se não for possível usar o Docker, instale o PostgreSQL 18 direto no sistema
e crie o usuário e o banco esperados pelo `.env`:

```sql
CREATE USER escola WITH PASSWORD 'escola' CREATEDB;
CREATE DATABASE escola_familia OWNER escola;
```

No Fedora, é preciso também liberar o login com senha: em
`/var/lib/pgsql/data/pg_hba.conf`, troque `ident` por `scram-sha-256` nas
linhas `host` e reinicie com `sudo systemctl restart postgresql`.

Não rode o PostgreSQL instalado e o do Docker ao mesmo tempo: os dois usam a
porta 5432.

## Fluxo de trabalho

A branch `main` é protegida: ninguém envia código direto para ela. Todo código
entra por pull request (PR), com o CI verde.

1. Atualize a `main`:
   ```bash
   git switch main
   git pull
   ```
2. Crie uma branch para a tarefa:
   ```bash
   git switch -c feat/cadastro-de-turmas
   ```
3. Faça as alterações e commits pequenos.
4. Antes de enviar, rode as verificações:
   ```bash
   docker compose up -d --wait db
   uv run alembic upgrade head
   uv run ruff format .
   uv run ruff check .
   uv run pytest
   ```
5. Envie a branch e abra o PR no GitHub:
   ```bash
   git push -u origin feat/cadastro-de-turmas
   ```
6. Espere o CI ficar verde e a revisão. O merge é feito com **Squash and merge**.
7. Depois do merge, volte para a `main` e apague a branch local:
   ```bash
   git switch main
   git pull
   git branch -d feat/cadastro-de-turmas
   ```

## Mudanças no banco (migrações)

Toda mudança na estrutura do banco é feita por migração, com o Alembic:

1. Altere ou crie o modelo em `app/models/` (e importe modelos novos em
   `app/models/__init__.py`).
2. Gere a migração:
   ```bash
   uv run alembic revision --autogenerate -m "descreve a mudança"
   ```
3. **Leia o arquivo gerado** em `migrations/versions/`. O autogenerate é um
   rascunho: ele não detecta tudo, e uma troca de nome de coluna aparece como
   "apagar e criar", o que perde dados.
4. Aplique e teste a volta:
   ```bash
   uv run alembic upgrade head
   uv run alembic downgrade -1
   uv run alembic upgrade head
   ```

Regras:

- Migração nunca importa modelos de `app/models/`: descreva a tabela com
  `sa.table(...)` dentro da própria migração.
- Migração que já está na `main` não é editada. Para corrigir, crie outra.
- Dados (seeds) ficam em migrações separadas das mudanças de estrutura.

## Nome das branches

Formato `tipo/descricao-curta`, em minúsculas e com hífens:

| Tipo | Quando usar | Exemplo |
|---|---|---|
| `feat/` | Nova funcionalidade | `feat/registro-de-ocorrencia` |
| `fix/` | Correção de erro | `fix/validacao-data-suspensao` |
| `docs/` | Documentação | `docs/diagrama-de-classes` |
| `test/` | Apenas testes | `test/regras-de-acesso` |
| `refactor/` | Melhoria de código sem mudar comportamento | `refactor/separar-schemas` |
| `ci/` | Automação e deploy | `ci/deploy-render` |
| `chore/` | Manutenção (dependências, configuração) | `chore/atualizar-fastapi` |

## Mensagens de commit

Formato `tipo: descrição no imperativo`, com os mesmos tipos das branches:

```
feat: adiciona cadastro de turmas
fix: corrige validação da data de suspensão
docs: atualiza diagrama de casos de uso
```

## Regras

- Um PR resolve **um** assunto. PRs pequenos são revisados mais rápido.
- Nunca faça commit do arquivo `.env` (ele guarda senhas).
- Dependência nova é adicionada com `uv add`, e o `uv.lock` vai junto no commit.
- Mudou o `Dockerfile` ou as dependências? Use `docker compose up --build`.
- Mudou um comportamento? Atualize ou crie o teste correspondente.
- Mudou algo que está documentado? Atualize a documentação no mesmo PR.

## Minha branch ficou desatualizada

Se a `main` recebeu outros PRs enquanto você trabalhava:

```bash
git switch main
git pull
git switch feat/minha-branch
git merge main
```

Se houver conflito, resolva os arquivos marcados, depois `git add` e `git commit`.