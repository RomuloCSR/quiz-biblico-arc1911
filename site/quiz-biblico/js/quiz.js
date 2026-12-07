/* Quiz Bíblico (site /quiz-biblico/) - mesma lógica e visual da tela dos apps
   (Quiz-Biblia-ARC1911/app/ui/js/quiz.js), adaptada para várias páginas:
     index.html             Início, Por livro, Geral, AT e NT  (#livros, #quiz/geral, #quiz/at, #quiz/nt)
     <livro>/quiz-de-*.html o quiz daquele livro                (#quiz)
     sobre.html             só cor, modo e "Indicar o app" (sem perguntas)
   "/novo" no fim da rota (#quiz/at/novo) = desafio aceito: recomeça se o modo já acabou.
   Dados: dados/livros.js (lista dos livros) e dados/todas.js ou dados/livro-NN.js (perguntas).
   Progresso no localStorage (as mesmas chaves para todas as páginas do site).
   Parâmetros só para capturas e testes (com eles nada é salvo):
     ?q=JHN-002  ?resp=certa|errada  ?dica=1  ?fim=N  ?indicar=1  ?tema=  ?cor= */
(function () {
  "use strict";

  var Q = window.QUIZ || { livros: [], p: {} };
  var S = window.QuizSorteio;
  var LETRAS = ["A", "B", "C"];
  var CHAVE = "quiz-arc1911-progresso-v1";
  var CHAVE_FEITOS = "quiz-arc1911-feitos-v1";
  var CHAVE_MODO = "arc1911-modo";
  var CHAVE_COR = "arc1911-cor";
  var ARC = "https://www.biblialivre.app.br/biblia-almeida-arc-1911/";
  var SITE = "https://www.biblialivre.app.br/quiz-biblico/";
  var BAIXAR = {
    android: "https://github.com/RomuloCSR/quiz-biblico-celular-android-apk/releases/latest/download/QuizBiblico.apk",
    windows: "https://github.com/RomuloCSR/quiz-biblico-windows-app/releases/latest/download/QuizBiblico-Windows.zip",
    linux: "https://github.com/RomuloCSR/quiz-biblico-aplicativo-linux/releases/latest/download/QuizBiblico-Linux.tar.gz"
  };
  var LIVRO = parseInt(document.body.getAttribute("data-livro") || "0", 10); /* 0 = não é página de livro */
  var PRE = LIVRO ? "../" : "";

  function $(id) { return document.getElementById(id); }
  function milhar(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function plural(n, um, varios) { return milhar(n) + " " + (n === 1 ? um : varios); }

  /* Foco visível só para quem usa teclado (igual aos apps). */
  var raiz = document.documentElement;
  function marcarToque() { raiz.classList.add("toque"); }
  document.addEventListener("pointerdown", marcarToque, true);
  document.addEventListener("touchstart", marcarToque, true);
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Tab" || ev.key.indexOf("Arrow") === 0 || ev.key === "Enter" || ev.key === " ") raiz.classList.remove("toque");
  }, true);

  /* ---------- Parâmetros de captura ---------- */
  var params = {};
  location.search.replace(/^\?/, "").split("&").forEach(function (par) {
    if (!par) return;
    var kv = par.split("=");
    params[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || "");
  });
  var demo = !!(params.q || params.resp || params.dica || params.tema || params.cor || params.fim || params.indicar);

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

  /* ---------- Modo claro/escuro e cor (todas as páginas) ---------- */
  var LUA = '<svg class="simbolo" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.6 14.9A8.8 8.8 0 0 1 9.1 3.4a9 9 0 1 0 11.5 11.5Z"/></svg>';
  var SOL = '<svg class="simbolo" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.6" fill="currentColor"/>' +
    '<path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" d="M12 1.8v2.6M12 19.6v2.6M1.8 12h2.6M19.6 12h2.6M4.8 4.8l1.8 1.8M17.4 17.4l1.8 1.8M4.8 19.2l1.8-1.8M17.4 6.6l1.8-1.8"/></svg>';
  function rotuloTema() {
    var escuro = raiz.getAttribute("data-modo") === "escuro";
    var b = $("btnTema");
    b.innerHTML = escuro ? SOL : LUA;
    b.setAttribute("aria-label", escuro ? "Modo claro" : "Modo escuro");
  }
  $("btnTema").addEventListener("click", function () {
    var novo = raiz.getAttribute("data-modo") === "escuro" ? "claro" : "escuro";
    raiz.setAttribute("data-modo", novo);
    armazem.gravar(CHAVE_MODO, novo);
    rotuloTema();
  });
  rotuloTema();

  var CORES = ["padrao", "azul", "vinho", "verde"];
  var NOMES_COR = { padrao: "Padrão", azul: "Azul", vinho: "Vinho", verde: "Verde" };
  function rotuloCor() {
    var cor = raiz.getAttribute("data-cor") || "padrao";
    $("btnCor").setAttribute("aria-label", "Trocar a cor (agora: " + NOMES_COR[cor] + ")");
  }
  $("btnCor").addEventListener("click", function () {
    var atual = raiz.getAttribute("data-cor");
    var nova = CORES[(CORES.indexOf(atual) + 1) % CORES.length];
    raiz.setAttribute("data-cor", nova);
    armazem.gravar(CHAVE_COR, nova);
    rotuloCor();
  });
  rotuloCor();

  /* ---------- Indicar o app ----------
     Celular com navigator.share: compartilhar do sistema (WhatsApp, Telegram, e-mail).
     PC: copia o texto e avisa "Copiado". */
  function textoIndicar() {
    return "Quiz Bíblico - Passatempo Bíblico\n" +
      "Sabedoria e Conhecimento com " + milhar(Q.total || 0) + " perguntas dos 66 livros.\n" +
      "Base: Bíblia Almeida ARC-1911, versão com atualização ortográfica e gramatical 11/2026.\n\n" +
      "Jogue no site: " + SITE + "\n\n" +
      "Baixe grátis (sem anúncios, funciona sem internet):\n" +
      "Android: " + BAIXAR.android + "\n" +
      "Windows: " + BAIXAR.windows + "\n" +
      "Linux: " + BAIXAR.linux + "\n" +
      "No Android, baixe o arquivo .apk e toque nele para instalar.\n\n" +
      "Doação espontânea para a obra via PIX: 21980934118";
  }
  var tempoAviso = null;
  function avisar(msg) {
    var a = $("aviso-copiado");
    a.textContent = msg;
    a.hidden = false;
    clearTimeout(tempoAviso);
    tempoAviso = setTimeout(function () { a.hidden = true; }, 2600);
  }
  function copiarTexto(t) {
    var ok = "Copiado! Cole no WhatsApp, e-mail ou onde quiser.";
    function reserva() {
      var area = document.createElement("textarea");
      area.value = t;
      area.setAttribute("readonly", "");
      area.style.position = "fixed"; area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      var deu = false;
      try { deu = document.execCommand("copy"); } catch (e) { deu = false; }
      document.body.removeChild(area);
      avisar(deu ? ok : "Não deu para copiar.");
    }
    if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {
      navigator.clipboard.writeText(t).then(function () { avisar(ok); }, reserva);
    } else {
      reserva();
    }
  }
  function indicar() {
    var t = textoIndicar();
    if (navigator.share && /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent)) {
      navigator.share({ title: "Quiz Bíblico", text: t }).catch(function () { /* cancelado */ });
      return;
    }
    copiarTexto(t);
  }
  window.QuizIndicarTexto = textoIndicar;
  Array.prototype.forEach.call(document.querySelectorAll(".js-indicar"), function (b) {
    b.addEventListener("click", indicar);
  });
  if (params.indicar) avisar("Copiado! Cole no WhatsApp, e-mail ou onde quiser.");

  /* Página sem quiz (Sobre): para aqui. */
  if (!$("telaQuiz")) return;

  /* ---------- Dados ---------- */
  var porId = {};
  var livroDe = {};
  var porNome = {};
  var modos = {};
  var completo = Q.livros.every(function (l) { return !!Q.p[l.n]; }); /* index: todas as perguntas */
  if (completo) { modos.geral = []; modos.at = []; modos.nt = []; }
  Q.livros.forEach(function (l) {
    porNome[l.nome] = l;
    var lista = Q.p[l.n];
    if (!lista) return;
    modos["livro-" + l.n] = [];
    lista.forEach(function (q) {
      porId[q.id] = q;
      livroDe[q.id] = l;
      modos["livro-" + l.n].push(q.id);
      if (completo) {
        modos.geral.push(q.id);
        modos[l.t === "AT" ? "at" : "nt"].push(q.id);
      }
    });
  });
  function livroNum(n) { return Q.livros[n - 1]; }
  function qtd(m) {
    if (modos[m]) return modos[m].length;
    if (m === "geral") return Q.total;
    var t = m === "at" ? "AT" : "NT";
    return Q.livros.reduce(function (s, l) { return s + (l.t === t ? l.q : 0); }, 0);
  }

  /* A resposta certa vem codificada no arquivo de dados (não fica escrita em texto).
     shortcut: só esconde da leitura comum do arquivo, não de quem decodifica o JS; basta para um passatempo. */
  function indiceCerto(q) {
    var s = 0;
    for (var i = 0; i < q.id.length; i++) s += q.id.charCodeAt(i);
    return (q.c - (s % 3) + 3) % 3;
  }

  /* Link para ler o capítulo no site da Bíblia ARC-1911: "João 3:16" -> joao/joao3.html */
  function linkArc(ref) {
    var m = /^(.+) (\d+):/.exec(ref || "");
    var l = m && porNome[m[1]];
    if (!l) return null;
    return { url: ARC + l.s + "/" + l.s + m[2] + ".html", texto: m[1] + " " + m[2] };
  }
  function mostrarArc(el, ref) {
    var a = linkArc(ref);
    if (!a) { el.hidden = true; return; }
    el.href = a.url;
    el.textContent = "\uD83D\uDCD6 Ler " + a.texto + " na Bíblia ARC-1911 \u2197";
    el.hidden = false;
  }

  function nomeModo(m) {
    if (m === "geral") return "Geral";
    if (m === "at") return "Antigo Testamento";
    if (m === "nt") return "Novo Testamento";
    var l = livroNum(parseInt(m.slice(6), 10));
    return l ? l.nome : "";
  }

  /* ---------- Progresso e livros terminados ---------- */
  var progresso = {};
  try { progresso = JSON.parse(armazem.ler(CHAVE) || "{}") || {}; } catch (e) { progresso = {}; }
  function salvar() { armazem.gravar(CHAVE, JSON.stringify(progresso)); }
  var feitos = {};
  try { feitos = JSON.parse(armazem.ler(CHAVE_FEITOS) || "{}") || {}; } catch (e) { feitos = {}; }
  function salvarFeitos() { armazem.gravar(CHAVE_FEITOS, JSON.stringify(feitos)); }

  /* Marca discreta nos livros já terminados (lista Por livro do index): "✓ 6/6". */
  function marcarFeitos() {
    Array.prototype.forEach.call(document.querySelectorAll(".livro-feito[data-num]"), function (el) {
      var l = livroNum(parseInt(el.getAttribute("data-num"), 10));
      var melhor = feitos[l.n];
      if (melhor === undefined) { el.hidden = true; return; }
      el.textContent = "✓ " + melhor + "/" + l.q;
      el.setAttribute("aria-label", "terminado, melhor placar " + melhor + " de " + l.q);
      el.hidden = false;
    });
  }
  marcarFeitos();

  /* ---------- Próximo desafio (sempre maior), igual aos apps ----------
     Depois de um livro: outro livro de 30 perguntas do mesmo Testamento, ainda não terminado.
     Se não houver: o Testamento inteiro. Depois de AT ou NT: o Geral. Depois do Geral: de novo. */
  function hrefLivro(l) { return PRE + l.s + "/quiz-de-" + l.s + ".html#quiz/novo"; }
  function sugerirDesafio(m) {
    if (m === "geral") {
      return { texto: "Parabéns! Você respondeu a Bíblia toda. Que tal ir mais longe e acertar ainda mais?", botao: "Jogar o Geral de novo ›", modo: "geral" };
    }
    if (m === "at" || m === "nt") {
      return { texto: "Próximo desafio: que tal o Geral, com " + milhar(qtd("geral")) + " perguntas da Bíblia toda?", botao: "Aceitar o desafio ›", modo: "geral" };
    }
    var atual = livroNum(parseInt(m.slice(6), 10));
    var opcoes = Q.livros.filter(function (b) {
      return b.n !== atual.n && b.t === atual.t && b.q === 30 && feitos[b.n] === undefined;
    });
    if (opcoes.length) {
      var b = opcoes[Math.floor(Math.random() * opcoes.length)];
      return { texto: "Próximo desafio: que tal " + b.nome + ", com " + b.q + " perguntas?", botao: "Aceitar o desafio ›", modo: "livro-" + b.n, href: hrefLivro(b) };
    }
    var t = atual.t === "AT" ? "at" : "nt";
    return { texto: "Próximo desafio: que tal o " + nomeModo(t) + " inteiro, com " + milhar(qtd(t)) + " perguntas?", botao: "Aceitar o desafio ›", modo: t, href: PRE + "index.html#quiz/" + t + "/novo" };
  }
  window.QuizTeste = { sugerir: sugerirDesafio, feitos: feitos, certo: function (id) { return porId[id] ? indiceCerto(porId[id]) : -1; },
    atual: function () { return perguntaAtual ? perguntaAtual.id : null; } };

  /* ---------- Telas ---------- */
  var telas = ["telaInicio", "telaLivros", "telaQuiz", "telaFim"].filter(function (t) { return !!$(t); });
  function mostrar(id) {
    telas.forEach(function (t) { $(t).hidden = (t !== id); });
    if (id !== "telaQuiz") $("barraProxima").hidden = true;
    window.scrollTo(0, 0);
  }

  /* ---------- Números dos versículos (igual aos apps) ---------- */
  function numerosDaRef(ref) {
    var m = /:([\d,\s\-–]+)\s*$/.exec(ref || "");
    if (!m) return [];
    var lista = [];
    m[1].split(",").forEach(function (parte) {
      var ab = parte.split(/[-–]/);
      var a = parseInt(ab[0], 10), b = parseInt(ab[ab.length - 1], 10);
      if (isNaN(a)) return;
      if (isNaN(b) || b < a || b - a > 60) b = a;
      for (var n = a; n <= b; n++) lista.push(n);
    });
    return lista;
  }
  function montarVersos(el, texto, ref) {
    el.innerHTML = "";
    var nums = numerosDaRef(ref);
    if (nums.length < 2) { el.textContent = texto; return; }
    var pos = 0, partes = [];
    nums.forEach(function (n) {
      var re = new RegExp("(^|\\s)(" + n + ")\\s", "g");
      re.lastIndex = pos;
      var achou = re.exec(texto);
      if (!achou) return;
      var ini = achou.index + achou[1].length;
      partes.push({ ini: ini, fim: re.lastIndex, n: n });
      pos = re.lastIndex;
    });
    if (partes.length < 2) { el.textContent = texto; return; }
    var cursor = 0;
    partes.forEach(function (p) {
      if (p.ini > cursor) el.appendChild(document.createTextNode(texto.slice(cursor, p.ini)));
      var sup = document.createElement("sup");
      sup.className = "vn";
      sup.textContent = String(p.n);
      el.appendChild(sup);
      cursor = p.fim;
    });
    el.appendChild(document.createTextNode(texto.slice(cursor)));
  }

  /* ---------- Quiz ---------- */
  var modoAtual = null;
  var sorteio = null;
  var perguntaAtual = null;
  var respondida = false;
  var desafio = null;

  function abrirModo(m, recomecar) {
    if (!modos[m]) { location.hash = ""; return; }
    modoAtual = m;
    sorteio = new S.Sorteio(modos[m], progresso[m]);
    if (params.fim) {
      /* só capturas: finge que a volta acabou com esse número de acertos */
      sorteio.estado.pos = sorteio.estado.ordem.length;
      sorteio.estado.aberta = false;
      sorteio.estado.acertos = Math.min(parseInt(params.fim, 10) || 0, sorteio.estado.ordem.length);
    }
    if (sorteio.acabou() && !params.q) {
      if (!recomecar) { mostrarFim(); return; }
      sorteio.proximo(); /* desafio aceito num modo já terminado: começa de novo */
      sorteio.estado.aberta = false;
      sorteio.estado.pos = 0;
    }
    mostrar("telaQuiz");
    var id = (sorteio.estado.aberta && sorteio.atual()) ? sorteio.atual() : sorteio.proximo();
    if (params.q && porId[params.q]) id = params.q;
    guardar();
    desenharPergunta(id);
    if (params.resp) {
      var certa = indiceCerto(porId[id]);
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
    $("pergunta").textContent = q.p;

    var caixa = $("opcoes");
    caixa.innerHTML = "";
    S.embaralhar([0, 1, 2]).forEach(function (original, pos) {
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
      texto.textContent = q.o[original];
      var marca = document.createElement("span");
      marca.className = "marca-resp";
      marca.setAttribute("aria-hidden", "true");
      b.setAttribute("aria-label", LETRAS[pos] + ": " + q.o[original]);
      b.appendChild(letra);
      b.appendChild(texto);
      b.appendChild(marca);
      b.addEventListener("click", function () { responder(b, true); });
      caixa.appendChild(b);
    });

    $("textoDica").textContent = q.d;
    $("btnDica").hidden = false;
    $("btnDica").setAttribute("aria-expanded", "false");
    $("caixaDica").hidden = true;
    $("dicaRef").textContent = q.v;
    montarVersos($("dicaTexto"), q.t, q.v);
    mostrarArc($("dicaArc"), q.v);
    $("resultado").hidden = true;
    $("barraProxima").hidden = true;
  }

  function atualizarPlacar() {
    $("placar").textContent = "Acertos: " + milhar(sorteio.estado.acertos) + " de " + milhar(sorteio.respondidas());
  }

  /* ---------- Placar final ---------- */
  function mostrarFim() {
    var e = sorteio.estado;
    var nome = nomeModo(modoAtual);
    var livro = modoAtual.indexOf("livro-") === 0;
    mostrar("telaFim");
    $("fimModo").textContent = nome;
    $("fimAcertos").textContent = milhar(e.acertos);
    $("fimTotal").textContent = milhar(e.ordem.length);
    $("fimFrase").textContent = nome + ": você acertou " + milhar(e.acertos) + " de " + milhar(e.ordem.length) + ".";
    var parte = e.ordem.length ? e.acertos / e.ordem.length : 0;
    $("fimMsg").textContent = parte >= 0.9 ? "Excelente! Continue lendo a Bíblia." :
      parte >= 0.6 ? "Muito bem! A leitura faz crescer no conhecimento." :
      "Bom começo! Leia os versículos das dicas e jogue de novo.";
    var outro = $("btnOutro");
    if (livro) { outro.textContent = "Escolher outro livro"; outro.href = PRE + "index.html#livros"; }
    else { outro.textContent = "Voltar ao início"; outro.href = "#inicio"; }
    if (livro) {
      var num = modoAtual.slice(6);
      if (feitos[num] === undefined || e.acertos > feitos[num]) feitos[num] = e.acertos;
      salvarFeitos();
      marcarFeitos();
    }
    desafio = sugerirDesafio(modoAtual);
    $("fimDesafio").textContent = desafio.texto;
    $("btnDesafio").textContent = desafio.botao;
    $("btnDeNovo").hidden = (desafio.modo === modoAtual);
    $("fimTitulo").focus();
  }

  $("btnDesafio").addEventListener("click", function () {
    if (!desafio) return;
    if (desafio.modo === modoAtual) { $("btnDeNovo").click(); return; }
    if (desafio.href) { location.href = desafio.href; return; }
    location.hash = "#quiz/" + desafio.modo + "/novo";
  });

  $("btnDeNovo").addEventListener("click", function () {
    params.q = params.resp = params.dica = params.fim = "";
    var id = sorteio.proximo(); /* a volta acabou: embaralha de novo e zera o placar */
    guardar();
    mostrar("telaQuiz");
    desenharPergunta(id);
    $("pergunta").focus();
  });

  function alternarDica() {
    var cx = $("caixaDica");
    cx.hidden = !cx.hidden;
    $("btnDica").setAttribute("aria-expanded", cx.hidden ? "false" : "true");
  }

  function responder(botao, focar) {
    if (respondida) return;
    respondida = true;
    var q = perguntaAtual;
    var certa = indiceCerto(q);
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
    sorteio.estado.aberta = false;
    if (acertou) sorteio.estado.acertos += 1;
    atualizarPlacar();
    guardar();

    var v = $("veredito");
    v.className = "veredito " + (acertou ? "ok" : "erro");
    v.textContent = acertou ? "✓ Muito bem! Resposta certa." : "✗ Não foi dessa vez. A resposta certa é a letra " + letraCerta + ".";
    $("respRef").textContent = "\uD83D\uDCD6 " + q.v;
    montarVersos($("respTexto"), q.t, q.v);
    mostrarArc($("respArc"), q.v);
    $("respAprendizado").textContent = q.a;
    $("btnDica").hidden = true;
    $("caixaDica").hidden = true;
    $("resultado").hidden = false;
    $("btnProxima").innerHTML = sorteio.acabou() ? "Ver resultado &#8250;" : "Próxima pergunta &#8250;";
    $("barraProxima").hidden = false;
    if (focar) v.focus({ preventScroll: true });
  }

  $("btnDica").addEventListener("click", alternarDica);
  $("btnProxima").addEventListener("click", function () {
    params.q = params.resp = params.dica = "";
    if (sorteio.acabou()) { mostrarFim(); return; }
    var id = sorteio.proximo();
    guardar();
    desenharPergunta(id);
    window.scrollTo(0, 0);
    $("pergunta").focus();
  });

  /* ---------- Rotas ---------- */
  function rota() {
    var h = location.hash.replace(/^#/, "");
    var partes = h.split("/");
    var novo = partes[partes.length - 1] === "novo";
    if (novo && history.replaceState) {
      /* o "/novo" vale uma vez: ao recarregar a página o quiz continua de onde parou */
      history.replaceState(null, "", location.pathname + location.search + "#" + partes.slice(0, -1).join("/"));
    }
    if (h === "livros" && $("telaLivros")) { modoAtual = null; marcarFeitos(); mostrar("telaLivros"); return; }
    if (partes[0] === "quiz") {
      if (LIVRO) { abrirModo("livro-" + LIVRO, novo); return; }
      if (partes[1]) { abrirModo(partes[1], novo); return; }
    }
    modoAtual = null;
    mostrar("telaInicio");
  }
  window.addEventListener("hashchange", rota);
  rota();
})();
