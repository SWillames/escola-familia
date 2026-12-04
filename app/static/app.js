const estado = { tipos: [], alunoId: null };

const MOMENTOS = {
  ENTRADA: "Entrada",
  AULA: "Aula",
  INTERVALO: "Intervalo",
  ALMOCO: "Almoço",
  SAIDA: "Saída",
};

const telaEstreita = window.matchMedia("(max-width: 800px)");

const $ = (id) => document.getElementById(id);

async function api(caminho, opcoes = {}) {
  const resposta = await fetch(caminho, {
    headers: { "Content-Type": "application/json" },
    ...opcoes,
  });
  const corpo = await resposta.json();
  if (!resposta.ok) {
    throw new Error(mensagemDeErro(corpo));
  }
  return corpo;
}

function mensagemDeErro(corpo) {
  if (!corpo || !corpo.detail) return "Erro inesperado.";
  if (typeof corpo.detail === "string") return corpo.detail;
  return corpo.detail.map((erro) => erro.msg).join(" ");
}

function elemento(tag, texto, classe) {
  const el = document.createElement(tag);
  if (texto !== undefined) el.textContent = texto;
  if (classe) el.className = classe;
  return el;
}

function formatarDataHora(texto) {
  return new Date(texto).toLocaleString("pt-BR", { dateStyle: "short", timeStyle: "short" });
}

function formatarDia(texto) {
  return new Date(`${texto}T00:00:00`).toLocaleDateString("pt-BR");
}

function tipoSelecionado() {
  return estado.tipos.find((tipo) => tipo.id === Number($("tipo").value));
}

async function carregarTurmas() {
  const turmas = await api("/turmas");
  const select = $("turmas");
  const primeira = elemento("option", "Escolha a turma");
  primeira.value = "";
  select.replaceChildren(primeira);
  for (const turma of turmas) {
    const opcao = elemento("option", turma.nome);
    opcao.value = turma.id;
    select.append(opcao);
  }
}

async function carregarAlunos(turmaId) {
  const lista = $("alunos");
  lista.replaceChildren();
  if (!turmaId) return;
  const alunos = await api(`/turmas/${turmaId}/alunos`);
  for (const aluno of alunos) {
    const botao = elemento("button", aluno.nome);
    botao.type = "button";
    botao.addEventListener("click", () => abrirAluno(aluno, botao));
    const item = elemento("li");
    item.append(botao);
    lista.append(item);
  }
}

async function abrirAluno(aluno, botao) {
  estado.alunoId = aluno.id;
  document.querySelectorAll("#alunos button").forEach((b) => b.classList.remove("ativo"));
  botao.classList.add("ativo");
  $("aviso").hidden = true;
  $("conteudo-aluno").hidden = false;
  $("nome-aluno").textContent = `${aluno.nome} (matrícula ${aluno.matricula})`;
  $("erro").textContent = "";
  await carregarLinhaDoTempo();

  if (telaEstreita.matches) {
    $("conteudo-aluno").scrollIntoView({ behavior: "smooth" });
  }
}

function classeDoCartao(tipo) {
  if (tipo.categoria === "Destaque positivo") return "positivo";
  if (tipo.urgente) return "urgente";
  return "";
}

function montarComentarios(ocorrencia) {
  const area = elemento("div", undefined, "comentarios");

  for (const comentario of ocorrencia.comentarios) {
    const item = elemento("div", undefined, "comentario");
    item.append(
      elemento("p", `${comentario.autor} · ${formatarDataHora(comentario.data_hora)}`, "detalhes"),
    );
    item.append(elemento("p", comentario.texto));
    area.append(item);
  }

  const form = elemento("form", undefined, "form-comentario");
  const autor = elemento("input");
  autor.placeholder = "Seu nome (ex.: Mãe do Gabriel)";
  autor.required = true;
  autor.minLength = 3;
  autor.maxLength = 100;
  const texto = elemento("textarea");
  texto.placeholder = "Escreva um comentário para a escola";
  texto.rows = 2;
  texto.required = true;
  texto.maxLength = 1000;
  const botao = elemento("button", "Comentar");
  botao.type = "submit";
  const erro = elemento("p", "", "erro-comentario");
  form.append(autor, texto, botao, erro);

  form.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    erro.textContent = "";
    botao.disabled = true;
    try {
      await api(`/ocorrencias/${ocorrencia.id}/comentarios`, {
        method: "POST",
        body: JSON.stringify({ autor: autor.value.trim(), texto: texto.value.trim() }),
      });
      await carregarLinhaDoTempo();
    } catch (falha) {
      erro.textContent = falha.message;
      botao.disabled = false;
    }
  });

  form.hidden = true;
  const dica = elemento("p", "Toque na ocorrência para o responsável responder", "dica");
  area.append(dica, form);
  return area;
}

