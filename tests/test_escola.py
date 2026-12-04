import pytest
from sqlalchemy import select

from app.models import Aluno, TipoOcorrencia, Turma


@pytest.fixture
def aluno(sessao):
    turma = Turma(nome="1º Ano Teste", ano=1)
    sessao.add(turma)
    sessao.flush()
    aluno = Aluno(nome="Aluno Teste", matricula="T0001", turma_id=turma.id)
    sessao.add(aluno)
    sessao.flush()
    return aluno


def id_do_tipo(sessao, nome):
    return sessao.scalar(select(TipoOcorrencia.id).where(TipoOcorrencia.nome == nome))


def dados_ocorrencia(sessao, nome_tipo, **extras):
    return {
        "tipo_ocorrencia_id": id_do_tipo(sessao, nome_tipo),
        "descricao": "Descrição de teste",
        "momento": "AULA",
        "registrado_por": "Prof. Teste",
        **extras,
    }


def test_lista_tipos_ativos(client):
    resposta = client.get("/tipos-ocorrencia")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 32


def test_lista_alunos_da_turma(client, aluno):
    resposta = client.get(f"/turmas/{aluno.turma_id}/alunos")

    assert resposta.status_code == 200
    assert [a["nome"] for a in resposta.json()] == ["Aluno Teste"]


def test_turma_inexistente_retorna_404(client):
    assert client.get("/turmas/999999/alunos").status_code == 404


def test_registra_ocorrencia_e_aparece_na_linha_do_tempo(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(sessao, "Chegou atrasado", momento="ENTRADA"),
    )

    assert resposta.status_code == 201
    assert resposta.json()["tipo"]["nome"] == "Chegou atrasado"

    linha = client.get(f"/alunos/{aluno.id}/ocorrencias").json()
    assert len(linha) == 1


def test_suspensao_sem_periodo_e_recusada(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(sessao, "Aluno suspenso"),
    )

    assert resposta.status_code == 422


def test_suspensao_com_periodo_e_aceita(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(
            sessao, "Aluno suspenso", data_inicio="2026-12-04", data_fim="2026-12-05"
        ),
    )

    assert resposta.status_code == 201


def test_periodo_invertido_e_recusado(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(
            sessao, "Aluno suspenso", data_inicio="2026-12-05", data_fim="2026-12-04"
        ),
    )

    assert resposta.status_code == 422


def test_momento_invalido_e_recusado(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(sessao, "Chegou atrasado", momento="LANCHE"),
    )

    assert resposta.status_code == 422


def test_aluno_inexistente_retorna_404(client, sessao):
    resposta = client.post(
        "/alunos/999999/ocorrencias",
        json=dados_ocorrencia(sessao, "Chegou atrasado"),
    )

    assert resposta.status_code == 404


def registrar(client, sessao, aluno):
    resposta = client.post(
        f"/alunos/{aluno.id}/ocorrencias",
        json=dados_ocorrencia(sessao, "Chegou atrasado", momento="ENTRADA"),
    )
    return resposta.json()["id"]


def test_comentario_aparece_na_linha_do_tempo(client, sessao, aluno):
    ocorrencia_id = registrar(client, sessao, aluno)

    resposta = client.post(
        f"/ocorrencias/{ocorrencia_id}/comentarios",
        json={"autor": "Mãe do aluno", "texto": "Ele perdeu o ônibus, vou conversar com ele."},
    )
    assert resposta.status_code == 201

    linha = client.get(f"/alunos/{aluno.id}/ocorrencias").json()
    assert [c["autor"] for c in linha[0]["comentarios"]] == ["Mãe do aluno"]


def test_ocorrencia_nova_comeca_sem_comentarios(client, sessao, aluno):
    registrar(client, sessao, aluno)

    linha = client.get(f"/alunos/{aluno.id}/ocorrencias").json()
    assert linha[0]["comentarios"] == []


def test_comentario_em_ocorrencia_inexistente_retorna_404(client):
    resposta = client.post(
        "/ocorrencias/999999/comentarios",
        json={"autor": "Mãe do aluno", "texto": "Olá"},
    )
    assert resposta.status_code == 404


def test_comentario_vazio_e_recusado(client, sessao, aluno):
    ocorrencia_id = registrar(client, sessao, aluno)

    resposta = client.post(
        f"/ocorrencias/{ocorrencia_id}/comentarios",
        json={"autor": "Mãe do aluno", "texto": ""},
    )
    assert resposta.status_code == 422
