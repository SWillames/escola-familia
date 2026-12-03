from collections.abc import Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Connection, create_engine, text
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_session
from app.main import app

RAIZ = Path(__file__).resolve().parents[1]


def url_do_banco_de_teste() -> URL:
    url = make_url(get_settings().database_url)
    return url.set(database=f"{url.database}_test")


def criar_banco_se_nao_existir(url: URL) -> None:
    engine = create_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    with engine.connect() as conexao:
        existe = conexao.scalar(
            text("SELECT 1 FROM pg_database WHERE datname = :nome"),
            {"nome": url.database},
        )
        if not existe:
            conexao.execute(text(f'CREATE DATABASE "{url.database}"'))
    engine.dispose()


def aplicar_migracoes(url: URL) -> None:
    config = Config(str(RAIZ / "alembic.ini"))
    config.set_main_option("script_location", str(RAIZ / "migrations"))
    url_texto = url.render_as_string(hide_password=False)
    config.set_main_option("sqlalchemy.url", url_texto.replace("%", "%%"))
    command.upgrade(config, "head")


@pytest.fixture(scope="session")
def conexao() -> Iterator[Connection]:
    url = url_do_banco_de_teste()
    criar_banco_se_nao_existir(url)
    aplicar_migracoes(url)

    engine = create_engine(url)
    with engine.connect() as conexao:
        yield conexao
    engine.dispose()


@pytest.fixture
def sessao(conexao: Connection) -> Iterator[Session]:
    transacao = conexao.begin()
    sessao = Session(
        bind=conexao,
        join_transaction_mode="create_savepoint",
        expire_on_commit=False,
    )

    yield sessao

    sessao.close()
    transacao.rollback()


@pytest.fixture
def client(sessao: Session) -> Iterator[TestClient]:
    app.dependency_overrides[get_session] = lambda: sessao
    with TestClient(app) as cliente:
        yield cliente
    app.dependency_overrides.clear()
