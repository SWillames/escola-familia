from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models import Momento


class Leitura(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TurmaLeitura(Leitura):
    id: int
    nome: str
    ano: int


class AlunoLeitura(Leitura):
    id: int
    nome: str
    matricula: str
    turma_id: int


class TipoOcorrenciaLeitura(Leitura):
    id: int
    nome: str
    categoria: str
    urgente: bool
    exige_periodo: bool
    somente_gestao: bool


class OcorrenciaCriacao(BaseModel):
    tipo_ocorrencia_id: int
    descricao: str = Field(min_length=3, max_length=2000)
    momento: Momento
    disciplina: str | None = Field(default=None, max_length=50)
    data_inicio: date | None = None
    data_fim: date | None = None
    registrado_por: str = Field(min_length=3, max_length=100)

    @model_validator(mode="after")
    def periodo_valido(self):
        if self.data_inicio and self.data_fim and self.data_fim < self.data_inicio:
            raise ValueError("A data de fim não pode ser anterior à data de início")
        return self


class ComentarioCriacao(BaseModel):
    autor: str = Field(min_length=3, max_length=100)
    texto: str = Field(min_length=1, max_length=1000)


class ComentarioLeitura(Leitura):
    id: int
    autor: str
    texto: str
    data_hora: datetime


class OcorrenciaLeitura(Leitura):
    id: int
    aluno_id: int
    tipo: TipoOcorrenciaLeitura
    descricao: str
    data_hora: datetime
    momento: Momento
    disciplina: str | None
    data_inicio: date | None
    data_fim: date | None
    registrado_por: str
    comentarios: list[ComentarioLeitura]
