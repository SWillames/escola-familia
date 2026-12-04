from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import SessionDep
from app.models import Aluno, Comentario, Ocorrencia, TipoOcorrencia, Turma
from app.schemas import (
    AlunoLeitura,
    ComentarioCriacao,
    ComentarioLeitura,
    OcorrenciaCriacao,
    OcorrenciaLeitura,
    TipoOcorrenciaLeitura,
    TurmaLeitura,
)

router = APIRouter()


def buscar_aluno(sessao: Session, aluno_id: int) -> Aluno:
    aluno = sessao.get(Aluno, aluno_id)
    if aluno is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Aluno não encontrado")
    return aluno


@router.get(
    "/tipos-ocorrencia",
    response_model=list[TipoOcorrenciaLeitura],
    tags=["tipos de ocorrência"],
)
def listar_tipos(sessao: SessionDep):
    consulta = select(TipoOcorrencia).where(TipoOcorrencia.ativo).order_by(TipoOcorrencia.id)
    return sessao.scalars(consulta).all()


@router.get("/turmas", response_model=list[TurmaLeitura], tags=["turmas"])
def listar_turmas(sessao: SessionDep):
    return sessao.scalars(select(Turma).order_by(Turma.nome)).all()


@router.get("/turmas/{turma_id}/alunos", response_model=list[AlunoLeitura], tags=["turmas"])
def listar_alunos_da_turma(turma_id: int, sessao: SessionDep):
    if sessao.get(Turma, turma_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Turma não encontrada")
    consulta = select(Aluno).where(Aluno.turma_id == turma_id).order_by(Aluno.nome)
    return sessao.scalars(consulta).all()


@router.get("/alunos/{aluno_id}", response_model=AlunoLeitura, tags=["alunos"])
def obter_aluno(aluno_id: int, sessao: SessionDep):
    return buscar_aluno(sessao, aluno_id)


@router.get(
    "/alunos/{aluno_id}/ocorrencias",
    response_model=list[OcorrenciaLeitura],
    tags=["alunos"],
)
def linha_do_tempo(aluno_id: int, sessao: SessionDep):
    buscar_aluno(sessao, aluno_id)
    consulta = (
        select(Ocorrencia)
        .where(Ocorrencia.aluno_id == aluno_id)
        .order_by(Ocorrencia.data_hora.desc(), Ocorrencia.id.desc())
    )
    return sessao.scalars(consulta).all()


@router.post(
    "/alunos/{aluno_id}/ocorrencias",
    response_model=OcorrenciaLeitura,
    status_code=status.HTTP_201_CREATED,
    tags=["alunos"],
)
def registrar_ocorrencia(aluno_id: int, dados: OcorrenciaCriacao, sessao: SessionDep):
    buscar_aluno(sessao, aluno_id)

    tipo = sessao.get(TipoOcorrencia, dados.tipo_ocorrencia_id)
    if tipo is None or not tipo.ativo:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, "Tipo de ocorrência inválido")
    if tipo.exige_periodo and (dados.data_inicio is None or dados.data_fim is None):
        raise HTTPException(
            status.HTTP_422_UNPROCESSABLE_CONTENT,
            f"O tipo '{tipo.nome}' exige data de início e de fim",
        )

    ocorrencia = Ocorrencia(aluno_id=aluno_id, **dados.model_dump())
    sessao.add(ocorrencia)
    sessao.commit()
    sessao.refresh(ocorrencia)
    return ocorrencia


@router.post(
    "/ocorrencias/{ocorrencia_id}/comentarios",
    response_model=ComentarioLeitura,
    status_code=status.HTTP_201_CREATED,
    tags=["comentários"],
)
def comentar_ocorrencia(ocorrencia_id: int, dados: ComentarioCriacao, sessao: SessionDep):
    if sessao.get(Ocorrencia, ocorrencia_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Ocorrência não encontrada")

    comentario = Comentario(ocorrencia_id=ocorrencia_id, **dados.model_dump())
    sessao.add(comentario)
    sessao.commit()
    sessao.refresh(comentario)
    return comentario
