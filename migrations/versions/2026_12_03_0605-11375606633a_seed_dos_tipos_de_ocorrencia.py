"""seed dos tipos de ocorrencia

Revision ID: 11375606633a
Revises: aa11b4936b25
Create Date: 2026-12-03 06:05:56.965415

"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "11375606633a"
down_revision: str | Sequence[str] | None = "aa11b4936b25"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


TIPOS = [
    ("Chegou atrasado", "Frequência e pontualidade", False, False, False),
    ("Não fez atividade", "Atividades e material", False, False, False),
    ("Conversando durante a aula", "Comportamento em sala", False, False, False),
    ("Utilizando celular", "Uso de celular", False, False, False),
    ("Indisciplina durante a aula", "Comportamento em sala", False, False, False),
    ("Agressão verbal", "Convivência e agressão", False, False, False),
    ("Agressão física", "Convivência e agressão", True, False, False),
    ("Saída sem autorização", "Frequência e pontualidade", True, False, False),
    ("Sem material para aula", "Atividades e material", False, False, False),
    ("Danos ao patrimônio", "Patrimônio", False, False, False),
    ("Postura inadequada", "Comportamento em sala", False, False, False),
    ("Atividade incompleta", "Atividades e material", False, False, False),
    ("Livro danificado", "Atividades e material", False, False, False),
    ("Não trouxe o livro", "Atividades e material", False, False, False),
    ("Ameaça", "Convivência e agressão", True, False, False),
    ("Aluno com boné", "Comportamento em sala", False, False, False),
    ("Aluno com fone de ouvido", "Comportamento em sala", False, False, False),
    ("Tarefa transcrita de outro aluno", "Atividades e material", False, False, False),
    ("Sem atividade de casa", "Atividades e material", False, False, False),
    ("Conversa durante a prova", "Avaliação", False, False, False),
    ("Consumindo balas, chicletes", "Comportamento em sala", False, False, False),
    ("Danos materiais", "Patrimônio", False, False, False),
    ("Atividade desorganizada", "Atividades e material", False, False, False),
    ("Aluno suspenso", "Medidas disciplinares", True, True, True),
    ("Gestos obscenos", "Convivência e agressão", False, False, False),
    ("Gazeando aula", "Frequência e pontualidade", True, False, False),
    ("Namoro na escola", "Comportamento em sala", False, False, False),
    ("Falta sem justificativa", "Frequência e pontualidade", False, False, False),
    ("Colando durante a avaliação", "Avaliação", False, False, False),
    ("Advertido pela direção", "Medidas disciplinares", False, False, True),
    ("Aluno sofreu incidente / passou mal", "Saúde e bem-estar", True, False, False),
    ("Elogio / destaque positivo", "Destaque positivo", False, False, False),
]


def upgrade() -> None:
    """Insere os tipos de ocorrência da lista oficial da escola."""
    tipo_ocorrencia = sa.table(
        "tipo_ocorrencia",
        sa.column("nome", sa.String),
        sa.column("categoria", sa.String),
        sa.column("urgente", sa.Boolean),
        sa.column("exige_periodo", sa.Boolean),
        sa.column("somente_gestao", sa.Boolean),
        sa.column("ativo", sa.Boolean),
    )
    op.bulk_insert(
        tipo_ocorrencia,
        [
            {
                "nome": nome,
                "categoria": categoria,
                "urgente": urgente,
                "exige_periodo": exige_periodo,
                "somente_gestao": somente_gestao,
                "ativo": True,
            }
            for nome, categoria, urgente, exige_periodo, somente_gestao in TIPOS
        ],
    )


def downgrade() -> None:
    """Remove os tipos de ocorrência inseridos pelo seed."""
    op.execute("DELETE FROM tipo_ocorrencia")
