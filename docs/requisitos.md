# Sistema Escola-Família — Ideias e requisitos

Dec 1, 2026 · @Sergio

## 1. Visão geral

1. Objetivo
   - Criar um canal entre a escola e os responsáveis
   - A escola registra o que acontece com o aluno; o responsável acompanha e responde
2. Contexto da escola
   - Escola em tempo integral (aluno passa o dia todo na escola)
   - Cada turma tem vários professores, um por disciplina
   - No intervalo e no almoço, duas secretárias controlam filas e monitoram o comportamento
3. Fases do projeto
   - Fase 1: MVP para apresentação na feira, com dados fictícios
   - Fase 2: depois da feira, adaptar para uso real pela escola

## 2. Perfis de usuário

1. Gestão / coordenação
   - Cadastra turmas, alunos, professores, secretárias e responsáveis
   - Vincula responsáveis aos alunos e professores às turmas
   - Mantém a lista de tipos de ocorrência
   - Registra qualquer ocorrência, inclusive suspensão e advertência da direção
   - Vê todas as turmas e responde mensagens
2. Professor
   - Vê apenas as turmas em que leciona
   - Registra ocorrências dos alunos dessas turmas, escolhendo o tipo da lista da escola
   - Vê o histórico do aluno e responde mensagens
3. Secretaria
   - Registra ocorrências de alunos de qualquer turma
   - Atua na entrada, no intervalo, no almoço e na saída
   - Não cadastra nada e não registra suspensão ou advertência da direção
4. Responsável
   - Tem login próprio, vinculado a um ou mais alunos
   - Vê somente os próprios filhos
   - Lê a linha do tempo, marca como ciente, comenta ocorrências e envia mensagens

## 3. Funcionalidades

1. Turmas e alunos
   - Lista de turmas (nome e ano)
   - Lista de alunos por turma (nome e matrícula)
   - Ao clicar no aluno, abre a linha do tempo dele
2. Ocorrências
   - Registro com tipo, descrição, data e hora
   - Momento do dia: entrada, aula, intervalo, almoço ou saída
   - Disciplina, quando o momento for aula
   - Período de início e fim, quando o tipo exigir (suspensão)
3. Linha do tempo do aluno
   - Ocorrências e mensagens em ordem de data
   - Destaque visual por categoria: notícia boa, ruim ou urgente
4. Conversa com os responsáveis
   - Responsável comenta uma ocorrência específica
   - Responsável envia mensagem geral à escola
   - Gestão, professor e secretaria respondem
5. Confirmação de leitura
   - Responsável marca a ocorrência como ciente
   - A escola vê quem leu e quando
6. Login e permissões
   - Cada usuário entra com e-mail e senha
   - Cada perfil vê e faz apenas o que lhe cabe

## 4. Tipos de ocorrência

São 32 tipos: 30 da lista da escola (sem as repetições) e 2 novos. Itens marcados com (urgente) ganham destaque; itens com (só gestão) não aparecem para professor e secretaria.

1. Frequência e pontualidade
   - Chegou atrasado
   - Saída sem autorização (urgente)
   - Gazeando aula (urgente)
   - Falta sem justificativa
2. Atividades e material
   - Não fez atividade
   - Sem material para aula
   - Atividade incompleta
   - Livro danificado
   - Não trouxe o livro
   - Tarefa transcrita de outro aluno
   - Sem atividade de casa
   - Atividade desorganizada
3. Comportamento em sala
   - Conversando durante a aula
   - Indisciplina durante a aula
   - Postura inadequada
   - Aluno com boné
   - Aluno com fone de ouvido
   - Consumindo balas, chicletes
   - Namoro na escola
4. Uso de celular
   - Utilizando celular
5. Convivência e agressão
   - Agressão verbal
   - Agressão física (urgente)
   - Ameaça (urgente)
   - Gestos obscenos
6. Patrimônio
   - Danos ao patrimônio
   - Danos materiais
7. Avaliação
   - Conversa durante a prova
   - Colando durante a avaliação
8. Medidas disciplinares
   - Aluno suspenso (urgente, só gestão, exige período)
   - Advertido pela direção (só gestão)
9. Saúde e bem-estar (novo)
   - Aluno sofreu incidente / passou mal (urgente)
10. Destaque positivo (novo)
    - Elogio / destaque positivo

## 5. Regras de negócio

1. Acesso
   - Responsável vê somente os alunos vinculados a ele
   - Professor vê somente os alunos das turmas em que leciona
   - Gestão e secretaria veem todos os alunos
