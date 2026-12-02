# -*- coding: utf-8 -*-
"""Confere os 6 arquivos do lote historicos-2."""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..")))
import arc1911  # noqa: E402

PASTA = os.path.abspath(os.path.join(AQUI, "..", "..", "..", "perguntas", "livros"))
ESPERADO = {"13-1CH": 30, "14-2CH": 30, "15-EZR": 20, "16-NEH": 20, "17-EST": 20, "18-JOB": 30}

erros = 0
for arq, n in ESPERADO.items():
    caminho = os.path.join(PASTA, arq + ".json")
    with open(caminho, encoding="utf-8") as f:
        bruto = f.read()
    dados = json.loads(bruto)
    probs = []
    if len(dados) != n:
        probs.append("quantidade %d != %d" % (len(dados), n))
    if "criança" in bruto.lower():
        probs.append("palavra criança presente")
    perguntas = set()
    ids = set()
    letras = {"A": 0, "B": 0, "C": 0}
    sigla = arq[3:]
    for q in dados:
        qid = q["id"]
        if not re.match(r"^%s-\d{3}$" % sigla, qid) or qid in ids:
            probs.append("id ruim " + qid)
        ids.add(qid)
        if q["pergunta"] in perguntas:
            probs.append("repetida " + qid)
        perguntas.add(q["pergunta"])
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            probs.append("opcoes " + qid)
        if q["correta"] not in "ABC" or len(q["correta"]) != 1:
            probs.append("correta " + qid)
        else:
            letras[q["correta"]] += 1
        if q["texto"] != arc1911.texto(q["versiculo"]):
            probs.append("texto difere " + qid)
        if q["dica"] != arc1911.dica(q["versiculo"]):
            probs.append("dica difere " + qid)
        if len(q["aprendizado"].split()) > 25:
            probs.append("aprendizado longo %s (%d)" % (qid, len(q["aprendizado"].split())))
        if not q["aprendizado"].startswith("Leia "):
            probs.append("aprendizado sem convite " + qid)
    erros += len(probs)
    print(arq, len(dados), "ABC=%d/%d/%d" % (letras["A"], letras["B"], letras["C"]),
          "OK" if not probs else probs)
print("ERROS:", erros)
