# -*- coding: utf-8 -*-
"""Confere os arquivos do lote profetas-2."""
import json
import os
import re
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
import arc1911  # noqa: E402

PASTA = os.path.join(AQUI, "..", "..", "..", "perguntas", "livros")
ESPERADO = {"32-JON": 12, "33-MIC": 20, "34-NAM": 12, "35-HAB": 12,
            "36-ZEP": 12, "37-HAG": 12, "38-ZEC": 20, "39-MAL": 12}
CHAVES = ["id", "livro", "pergunta", "opcoes", "correta", "dica", "versiculo", "texto", "aprendizado"]

sys.stdout.reconfigure(encoding="utf-8")
erros = 0
for arq, n in ESPERADO.items():
    caminho = os.path.join(PASTA, arq + ".json")
    bruto = open(caminho, encoding="utf-8").read()
    dados = json.loads(bruto)
    e = []
    if len(dados) != n:
        e.append("quantidade %d != %d" % (len(dados), n))
    if "criança" in bruto.lower():
        e.append("palavra proibida")
    perg = Counter(d["pergunta"] for d in dados)
    e += ["repetida: " + p for p, c in perg.items() if c > 1]
    ids = Counter(d["id"] for d in dados)
    e += ["id repetido: " + p for p, c in ids.items() if c > 1]
    pos = Counter(d["correta"] for d in dados)
    nums = 0
    for d in dados:
        if list(d.keys()) != CHAVES:
            e.append(d["id"] + " chaves")
        if len(d["opcoes"]) != 3 or len(set(d["opcoes"])) != 3:
            e.append(d["id"] + " opcoes")
        if d["correta"] not in "ABC":
            e.append(d["id"] + " correta")
        if d["texto"] != arc1911.texto(d["versiculo"]):
            e.append(d["id"] + " texto difere")
        if d["dica"] != arc1911.dica(d["versiculo"]):
            e.append(d["id"] + " dica difere")
        if not d["versiculo"].startswith(d["livro"] + " "):
            e.append(d["id"] + " livro")
        if len(d["aprendizado"].split()) > 25:
            e.append(d["id"] + " aprendizado longo (%d)" % len(d["aprendizado"].split()))
        if not re.search(r"Leia %s \d+" % d["livro"], d["aprendizado"]):
            e.append(d["id"] + " sem convite a ler")
        if re.search(r"^(Quant|Quantos|Quantas)", d["pergunta"]):
            nums += 1
    if nums > 0.15 * n:
        e.append("perguntas de numero %d" % nums)
    print(arq, len(dados), dict(pos), "numero=%d" % nums, "OK" if not e else e)
    erros += len(e)
print("ERROS:", erros)
