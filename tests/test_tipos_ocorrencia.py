from sqlalchemy import func, select

from app.db.session import SessionLocal
from app.models import TipoOcorrencia


def contar(*condicoes) -> int:
    with SessionLocal() as session:
        consulta = select(func.count()).select_from(TipoOcorrencia).where(*condicoes)
        return session.scalar(consulta)


def test_seed_tem_32_tipos():
    assert contar() == 32


def test_seed_tem_6_tipos_urgentes():
    assert contar(TipoOcorrencia.urgente) == 6


def test_seed_tem_2_tipos_exclusivos_da_gestao():
    assert contar(TipoOcorrencia.somente_gestao) == 2


def test_apenas_suspensao_exige_periodo():
    with SessionLocal() as session:
        nomes = session.scalars(
            select(TipoOcorrencia.nome).where(TipoOcorrencia.exige_periodo)
        ).all()

    assert nomes == ["Aluno suspenso"]
