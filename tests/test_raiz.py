from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_raiz_redireciona_para_docs():
    resposta = client.get("/", follow_redirects=False)

    assert resposta.status_code == 307
    assert resposta.headers["location"] == "/docs"
