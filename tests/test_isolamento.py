from sqlalchemy import func, select

from app.models import TipoOcorrencia

# Os dois testes abaixo rodam nesta ordem (o pytest segue a ordem do arquivo).
# O primeiro grava e faz commit; o segundo confirma que nada sobrou.


def contar(sessao) -> int:
    return sessao.scalar(select(func.count()).select_from(TipoOcorrencia))


def test_1_grava_e_faz_commit(sessao):
    sessao.add(TipoOcorrencia(nome="Tipo criado no teste", categoria="Teste"))
    sessao.commit()

    assert contar(sessao) == 33


def test_2_nao_ve_o_que_o_teste_anterior_gravou(sessao):
    assert contar(sessao) == 32
