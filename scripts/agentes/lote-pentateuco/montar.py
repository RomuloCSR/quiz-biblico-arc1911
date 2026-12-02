# -*- coding: utf-8 -*-
"""Monta perguntas/livros/01-GEN.json ... 05-DEU.json a partir de dados.py.
O 'texto' vem sempre de arc1911.texto() (nunca digitado)."""
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, SCRIPTS)
sys.path.insert(0, AQUI)
import arc1911  # noqa: E402
from dados import LIVROS  # noqa: E402

SAIDA = os.path.join(os.path.dirname(SCRIPTS), "perguntas", "livros")
os.makedirs(SAIDA, exist_ok=True)

for arquivo, sigla, livro, itens in LIVROS:
    itens = sorted(itens, key=lambda it: tuple(
        int(x) for x in re.match(r"^.+ (\d+):(\d+)", it[0]).groups()))
    n = len(itens)
    letras = (list("ABC") * (n // 3 + 1))[:n]
    random.Random("pentateuco-" + sigla).shuffle(letras)
    out = []
    for i, (ref, perg, certa, erradas, frase) in enumerate(itens, 1):
        letra = letras[i - 1]
        pos = "ABC".index(letra)
        opcoes = list(erradas)
        opcoes.insert(pos, certa)
        cap = re.match(r"^.+ (\d+):", ref).group(1)
        out.append({
            "id": "%s-%03d" % (sigla, i),
            "livro": livro,
            "pergunta": perg,
            "opcoes": opcoes,
            "correta": letra,
            "dica": arc1911.dica(ref),
            "versiculo": ref,
            "texto": arc1911.texto(ref),
            "aprendizado": "Leia %s %s e veja %s" % (livro, cap, frase),
        })
    with open(os.path.join(SAIDA, arquivo + ".json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(arquivo, len(out))
