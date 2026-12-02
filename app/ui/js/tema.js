/* Aplica o modo claro/escuro antes de desenhar a página (evita piscar).
   Ordem: ?tema=claro|escuro na URL (capturas) > escolha guardada > preferência do aparelho. */
(function () {
  "use strict";
  var modo = null;
  var m = /[?&]tema=(claro|escuro)/.exec(location.search);
  if (m) modo = m[1];
  if (!modo) {
    try { modo = window.localStorage.getItem("quiz-arc1911-tema"); } catch (e) { modo = null; }
  }
  if (modo !== "claro" && modo !== "escuro") {
    modo = (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) ? "escuro" : "claro";
  }
  document.documentElement.setAttribute("data-modo", modo);
  document.documentElement.className += " js";
})();
