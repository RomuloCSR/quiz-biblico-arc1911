# -*- coding: utf-8 -*-
"""Monta e confere os arquivos do lote poeticos-profetas (Salmos a Lamentacoes).
Uso: python montar.py   (texto e dica vem de arc1911.py; nada e digitado)."""
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
import arc1911  # noqa: E402
from dados import LIVROS  # noqa: E402

SAIDA = os.path.join(AQUI, "..", "..", "..", "perguntas", "livros")
META = lambda caps: 30 if caps >= 20 else 20 if caps >= 6 else 12 if caps >= 2 else 6
LETRAS = "ABC"


def capitulos(livro):
    return max(c for (l, c, v) in arc1911.carregar() if l == livro)


def montar():
    os.makedirs(SAIDA, exist_ok=True)
    for arq, (sigla, livro, itens) in LIVROS.items():
        n = len(itens)
        pos = ([0, 1, 2] * (n // 3 + 1))[:n]
        random.Random(sigla).shuffle(pos)
        out = []
        for i, (ref, perg, ops, apr) in enumerate(itens, 1):
            certa, e1, e2 = ops
            p = pos[i - 1]
            erradas = [e1, e2]
            opcoes = erradas[:p] + [certa] + erradas[p:]
            out.append({
                "id": "%s-%03d" % (sigla, i), "livro": livro, "pergunta": perg,
                "opcoes": opcoes, "correta": LETRAS[p], "dica": arc1911.dica(ref),
                "versiculo": ref, "texto": arc1911.texto(ref), "aprendizado": apr,
            })
        with open(os.path.join(SAIDA, arq + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write("\n")


def conferir():
    erros = 0
    for arq, (sigla, livro, _) in LIVROS.items():
        cam = os.path.join(SAIDA, arq + ".json")
        with open(cam, encoding="utf-8") as f:
            dados = json.load(f)
        meta = META(capitulos(livro))
        prob = []
        if len(dados) != meta:
            prob.append("quantidade %d, esperado %d" % (len(dados), meta))
        vistos = set()
        cont = {"A": 0, "B": 0, "C": 0}
        for q in dados:
            qid = q["id"]
            if set(q) != {"id", "livro", "pergunta", "opcoes", "correta", "dica", "versiculo", "texto", "aprendizado"}:
                prob.append(qid + " campos")
            if not qid.startswith(sigla + "-") or q["livro"] != livro:
                prob.append(qid + " id/livro")
            if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
                prob.append(qid + " opcoes")
            if q["correta"] not in cont:
                prob.append(qid + " correta")
            else:
                cont[q["correta"]] += 1
            if q["texto"] != arc1911.texto(q["versiculo"]):
                prob.append(qid + " texto diferente do ARC")
            if q["dica"] != arc1911.dica(q["versiculo"]):
                prob.append(qid + " dica")
            if q["pergunta"] in vistos:
                prob.append(qid + " pergunta repetida")
            vistos.add(q["pergunta"])
            ap = q["aprendizado"]
            if len(ap.split()) > 25 or ("Leia " + livro + " ") not in ap:
                prob.append(qid + " aprendizado")
            tudo = json.dumps(q, ensure_ascii=False).lower()
            if "criança" in tudo or "crianca" in tudo:
                prob.append(qid + " palavra proibida")
        erros += len(prob)
        print("%s %-13s %2d perguntas (meta %d) A/B/C=%d/%d/%d  %s" % (
            arq, livro, len(dados), meta, cont["A"], cont["B"], cont["C"],
            "OK" if not prob else "PROBLEMAS: " + "; ".join(prob)))
    print("TOTAL DE PROBLEMAS:", erros)
    return erros


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    montar()
    sys.exit(1 if conferir() else 0)
