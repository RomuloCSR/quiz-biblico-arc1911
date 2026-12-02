# -*- coding: utf-8 -*-
"""Monta os JSON do lote-historicos-1 (Josue a 2 Reis) e confere."""
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
import arc1911  # noqa: E402
from dados import LIVROS  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
SAIDA = os.path.join(AQUI, "..", "..", "..", "perguntas", "livros")
COTA = {24: 30, 21: 30, 4: 12, 31: 30, 25: 30, 22: 30}


def capitulos(livro):
    return max(c for (l, c, v) in arc1911.carregar() if l == livro)


def cota(n):
    return 30 if n >= 20 else 20 if n >= 6 else 12 if n >= 2 else 6


def montar():
    for arq, sigla, livro, itens in LIVROS:
        rnd = random.Random(arq)
        letras = (["A", "B", "C"] * (len(itens) // 3 + 1))[:len(itens)]
        rnd.shuffle(letras)
        out = []
        for i, (ref, perg, certa, e1, e2, fim) in enumerate(itens, 1):
            letra = letras[i - 1]
            erradas = [e1, e2]
            rnd.shuffle(erradas)
            pos = "ABC".index(letra)
            opcoes = erradas[:pos] + [certa] + erradas[pos:]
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
                "aprendizado": "Leia %s %s e veja %s" % (livro, cap, fim),
            })
        with open(os.path.join(SAIDA, arq + ".json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")


def conferir():
    dados = arc1911.carregar()
    nomes_biblia = set()
    for t in dados.values():
        nomes_biblia.update(re.findall(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wáéíóúâêôãõçü-]+", t))
    erros = 0
    for arq, sigla, livro, itens in LIVROS:
        p = os.path.join(SAIDA, arq + ".json")
        with open(p, encoding="utf-8") as f:
            raw = f.read()
        lista = json.loads(raw)
        msgs = []
        if len(lista) != cota(capitulos(livro)):
            msgs.append("quantidade %d, esperado %d" % (len(lista), cota(capitulos(livro))))
        if "criança" in raw.lower():
            msgs.append("palavra proibida")
        vistas = set()
        cont = {"A": 0, "B": 0, "C": 0}
        caps = set()
        for q in lista:
            qid = q["id"]
            if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
                msgs.append(qid + " opcoes")
            if q["correta"] not in "ABC":
                msgs.append(qid + " correta")
            cont[q["correta"]] += 1
            if q["texto"] != arc1911.texto(q["versiculo"]):
                msgs.append(qid + " texto difere")
            if q["dica"] != arc1911.dica(q["versiculo"]):
                msgs.append(qid + " dica")
            if q["pergunta"] in vistas:
                msgs.append(qid + " repetida")
            vistas.add(q["pergunta"])
            n = len(q["aprendizado"].split())
            if n > 25 or not q["aprendizado"].startswith("Leia " + livro + " "):
                msgs.append("%s aprendizado (%d palavras)" % (qid, n))
            pal_txt = set(re.findall(r"\w+", q["texto"].lower()))
            for k, o in enumerate(q["opcoes"]):
                ws = [w for w in re.findall(r"\w+", o.lower()) if len(w) > 3]
                if "ABC"[k] != q["correta"] and ws and all(w in pal_txt for w in ws):
                    msgs.append("%s errada parece certa: %s" % (qid, o))
            caps.add(int(q["versiculo"].split(" ")[-1].split(":")[0]))
            # nomes proprios usados devem existir no texto ARC
            todo = " ".join([q["pergunta"], q["aprendizado"]] + [o.split(" ", 1)[1] if " " in o else "" for o in q["opcoes"]])
            for w in re.findall(r"(?<![\.\?!:] )(?<!^)\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wáéíóúâêôãõçü-]+", todo):
                if w not in nomes_biblia and w not in ("Leia", "Dica", "JEOVÁ", "Pecamos"):
                    msgs.append("%s nome? %s" % (qid, w))
        print("%s: %d perguntas, certas %s, capitulos cobertos %d/%d" % (
            arq, len(lista), cont, len(caps), capitulos(livro)))
        for m in msgs:
            print("   ", m)
        erros += len(msgs)
    print("TOTAL de avisos:", erros)


if __name__ == "__main__":
    montar()
    conferir()
