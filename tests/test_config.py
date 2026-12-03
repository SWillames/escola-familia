import pytest
from pydantic import ValidationError

from app.core.config import Settings


@pytest.mark.parametrize(
    ("entrada", "esperado"),
    [
        ("postgresql://u:s@host:5432/db", "postgresql+psycopg://u:s@host:5432/db"),
        ("postgres://u:s@host:5432/db", "postgresql+psycopg://u:s@host:5432/db"),
        ("postgresql+psycopg://u:s@host:5432/db", "postgresql+psycopg://u:s@host:5432/db"),
    ],
)
def test_database_url_usa_driver_psycopg(entrada, esperado):
    settings = Settings(database_url=entrada, _env_file=None)

    assert settings.database_url == esperado


def test_database_url_e_obrigatoria(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