function alternarFormulario(evento, cartao) {
  if (evento.target.closest("form")) return;

  const form = cartao.querySelector(".form-comentario");
  const dica = cartao.querySelector(".dica");
  form.hidden = !form.hidden;
  dica.hidden = !form.hidden;
  cartao.classList.toggle("aberto", !form.hidden);

  if (!form.hidden) form.querySelector("input").focus();
}

async function carregarLinhaDoTempo() {
  const lista = $("linha-do-tempo");
  const ocorrencias = await api(`/alunos/${estado.alunoId}/ocorrencias`);
  lista.replaceChildren();

  if (ocorrencias.length === 0) {
    lista.append(elemento("li", "Nenhuma ocorrência registrada.", "vazio"));
    return;
  }

  for (const ocorrencia of ocorrencias) {
    const cartao = elemento("li", undefined, `cartao ${classeDoCartao(ocorrencia.tipo)}`);

    const titulo = elemento("strong", ocorrencia.tipo.nome);
    if (ocorrencia.tipo.urgente) titulo.append(elemento("span", "urgente", "selo"));
    cartao.append(titulo);

    let detalhes = `${formatarDataHora(ocorrencia.data_hora)} · ${MOMENTOS[ocorrencia.momento]}`;
    if (ocorrencia.disciplina) detalhes += ` · ${ocorrencia.disciplina}`;
    cartao.append(elemento("p", detalhes, "detalhes"));

    if (ocorrencia.data_inicio) {
      const periodo = `Período: ${formatarDia(ocorrencia.data_inicio)} a ${formatarDia(ocorrencia.data_fim)}`;
      cartao.append(elemento("p", periodo, "detalhes"));
    }

    cartao.append(elemento("p", ocorrencia.descricao));
    cartao.append(elemento("p", `Registrado por ${ocorrencia.registrado_por}`, "detalhes"));
    cartao.append(montarComentarios(ocorrencia));
    cartao.addEventListener("click", (evento) => alternarFormulario(evento, cartao));

    lista.append(cartao);
  }
}

async function carregarTipos() {
  estado.tipos = await api("/tipos-ocorrencia");
  const select = $("tipo");
  const grupos = new Map();

  for (const tipo of estado.tipos) {
    if (!grupos.has(tipo.categoria)) {
      const grupo = document.createElement("optgroup");
      grupo.label = tipo.categoria;
      grupos.set(tipo.categoria, grupo);
      select.append(grupo);
    }
    const opcao = elemento("option", tipo.nome);
    opcao.value = tipo.id;
    grupos.get(tipo.categoria).append(opcao);
  }

  atualizarCampos();
}

function atualizarCampos() {
  const tipo = tipoSelecionado();
  $("campos-periodo").hidden = !(tipo && tipo.exige_periodo);
  $("campo-disciplina").hidden = $("momento").value !== "AULA";
}

async function registrar(evento) {
  evento.preventDefault();
  $("erro").textContent = "";

  const tipo = tipoSelecionado();
  const momento = $("momento").value;
  const dados = {
    tipo_ocorrencia_id: tipo.id,
    momento,
    descricao: $("descricao").value.trim(),
    registrado_por: $("registrado-por").value.trim(),
    disciplina: momento === "AULA" ? $("disciplina").value.trim() || null : null,
    data_inicio: tipo.exige_periodo ? $("data-inicio").value || null : null,
    data_fim: tipo.exige_periodo ? $("data-fim").value || null : null,
  };

  const botao = evento.submitter;
  botao.disabled = true;
  try {
    await api(`/alunos/${estado.alunoId}/ocorrencias`, {
      method: "POST",
      body: JSON.stringify(dados),
    });
    $("descricao").value = "";
    await carregarLinhaDoTempo();
  } catch (erro) {
    $("erro").textContent = erro.message;
  } finally {
    botao.disabled = false;
  }
}

$("turmas").addEventListener("change", (evento) => carregarAlunos(evento.target.value));
$("tipo").addEventListener("change", atualizarCampos);
$("momento").addEventListener("change", atualizarCampos);
$("form-ocorrencia").addEventListener("submit", registrar);

Promise.all([carregarTurmas(), carregarTipos()]).catch((erro) => {
  $("aviso").textContent = `Não foi possível carregar os dados: ${erro.message}`;
});