2. Registro de ocorrências
   - O tipo sempre vem da lista cadastrada pela escola
   - Tipos "só gestão" não aparecem para professor e secretaria
   - Suspensão exige data de início e de fim
   - Uma ocorrência não pode ser apagada, só corrigida, e a correção fica registrada
3. Lista de tipos
   - A gestão pode incluir, editar ou desativar tipos
   - Um tipo desativado some da lista, mas as ocorrências antigas continuam no histórico
4. Ocorrências urgentes
   - Aparecem em destaque na linha do tempo
   - Candidatas a notificação imediata ao responsável
5. Ciência
   - Toda ocorrência mostra se o responsável já está ciente e quando

## 6. Tecnologia e etapas do MVP

1. Tecnologia
   - Linguagem: Python (definido)
   - Framework da API: FastAPI (definido)
   - ORM: SQLAlchemy 2.0 com Alembic para migrações (definido)
   - Banco: PostgreSQL (definido)
   - Ambiente: Docker e Docker Compose (definido); se os computadores do laboratório não suportarem, ambiente virtual com pip e PostgreSQL instalado localmente para testes
   - Hospedagem: Render, plano gratuito para a feira (recomendado)
2. Etapas
   - v1: cadastro e listagem de turmas e alunos, sem login
   - v2: tipos de ocorrência (com a lista da escola) e registro de ocorrências na linha do tempo
   - v3: login com os quatro perfis e as regras de acesso
   - v4: mensagens e comentários dos responsáveis
   - v5: ciente, destaque de urgentes, filtros por tipo e período, relatório por turma
3. Cuidados para o dia da feira
   - Usar somente dados fictícios
   - Abrir o sistema alguns minutos antes, porque o plano gratuito desliga a API após 15 minutos sem uso
   - O banco gratuito do Render expira em 30 dias: manter o seed pronto para recriar

## 7. Perguntas para coordenação e direção

1. Ocorrências
   - A lista de 30 tipos está completa e atualizada?
   - Os tipos urgentes escolhidos estão corretos? Falta algum?
   - Além de suspensão e advertência, há outro tipo que só a direção pode registrar?
   - Uma ocorrência registrada pelo professor precisa ser aprovada pela coordenação antes de o responsável ver?
   - Quanto tempo depois do fato a ocorrência pode ser registrada ou corrigida?
2. Secretarias
   - Elas registram só no intervalo, almoço, entrada e saída, ou também durante as aulas?
   - Elas também respondem mensagens dos responsáveis?
3. Responsáveis
   - Quem pode ter acesso: pai, mãe, avós, outros responsáveis legais?
   - Como o responsável recebe o primeiro acesso (senha inicial, convite por e-mail)?
   - O responsável pode mandar mensagem a qualquer professor ou só à coordenação?
   - Existe horário em que a escola não responde mensagens?
4. Comunicação
   - Ocorrência urgente deve avisar o responsável na hora? Por qual canal (e-mail, WhatsApp, SMS)?
   - A escola quer avisos gerais para a turma toda (reuniões, eventos)?
   - O responsável poderá avisar saídas antecipadas ou faltas pelo sistema?
5. Relatórios
   - A direção precisa de relatórios (ocorrências por turma, por tipo, por período)?
   - Esses dados serão usados em conselho de classe?
6. Estrutura da escola
   - Quantas turmas, alunos e professores existem hoje?
   - Como funcionam as eletivas, oficinas ou outras atividades do tempo integral?

## 8. Para o uso real depois da feira

1. Proteção de dados (LGPD)
   - O sistema guarda dados de menores, incluindo saúde e disciplina
   - Definir com a direção quem é responsável pelos dados e pelo sistema
   - Termo de ciência ou consentimento para os responsáveis
   - Definir por quanto tempo os registros são guardados
2. Infraestrutura
   - Trocar o plano gratuito por um plano pago (o banco gratuito expira em 30 dias)
   - Backup automático do banco
   - Domínio próprio, se a escola quiser
3. Segurança
   - Política de senhas e recuperação de senha
   - Registro de quem acessou e alterou cada ocorrência
4. Manutenção
   - Quem mantém o sistema depois que a turma se formar?
   - Quem atende dúvidas e problemas de acesso dos responsáveis?
5. Implantação
   - Carga inicial de turmas, alunos e responsáveis reais
   - Treinamento de professores, secretárias e coordenação
   - Começar com uma turma piloto antes de liberar para a escola toda