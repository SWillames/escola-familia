from sqlalchemy import func, select

from app.models import TipoOcorrencia


def contar(sessao, *condicoes) -> int:
    consulta = select(func.count()).select_from(TipoOcorrencia).where(*condicoes)
    return sessao.scalar(consulta)


def test_seed_tem_32_tipos(sessao):
    assert contar(sessao) == 32


def test_seed_tem_6_tipos_urgentes(sessao):
    assert contar(sessao, TipoOcorrencia.urgente) == 6


def test_seed_tem_2_tipos_exclusivos_da_gestao(sessao):
    assert contar(sessao, TipoOcorrencia.somente_gestao) == 2


def test_apenas_suspensao_exige_periodo(sessao):
    nomes = sessao.scalars(select(TipoOcorrencia.nome).where(TipoOcorrencia.exige_periodo)).all()

    assert nomes == ["Aluno suspenso"]
