/* Quiz Bíblico ARC-1911 - tela única (Início, Por livro, Pergunta e Resposta).
   Rotas pelo endereço (#inicio, #livros, #quiz/geral, #quiz/at, #quiz/nt, #quiz/livro-40),
   para o botão Voltar do celular funcionar dentro do WebView.
   Progresso guardado no localStorage; se não existir, fica só na memória.
   Parâmetros só para capturas e testes (não usados pelos apps):
     ?q=MAT-002   mostra essa pergunta    ?resp=certa|errada   já responde
     ?dica=1      abre a dica             ?tema=claro|escuro   (ver tema.js)
   Com qualquer um deles, nada é salvo. */
(function () {
  "use strict";

  var D = window.QUIZ_DADOS;
  var S = window.QuizSorteio;
  var LETRAS = ["A", "B", "C"];
  var CHAVE = "quiz-arc1911-progresso-v1";
  var CHAVE_TEMA = "quiz-arc1911-tema";
  var CHAVE_COR = "quiz-arc1911-cor";

  function $(id) { return document.getElementById(id); }

  /* ---------- Parâmetros de captura ---------- */
  var params = {};
  location.search.replace(/^\?/, "").split("&").forEach(function (par) {
    if (!par) return;
    var kv = par.split("=");
    params[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || "");
  });
  var demo = !!(params.q || params.resp || params.dica || params.tema || params.cor || params.sobre);

  /* ---------- Armazenamento (com reserva em memória) ---------- */
  var memoria = {};
  var armazem = {
    ler: function (k) {
      if (demo) return memoria[k] || null;
      try { return window.localStorage.getItem(k); } catch (e) { return memoria[k] || null; }
    },
    gravar: function (k, v) {
      memoria[k] = v;
      if (demo) return;
      try { window.localStorage.setItem(k, v); } catch (e) { /* sem localStorage: fica na memória */ }
    }
  };

  /* ---------- Dados ---------- */
  var porId = {};
  var livroDe = {};
  var modos = { geral: [], at: [], nt: [] };
  D.livros.forEach(function (l) {
    modos["livro-" + l.num] = [];
    l.perguntas.forEach(function (q) {
      porId[q.id] = q;
      livroDe[q.id] = l;
      modos.geral.push(q.id);
      modos[l.testamento === "AT" ? "at" : "nt"].push(q.id);
      modos["livro-" + l.num].push(q.id);
    });
  });

  function milhar(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function plural(n, um, varios) { return milhar(n) + " " + (n === 1 ? um : varios); }

  function nomeModo(m) {
    if (m === "geral") return "Geral";
    if (m === "at") return "Antigo Testamento";
    if (m === "nt") return "Novo Testamento";
    var l = D.livros[parseInt(m.slice(6), 10) - 1];
    return l ? l.nome : "";
  }

  /* ---------- Progresso ---------- */
  var progresso = {};
  try { progresso = JSON.parse(armazem.ler(CHAVE) || "{}") || {}; } catch (e) { progresso = {}; }
  function salvar() { armazem.gravar(CHAVE, JSON.stringify(progresso)); }

  /* ---------- Início e lista de livros ---------- */
  $("subGeral").textContent = "Bíblia toda · " + plural(modos.geral.length, "pergunta", "perguntas");
  $("subAT").textContent = "Gênesis a Malaquias · " + plural(modos.at.length, "pergunta", "perguntas");
  $("subNT").textContent = "Mateus a Apocalipse · " + plural(modos.nt.length, "pergunta", "perguntas");
  $("sobreTotal").textContent = milhar(D.total) + " perguntas dos 66 livros, com dica e versículo.";

  $("qtdAT").textContent = "39 livros";
  $("qtdNT").textContent = "27 livros";
  D.livros.forEach(function (l) {
    var a = document.createElement("a");
    a.className = "livro";
    a.href = "#quiz/livro-" + l.num;
    var n = document.createElement("span");
    n.className = "livro-nome";
    n.textContent = l.nome;
    var c = document.createElement("span");
    c.className = "livro-qtd";
    c.textContent = plural(l.perguntas.length, "pergunta", "perguntas");
    a.appendChild(n);
    a.appendChild(c);
    $(l.testamento === "AT" ? "livrosAT" : "livrosNT").appendChild(a);
  });

  /* ---------- Telas ---------- */
  var telas = ["telaInicio", "telaLivros", "telaQuiz"];
  function mostrar(id, onde) {
    telas.forEach(function (t) { $(t).hidden = (t !== id); });
    $("onde").textContent = onde;
    window.scrollTo(0, 0);
  }

  /* ---------- Quiz ---------- */
  var modoAtual = null;
  var sorteio = null;
  var rodada = { acertos: 0, respondidas: 0 };
  var perguntaAtual = null;
  var respondida = false;

  function abrirModo(m) {
    if (!modos[m]) { location.hash = "#inicio"; return; }
    if (m !== modoAtual) rodada = { acertos: 0, respondidas: 0 };
    modoAtual = m;
    sorteio = new S.Sorteio(modos[m], progresso[m]);
    mostrar("telaQuiz", "Sabedoria e Conhecimento");
    var id;
    if (sorteio.estado.aberta && sorteio.atual()) {
      id = sorteio.atual();
    } else {
      id = sorteio.proximo();
    }
    if (params.q && porId[params.q]) id = params.q;
    guardar();
    desenharPergunta(id);
    if (params.resp) {
      var certa = LETRAS.indexOf(porId[id].correta);
      var escolha = params.resp === "certa" ? certa : (certa + 1) % 3;
      var botoes = $("opcoes").children;
      for (var i = 0; i < botoes.length; i++) {
        if (parseInt(botoes[i].getAttribute("data-original"), 10) === escolha) { responder(botoes[i], false); break; }
      }
    } else if (params.dica) {
      alternarDica();
    }
  }

  function guardar() { progresso[modoAtual] = sorteio.estado; salvar(); }

  function desenharPergunta(id) {
    var q = porId[id];
    var l = livroDe[id];
    perguntaAtual = q;
    respondida = false;
    var e = sorteio.estado;
    $("indicador").textContent = nomeModo(modoAtual) + " · " + milhar(e.pos) + " de " + milhar(e.ordem.length);
    atualizarPlacar();
    var aviso = $("aviso");
    if (sorteio.recomecou) {
      aviso.textContent = "Você já viu todas as " + milhar(e.ordem.length) + " perguntas deste modo. Elas foram embaralhadas de novo.";
      aviso.hidden = false;
    } else {
      aviso.hidden = true;
    }
    var lp = $("livroDaPergunta");
    if (modoAtual.indexOf("livro-") === 0) { lp.hidden = true; } else { lp.textContent = "Livro: " + l.nome; lp.hidden = false; }
    $("pergunta").textContent = q.pergunta;

    var caixa = $("opcoes");
    caixa.innerHTML = "";
    var ordem = S.embaralhar([0, 1, 2]);
    ordem.forEach(function (original, pos) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "opcao";
      b.setAttribute("data-original", String(original));
      var letra = document.createElement("span");
      letra.className = "letra";
      letra.setAttribute("aria-hidden", "true");
      letra.textContent = LETRAS[pos];
      var texto = document.createElement("span");
      texto.className = "opcao-texto";
      texto.textContent = q.opcoes[original];
      var marca = document.createElement("span");
      marca.className = "marca-resp";
      marca.setAttribute("aria-hidden", "true");
      b.setAttribute("aria-label", LETRAS[pos] + ": " + q.opcoes[original]);
      b.appendChild(letra);
      b.appendChild(texto);
      b.appendChild(marca);
      b.addEventListener("click", function () { responder(b, true); });
      caixa.appendChild(b);
    });

    $("textoDica").textContent = q.dica;
    $("btnDica").hidden = false;
    $("btnDica").setAttribute("aria-expanded", "false");
    $("caixaDica").hidden = true;
    $("dicaRef").textContent = q.versiculo;
    $("dicaTexto").textContent = q.texto;
    $("resultado").hidden = true;
  }

  function atualizarPlacar() {
    $("placar").textContent = "Acertos: " + rodada.acertos + " de " + rodada.respondidas;
  }

  function alternarDica() {
    var cx = $("caixaDica");
    cx.hidden = !cx.hidden;
    $("btnDica").setAttribute("aria-expanded", cx.hidden ? "false" : "true");
  }

  function responder(botao, focar) {
    if (respondida) return;
    respondida = true;
    var q = perguntaAtual;
    var certa = LETRAS.indexOf(q.correta);
    var escolha = parseInt(botao.getAttribute("data-original"), 10);
    var acertou = escolha === certa;
    var letraCerta = "";
    var botoes = $("opcoes").children;
    for (var i = 0; i < botoes.length; i++) {
      var b = botoes[i];
      var orig = parseInt(b.getAttribute("data-original"), 10);
      b.disabled = true;
      if (orig === certa) {
        b.className += " certa";
        b.lastChild.textContent = "✓";
        letraCerta = LETRAS[i];
      } else if (b === botao) {
        b.className += " errada";
        b.lastChild.textContent = "✗";
      }
    }
    rodada.respondidas += 1;
    if (acertou) rodada.acertos += 1;
    atualizarPlacar();
    sorteio.estado.aberta = false;
    guardar();

    var v = $("veredito");
    v.className = "veredito " + (acertou ? "ok" : "erro");
    v.textContent = acertou ? "✓ Muito bem! Resposta certa." : "✗ Não foi dessa vez. A resposta certa é a letra " + letraCerta + ".";
    $("respRef").textContent = "\uD83D\uDCD6 " + q.versiculo;
    $("respTexto").textContent = q.texto;
    $("respAprendizado").textContent = q.aprendizado;
    $("btnDica").hidden = true;
    $("caixaDica").hidden = true;
    $("resultado").hidden = false;
    if (focar) v.focus();
  }

  $("btnDica").addEventListener("click", alternarDica);
  $("btnProxima").addEventListener("click", function () {
    params.q = params.resp = params.dica = "";
    var id = sorteio.proximo();
    guardar();
    desenharPergunta(id);
    window.scrollTo(0, 0);
    $("pergunta").focus();
  });

  /* ---------- Rotas ---------- */
  function rota() {
    var h = location.hash.replace(/^#/, "");
    if (h === "livros") { modoAtual = null; mostrar("telaLivros", "Sabedoria e Conhecimento"); return; }
    if (h.indexOf("quiz/") === 0) { abrirModo(h.slice(5)); return; }
    modoAtual = null;
    mostrar("telaInicio", "Sabedoria e Conhecimento");
  }
  window.addEventListener("hashchange", rota);

  /* Botão Voltar do Android (o app chama QuizVoltar()): fecha o Sobre; da pergunta de um livro
     volta à lista de livros; das outras telas volta ao Início; no Início devolve "sair". */
  window.QuizVoltar = function () {
    if (!$("sobre").hidden) { fecharSobre(); return "ok"; }
    var h = location.hash.replace(/^#/, "");
    if (h === "" || h === "inicio") return "sair";
    var destino = h.indexOf("quiz/livro-") === 0 ? "#livros" : "#inicio";
    location.replace(location.href.split("#")[0] + destino);
    return "ok";
  };
  $("btnInicio").addEventListener("click", function () {
    if (location.hash && location.hash !== "#inicio") location.hash = "#inicio"; else rota();
  });

  /* ---------- Modo claro/escuro ---------- */
  function rotuloTema() {
    var escuro = document.documentElement.getAttribute("data-modo") === "escuro";
    var b = $("btnTema");
    b.innerHTML = escuro ? "&#9728;" : "&#9789;";
    b.setAttribute("aria-label", escuro ? "Modo claro" : "Modo escuro");
  }
  $("btnTema").addEventListener("click", function () {
    var novo = document.documentElement.getAttribute("data-modo") === "escuro" ? "claro" : "escuro";
    document.documentElement.setAttribute("data-modo", novo);
    armazem.gravar(CHAVE_TEMA, novo);
    rotuloTema();
  });
  rotuloTema();

  /* ---------- Cor (Padrão, Azul, Vinho, Verde), como no site da ARC-1911 ---------- */
  var CORES = ["padrao", "azul", "vinho", "verde"];
  var NOMES_COR = { padrao: "Padrão", azul: "Azul", vinho: "Vinho", verde: "Verde" };
  function rotuloCor() {
    var cor = document.documentElement.getAttribute("data-cor") || "padrao";
    $("btnCor").setAttribute("aria-label", "Trocar a cor (agora: " + NOMES_COR[cor] + ")");
  }
  $("btnCor").addEventListener("click", function () {
    var atual = document.documentElement.getAttribute("data-cor");
    var nova = CORES[(CORES.indexOf(atual) + 1) % CORES.length];
    document.documentElement.setAttribute("data-cor", nova);
    armazem.gravar(CHAVE_COR, nova);
    rotuloCor();
  });
  rotuloCor();

  /* ---------- Sobre ---------- */
  var antesDoSobre = null;
  function abrirSobre() {
    antesDoSobre = document.activeElement;
    $("sobre").hidden = false;
    $("btnFecharSobre").focus();
  }
  function fecharSobre() {
    $("sobre").hidden = true;
    if (antesDoSobre && antesDoSobre.focus) antesDoSobre.focus();
  }
  $("btnSobre").addEventListener("click", abrirSobre);
  $("btnFecharSobre").addEventListener("click", fecharSobre);
  $("sobre").addEventListener("click", function (ev) { if (ev.target === $("sobre")) fecharSobre(); });
  document.addEventListener("keydown", function (ev) {
    if ((ev.key === "Escape" || ev.key === "Esc") && !$("sobre").hidden) fecharSobre();
  });
  if (params.sobre) abrirSobre();

  rota();
})();
