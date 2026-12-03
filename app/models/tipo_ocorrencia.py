from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class TipoOcorrencia(Base):
    __tablename__ = "tipo_ocorrencia"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    categoria: Mapped[str] = mapped_column(String(50))
    urgente: Mapped[bool] = mapped_column(default=False)
    exige_periodo: Mapped[bool] = mapped_column(default=False)
    somente_gestao: Mapped[bool] = mapped_column(default=False)
    ativo: Mapped[bool] = mapped_column(default=True)
