# Texto usado pelas perguntas

Copiado para dentro deste repositório em 06/12/2026, para o projeto não depender de outra pasta.

* `biblia-arc1911/` - Bíblia Almeida ARC-1911 versão 11/2026 (domínio público, com atualização ortográfica e gramatical),
  um arquivo por livro (`NN-XXX.txt`, linhas `Livro C:V texto`). Veio da pasta `Biblia-ARC1911-atualizada-txt`
  (kernel de 01/12/2026). O `scripts/arc1911.py` lê daqui o versículo de cada pergunta.
  Conferido em 06/12/2026: o texto das 1.338 perguntas é igual a este texto.
* `historias-biblicas/` - histórias de cada livro (linhas com ⭐ e avisos), usadas para escolher as perguntas.
  Veio da pasta `Histórias-Bíblicas-txt`.

Se o texto da ARC-1911 for atualizado, copie os 66 arquivos de novo e rode os conferidores.
