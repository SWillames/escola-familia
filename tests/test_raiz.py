from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_raiz_mostra_a_pagina_inicial():
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert "text/html" in resposta.headers["content-type"]
    assert "Sistema Escola-Família" in resposta.text


def test_arquivos_estaticos_sao_servidos():
    assert client.get("/static/app.js").status_code == 200
    assert client.get("/static/estilo.css").status_code == 200
