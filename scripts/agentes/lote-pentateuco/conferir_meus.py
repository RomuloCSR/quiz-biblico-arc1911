# -*- coding: utf-8 -*-
"""Confere os 5 arquivos do lote pentateuco segundo o BRIEF-LIVROS.md."""
import collections
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, SCRIPTS)
import arc1911  # noqa: E402

PASTA = os.path.join(os.path.dirname(SCRIPTS), "perguntas", "livros")
ARQ = {"01-GEN": ("GEN", "Gênesis", 50), "02-EXO": ("EXO", "Êxodo", 40),
       "03-LEV": ("LEV", "Levítico", 27), "04-NUM": ("NUM", "Números", 36),
       "05-DEU": ("DEU", "Deuteronômio", 34)}


def alvo(caps):
    return 30 if caps >= 20 else 20 if caps >= 6 else 12 if caps >= 2 else 6


sys.stdout.reconfigure(encoding="utf-8")
erros = 0
todas = set()
for nome, (sigla, livro, caps) in ARQ.items():
    caminho = os.path.join(PASTA, nome + ".json")
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    e = []
    if len(dados) != alvo(caps):
        e.append("quantidade %d (esperado %d)" % (len(dados), alvo(caps)))
    cont = collections.Counter()
    numero = 0
    for i, q in enumerate(dados, 1):
        k = q["id"]
        if k != "%s-%03d" % (sigla, i):
            e.append(k + " id fora de ordem")
        if q["livro"] != livro or not q["versiculo"].startswith(livro + " "):
            e.append(k + " livro errado")
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            e.append(k + " opcoes")
        if q["correta"] not in ("A", "B", "C"):
            e.append(k + " correta")
        cont[q["correta"]] += 1
        if q["texto"] != arc1911.texto(q["versiculo"]):
            e.append(k + " texto difere do ARC")
        if q["dica"] != arc1911.dica(q["versiculo"]):
            e.append(k + " dica difere do versiculo")
        n_vers = len(arc1911.versiculos(q["versiculo"]))
        if not 1 <= n_vers <= 3:
            e.append(k + " versiculos")
        p = q["pergunta"].strip().lower()
        if p in todas:
            e.append(k + " pergunta repetida")
        todas.add(p)
        if len(q["aprendizado"].split()) > 25:
            e.append(k + " aprendizado com %d palavras" % len(q["aprendizado"].split()))
        if not q["aprendizado"].startswith("Leia " + livro + " "):
            e.append(k + " aprendizado sem convite")
        if re.search(r"crian[cç]a", json.dumps(q, ensure_ascii=False), re.I):
            e.append(k + " palavra proibida")
        if re.match(r"^(quantos|quantas|quanto)\b", p) or "que idade" in p or "em que dia" in p or "quando era a páscoa" in p:
            numero += 1
    if numero > 0.15 * len(dados):
        e.append("perguntas de numero: %d" % numero)
    print("%s: %d perguntas, A=%d B=%d C=%d, numero=%d, erros=%d"
          % (nome, len(dados), cont["A"], cont["B"], cont["C"], numero, len(e)))
    for x in e:
        print("   ", x)
    erros += len(e)
print("TOTAL DE ERROS:", erros)
