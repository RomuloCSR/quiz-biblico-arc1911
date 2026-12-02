# -*- coding: utf-8 -*-
"""Confere os arquivos do lote evangelhos."""
import json, os, sys, collections, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..")))
import arc1911  # noqa
sys.stdout.reconfigure(encoding="utf-8")
PASTA = os.path.abspath(os.path.join(AQUI, "..", "..", "..", "perguntas", "livros"))
ESPERA = {"40-MAT": ("MAT", "Mateus", 30), "41-MRK": ("MRK", "Marcos", 20),
          "42-LUK": ("LUK", "Lucas", 30), "43-JHN": ("JHN", "João", 30)}
erros = 0
def erro(*a):
    global erros
    erros += 1
    print("ERRO", *a)

for arq, (sig, nome, qtd) in ESPERA.items():
    cam = os.path.join(PASTA, arq + ".json")
    raw = open(cam, encoding="utf-8").read()
    dados = json.loads(raw)
    if "criança" in raw.lower() or "crianca" in raw.lower():
        erro(arq, "palavra proibida")
    if len(dados) != qtd:
        erro(arq, "quantidade", len(dados))
    letras = collections.Counter()
    vistos = set()
    caps = set()
    for i, q in enumerate(dados, 1):
        if q["id"] != "%s-%03d" % (sig, i):
            erro(arq, "id", q["id"])
        if q["livro"] != nome:
            erro(q["id"], "livro")
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            erro(q["id"], "opcoes")
        if q["correta"] not in ("A", "B", "C"):
            erro(q["id"], "correta")
        letras[q["correta"]] += 1
        if q["texto"] != arc1911.texto(q["versiculo"]):
            erro(q["id"], "texto difere do ARC")
        if q["dica"] != arc1911.dica(q["versiculo"]):
            erro(q["id"], "dica difere do versiculo")
        if not q["versiculo"].startswith(nome + " "):
            erro(q["id"], "versiculo de outro livro")
        chave = unicodedata.normalize("NFC", q["pergunta"].strip().lower())
        if chave in vistos:
            erro(q["id"], "pergunta repetida")
        vistos.add(chave)
        n = len(q["aprendizado"].split())
        if n > 25:
            erro(q["id"], "aprendizado com", n, "palavras")
        if not q["aprendizado"].startswith("Leia " + nome + " "):
            erro(q["id"], "aprendizado sem convite")
        caps.add(int(q["versiculo"].split(" ")[-1].split(":")[0]))
    print(arq, len(dados), "perguntas; certas", dict(letras), "; capitulos cobertos", len(caps))
print("TOTAL DE ERROS:", erros)
