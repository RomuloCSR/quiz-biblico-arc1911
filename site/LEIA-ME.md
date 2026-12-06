# Site do Quiz Bíblico (www.biblialivre.app.br/quiz-biblico/)

Trazido para dentro deste repositório em 06/12/2026 (antes ficava na pasta separada `quiz-biblico-site`).

* `quiz-biblico/` - o site pronto. É só esta pasta que vai para o servidor (`public_html/quiz-biblico/`).
* `scripts/` - gerar, conferir, testar no Edge e fazer o zip.
* `assets/` - CSS e JavaScript próprios do site.
* `copiado/` - arquivos copiados de outro projeto (veja `copiado/ORIGEM.md`).

Como usar (no WSL, dentro desta pasta `site/`):

```
python3 -B scripts/gerar_site.py
python3 -B scripts/verificar_site.py            # confere tudo sem internet
python3 -B scripts/verificar_site.py --online   # também confere no ar as páginas da ARC-1911 e do bible-quiz
python3 -B scripts/fazer_zip.py                 # zip em _docs/
```

Teste no navegador (Windows, dentro desta pasta): `node scripts\teste_navegador.js`

O gerador lê as perguntas de `../perguntas/livros/` e a tela de `../app/ui/`. Resultados e capturas ficam em `_docs/`, que não vai para o git.
