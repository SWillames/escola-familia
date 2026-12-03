import enum
from datetime import date, datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.tipo_ocorrencia import TipoOcorrencia


class Momento(enum.StrEnum):
    ENTRADA = "ENTRADA"
    AULA = "AULA"
    INTERVALO = "INTERVALO"
    ALMOCO = "ALMOCO"
    SAIDA = "SAIDA"


class Ocorrencia(Base):
    __tablename__ = "ocorrencia"

    id: Mapped[int] = mapped_column(primary_key=True)
    aluno_id: Mapped[int] = mapped_column(ForeignKey("aluno.id"), index=True)
    tipo_ocorrencia_id: Mapped[int] = mapped_column(ForeignKey("tipo_ocorrencia.id"))
    descricao: Mapped[str] = mapped_column(Text)
    data_hora: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    momento: Mapped[Momento] = mapped_column(Enum(Momento, native_enum=False, length=20))
    disciplina: Mapped[str | None] = mapped_column(String(50))
    data_inicio: Mapped[date | None]
    data_fim: Mapped[date | None]
    registrado_por: Mapped[str] = mapped_column(String(100))

    tipo: Mapped[TipoOcorrencia] = relationship(lazy="joined")
