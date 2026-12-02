# -*- coding: utf-8 -*-
"""Checagem extra: palavra da certa no texto; errada nao pode estar toda no texto."""
import glob
import json
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(AQUI))), "perguntas", "livros")
MEUS = "52 53 54 55 56 57 58 59 60 61 62 63 64 65 66".split()
VAZIAS = set("""a o e as os de da do das dos em no na nos nas um uma para por com que se
nao sem mas ao aos so seu sua seus suas lhe ele ela eles todo toda isso este esta""".split())


def palavras(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return [w for w in re.findall(r"[a-z]+", s) if w not in VAZIAS]


sys.stdout.reconfigure(encoding="utf-8")
avisos = 0
for nn in MEUS:
    for arq in glob.glob(os.path.join(PASTA, nn + "-*.json")):
        for q in json.load(open(arq, encoding="utf-8")):
            tx = set(palavras(q["texto"]))
            certa = q["opcoes"]["ABC".index(q["correta"])]
            if not (set(palavras(certa)) & tx):
                print("AVISO certa sem palavra no texto:", q["id"], "|", certa)
                avisos += 1
            for i, op in enumerate(q["opcoes"]):
                if op == certa:
                    continue
                pw = palavras(op)
                if pw and all(w in tx for w in pw):
                    print("ERRO errada parece certa:", q["id"], "|", op)
                    avisos += 1
print("avisos/erros:", avisos)
