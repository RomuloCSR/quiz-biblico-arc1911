# -*- coding: utf-8 -*-
"""Confere os 6 arquivos do lote profetas-1."""
import collections
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
import arc1911  # noqa: E402

PASTA = os.path.join(AQUI, "..", "..", "..", "perguntas", "livros")
ESPERADO = {"26-EZK": 30, "27-DAN": 20, "28-HOS": 20, "29-JOL": 12, "30-AMO": 20, "31-OBA": 6}

sys.stdout.reconfigure(encoding="utf-8")
erros = 0
for arq, n in ESPERADO.items():
    with open(os.path.join(PASTA, arq + ".json"), encoding="utf-8") as f:
        bruto = f.read()
    dados = json.loads(bruto)
    prob = []
    if len(dados) != n:
        prob.append("quantidade %d != %d" % (len(dados), n))
    if "criança" in bruto.lower():
        prob.append("palavra proibida")
    perguntas = collections.Counter(q["pergunta"] for q in dados)
    for p, c in perguntas.items():
        if c > 1:
            prob.append("repetida: " + p)
    ids = collections.Counter(q["id"] for q in dados)
    if any(c > 1 for c in ids.values()):
        prob.append("id repetido")
    letras = collections.Counter(q["correta"] for q in dados)
    nums = 0
    for q in dados:
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            prob.append(q["id"] + " opcoes")
        if q["correta"] not in ("A", "B", "C"):
            prob.append(q["id"] + " correta")
        if q["texto"] != arc1911.texto(q["versiculo"]):
            prob.append(q["id"] + " texto difere")
        if q["dica"] != arc1911.dica(q["versiculo"]):
            prob.append(q["id"] + " dica difere")
        if not q["aprendizado"].split(". ")[-1].startswith("Leia "):
            prob.append(q["id"] + " aprendizado sem convite")
        if len(q["aprendizado"].split()) > 25:
            prob.append(q["id"] + " aprendizado %d palavras" % len(q["aprendizado"].split()))
        if re.search(r"\b(quant[oa]s?|número)\b", q["pergunta"], re.I):
            nums += 1
    if nums > 0.15 * n:
        prob.append("perguntas de número: %d" % nums)
    erros += len(prob)
    print(arq, len(dados), dict(letras), "OK" if not prob else prob)
print("TOTAL ERROS:", erros)
