from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.db.session import get_session
from app.main import app

client = TestClient(app)


def test_health_retorna_ok_com_banco():
    resposta = client.get("/health")

    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok", "banco": "ok"}


class SessaoSemBanco:
    def execute(self, *args, **kwargs):
        raise OperationalError("SELECT 1", {}, Exception("sem conexão"))


def test_health_retorna_503_sem_banco():
    app.dependency_overrides[get_session] = lambda: SessaoSemBanco()
    try:
        resposta = client.get("/health")
    finally:
        app.dependency_overrides.clear()

    assert resposta.status_code == 503
    assert resposta.json()["banco"] == "indisponível"
