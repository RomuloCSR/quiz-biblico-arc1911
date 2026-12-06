/* Quiz Bíblico (site) - aplica a cor e o modo antes de desenhar a página (evita piscar).
   Usa as mesmas chaves do site da Bíblia Almeida ARC-1911 (arc1911-cor, arc1911-modo):
   a cor escolhida num site vale no outro (mesmo domínio).
   Ordem: ?cor= e ?tema= na URL (só capturas) > escolha guardada > Padrão claro. */
(function () {
  "use strict";
  var CORES = ["padrao", "azul", "vinho", "verde"];
  function ler(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  var raiz = document.documentElement;
  var m = /[?&]tema=(claro|escuro)/.exec(location.search);
  var modo = m ? m[1] : ler("arc1911-modo");
  if (modo !== "claro" && modo !== "escuro") modo = "claro";
  var c = /[?&]cor=(padrao|azul|vinho|verde)/.exec(location.search);
  var cor = c ? c[1] : ler("arc1911-cor");
  if (CORES.indexOf(cor) < 0) cor = "padrao";
  raiz.setAttribute("data-modo", modo);
  raiz.setAttribute("data-cor", cor);
  raiz.className += " js";
})();
