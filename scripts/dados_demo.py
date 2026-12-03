"""Carrega turmas, alunos e ocorrências fictícios para demonstração.

Uso:
    uv run python -m scripts.dados_demo
"""

from datetime import datetime, time, timedelta, timezone

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import Aluno, Momento, Ocorrencia, TipoOcorrencia, Turma

FUSO = timezone(timedelta(hours=-3))

TURMAS = {
    "1º Ano A": (
        1,
        [
            "Ana Clara Souza",
            "Bruno Henrique Lima",
            "Camila Rocha",
            "Davi Oliveira",
            "Eduarda Martins",
            "Felipe Araújo",
        ],
    ),
    "1º Ano B": (
        1,
        [
            "Gabriel Nunes",
            "Helena Castro",
            "Igor Ferreira",
            "Júlia Mendes",
            "Kauã Ribeiro",
            "Laura Pires",
        ],
    ),
    "2º Ano A": (
        2,
        [
            "Lucas Almeida",
            "Maria Eduarda Costa",
            "Matheus Barbosa",
            "Nicole Teixeira",
            "Otávio Gomes",
            "Pietra Carvalho",
        ],
    ),
    "2º Ano B": (
        2,
        [
            "Rafael Moreira",
            "Sofia Cardoso",
            "Thiago Ramos",
            "Valentina Dias",
            "Vinícius Freitas",
            "Yasmin Lopes",
        ],
    ),
    "3º Ano A": (
        3,
        [
            "Arthur Monteiro",
            "Beatriz Farias",
            "Caio Batista",
            "Isabela Correia",
            "João Pedro Vieira",
            "Larissa Pinto",
        ],
    ),
    "3º Ano B": (
        3,
        [
            "Miguel Duarte",
            "Natália Fonseca",
            "Pedro Henrique Sales",
            "Rebeca Moura",
            "Samuel Cunha",
            "Vitória Brandão",
        ],
    ),
}

HORARIOS = {
    Momento.ENTRADA: time(7, 10),
    Momento.AULA: time(9, 30),
    Momento.INTERVALO: time(10, 0),
    Momento.ALMOCO: time(12, 5),
    Momento.SAIDA: time(16, 40),
}

# (aluno, tipo, momento, disciplina, dias atrás, descrição)
OCORRENCIAS = [
    (
        "Ana Clara Souza",
        "Elogio / destaque positivo",
        Momento.AULA,
        "Matemática",
        1,
        "Ajudou os colegas na resolução dos exercícios de funções.",
    ),
    (
        "Ana Clara Souza",
        "Chegou atrasado",
        Momento.ENTRADA,
        None,
        4,
        "Chegou 15 minutos após o início da primeira aula.",
    ),
    (
        "Bruno Henrique Lima",
        "Utilizando celular",
        Momento.AULA,
        "Química",
        3,
        "Usando o celular durante a explicação, mesmo após ser orientado.",
    ),
    (
        "Bruno Henrique Lima",
        "Saída sem autorização",
        Momento.INTERVALO,
        None,
        1,
        "Saiu da escola durante o intervalo sem autorização.",
    ),
    (
        "Gabriel Nunes",
        "Agressão física",
        Momento.ALMOCO,
        None,
        2,
        "Envolveu-se em uma briga com um colega na fila do almoço.",
    ),
    (
        "Gabriel Nunes",
        "Aluno suspenso",
        Momento.SAIDA,
        None,
        1,
        "Suspenso por dois dias após a briga no almoço.",
    ),
    (
        "Helena Castro",
        "Aluno sofreu incidente / passou mal",
        Momento.AULA,
        "Educação Física",
        1,
        "Torceu o tornozelo durante a aula. Recebeu atendimento e os responsáveis foram avisados.",
    ),
    (
        "Lucas Almeida",
        "Não fez atividade",
        Momento.AULA,
        "Língua Portuguesa",
        3,
        "Não entregou a redação solicitada.",
    ),
    (
        "Sofia Cardoso",
        "Elogio / destaque positivo",
        Momento.AULA,
        "Biologia",
        2,
        "Excelente apresentação do trabalho sobre ecossistemas.",
    ),
    (
        "Arthur Monteiro",
        "Conversa durante a prova",
        Momento.AULA,
        "Física",
        5,
        "Conversando com o colega durante a avaliação bimestral.",
    ),
]


def main() -> None:
    with SessionLocal() as sessao:
        if sessao.scalar(select(Turma).where(Turma.nome == "1º Ano A")):
            print("Os dados de demonstração já foram carregados. Nada a fazer.")
            return

        alunos: dict[str, Aluno] = {}
        numero = 1
        for nome_turma, (ano, nomes) in TURMAS.items():
            turma = Turma(nome=nome_turma, ano=ano)
            sessao.add(turma)
            sessao.flush()
            for nome in nomes:
                aluno = Aluno(nome=nome, matricula=f"2026{numero:04d}", turma_id=turma.id)
                sessao.add(aluno)
                alunos[nome] = aluno
                numero += 1
        sessao.flush()

        tipos = {tipo.nome: tipo for tipo in sessao.scalars(select(TipoOcorrencia))}
        hoje = datetime.now(FUSO).date()

        for nome_aluno, nome_tipo, momento, disciplina, dias_atras, descricao in OCORRENCIAS:
            tipo = tipos[nome_tipo]
            dia = hoje - timedelta(days=dias_atras)
            ocorrencia = Ocorrencia(
                aluno_id=alunos[nome_aluno].id,
                tipo_ocorrencia_id=tipo.id,
                descricao=descricao,
                data_hora=datetime.combine(dia, HORARIOS[momento], tzinfo=FUSO),
                momento=momento,
                disciplina=disciplina,
                registrado_por="Coordenação (demonstração)",
            )
            if tipo.exige_periodo:
                ocorrencia.data_inicio = dia + timedelta(days=1)
                ocorrencia.data_fim = dia + timedelta(days=2)
            sessao.add(ocorrencia)

        sessao.commit()
        print(
            f"Carregados: {len(TURMAS)} turmas, {len(alunos)} alunos "
            f"e {len(OCORRENCIAS)} ocorrências."
        )


if __name__ == "__main__":
    main()
