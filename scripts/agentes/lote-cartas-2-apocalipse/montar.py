# -*- coding: utf-8 -*-
"""Monta perguntas/livros/NN-XXX.json do lote-cartas-2-apocalipse e confere.

Uso (WSL): python3 montar.py
O texto de cada versiculo e copiado do arquivo ARC por arc1911.py.
"""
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


def esperado(caps):
    if caps >= 20:
        return 30
    if caps >= 6:
        return 20
    if caps >= 2:
        return 12
    return 6


def capitulos(livro):
    return max(c for (l, c, v) in arc1911.carregar() if l == livro)


def montar():
    os.makedirs(SAIDA, exist_ok=True)
    erros = []
    resumo = []
    for arq, sigla, livro, itens in LIVROS:
        n = len(itens)
        rnd = random.Random(sigla)
        pos = (["A", "B", "C"] * (n // 3 + 1))[:n]
        rnd.shuffle(pos)
        out = []
        for i, (perg, certa, e1, e2, ref, veja) in enumerate(itens, 1):
            letra = pos[i - 1]
            erradas = [e1, e2]
            opcoes = list(erradas)
            opcoes.insert("ABC".index(letra), certa)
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
                "aprendizado": "Leia %s %s e veja %s." % (livro, cap, veja),
            })
        caminho = os.path.join(SAIDA, arq + ".json")
        with open(caminho, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        erros += conferir(caminho, livro)
        resumo.append((arq, livro, n))
    return resumo, erros


def conferir(caminho, livro):
    e = []
    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)
    quer = esperado(capitulos(livro))
    if len(dados) != quer:
        e.append("%s: %d perguntas, esperado %d" % (caminho, len(dados), quer))
    vistas = set()
    ids = set()
    conta = {"A": 0, "B": 0, "C": 0}
    numeros = 0
    for q in dados:
        tag = q["id"]
        if tag in ids:
            e.append(tag + ": id repetido")
        ids.add(tag)
        if q["livro"] != livro:
            e.append(tag + ": livro errado")
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            e.append(tag + ": opcoes")
        if q["correta"] not in "ABC" or len(q["correta"]) != 1:
            e.append(tag + ": correta")
        conta[q["correta"]] += 1
        if q["texto"] != arc1911.texto(q["versiculo"]):
            e.append(tag + ": texto difere do ARC")
        if q["dica"] != "Dica: leia " + arc1911.ref_curta(q["versiculo"]):
            e.append(tag + ": dica difere do versiculo")
        p = q["pergunta"].strip().lower()
        if p in vistas:
            e.append(tag + ": pergunta repetida")
        vistas.add(p)
        if len(q["aprendizado"].split()) > 25:
            e.append(tag + ": aprendizado > 25 palavras")
        if not q["aprendizado"].startswith("Leia " + livro + " "):
            e.append(tag + ": aprendizado sem convite")
        if q["pergunta"].lower().startswith("quant"):
            numeros += 1
        if "criança" in json.dumps(q, ensure_ascii=False).lower():
            e.append(tag + ": palavra proibida")
    if numeros > 0.15 * len(dados):
        e.append("%s: perguntas de numero %d" % (livro, numeros))
    if max(conta.values()) - min(conta.values()) > 1:
        e.append("%s: reparticao A/B/C %s" % (livro, conta))
    return e


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    resumo, erros = montar()
    total = 0
    for arq, livro, n in resumo:
        print("%s  %-18s %d" % (arq, livro, n))
        total += n
    print("TOTAL", total)
    print("ERROS", len(erros))
    for x in erros:
        print(" -", x)
