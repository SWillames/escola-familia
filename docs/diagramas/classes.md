# Diagrama de classes

```mermaid
classDiagram
  class Perfil {
    <<enumeration>>
    GESTAO
    PROFESSOR
    SECRETARIA
    RESPONSAVEL
  }
  class Momento {
    <<enumeration>>
    ENTRADA
    AULA
    INTERVALO
    ALMOCO
    SAIDA
  }
  class Usuario {
    +int id
    +String nome
    +String email
    -String senhaHash
    +Perfil perfil
    +podeVerAluno(aluno) bool
  }
  class Turma {
    +int id
    +String nome
    +int ano
  }
  class Aluno {
    +int id
    +String nome
    +String matricula
  }
  class ProfessorTurma {
    +String disciplina
  }
  class ResponsavelAluno {
    +String parentesco
  }
  class TipoOcorrencia {
    +int id
    +String nome
    +String categoria
    +bool urgente
    +bool exigePeriodo
    +bool somenteGestao
    +bool ativo
  }
  class Ocorrencia {
    +int id
    +String descricao
    +DateTime dataHora
    +Momento momento
    +String disciplina
    +Date dataInicio
    +Date dataFim
    +DateTime cienteEm
    +marcarCiente()
    +estaAtiva() bool
  }
  class Mensagem {
    +int id
    +String texto
    +DateTime criadaEm
  }
  Usuario ..> Perfil
  Ocorrencia ..> Momento
  Turma "1" -- "*" Aluno : possui
  Usuario "1" -- "*" ProfessorTurma
  Turma "1" -- "*" ProfessorTurma
  Usuario "1" -- "*" ResponsavelAluno
  Aluno "1" -- "*" ResponsavelAluno
  Aluno "1" -- "*" Ocorrencia : recebe
  TipoOcorrencia "1" -- "*" Ocorrencia : classifica
  Usuario "1" -- "*" Ocorrencia : registra
  Aluno "1" -- "*" Mensagem : sobre
  Usuario "1" -- "*" Mensagem : escreve
  Ocorrencia "0..1" -- "*" Mensagem : comentada em
```
