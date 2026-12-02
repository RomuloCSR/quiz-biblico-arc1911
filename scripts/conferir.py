# -*- coding: utf-8 -*-
"""Confere perguntas/lote-01.json contra o texto oficial ARC-1911.

Rodar no WSL:  python3 scripts/conferir.py > conferencia-lote-01.txt
Sai com codigo 0 se tudo passar, 1 se houver ERRO.

(a) JSON valido e 100 itens          (b) 4 opcoes e D = 'Nenhuma das respostas acima'
(c) 'texto' igual ao arquivo ARC      (d) palavra-chave da resposta A-C aparece no texto
(e) nenhuma pergunta repetida         (f) proporcao de respostas D
Extras: historia existe como linha estrela do livro; versiculo dentro do trecho
da historia; 1 a 3 versiculos; nomes proprios grafados como na ARC;
aprendizado ate 20 palavras; palavra proibida 'criança'; distribuicao por livro.
"""
import collections
import json
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import arc1911  # noqa: E402

RAIZ = os.path.dirname(AQUI)
ARQ = os.path.join(RAIZ, "perguntas", "lote-01.json")
D = "Nenhuma das respostas acima"
AT = set(list(arc1911.numero_do_livro().keys())[:39])
LIMITE_10 = {"Gênesis", "Êxodo", "Mateus", "Marcos", "Lucas", "João", "Atos"}
VAZIAS = set("""a o e as os de da do das dos em no na nos nas um uma para por com que se
nao sem mas ao aos so seu sua seus suas lhe ele ela eles todo toda isso este esta""".split())

erros, avisos = [], []


def sem_acento(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def palavras(s):
    return re.findall(r"[a-zà-ÿ]+", s.lower())


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print("CONFERENCIA - Quiz Biblico ARC-1911 - Lote 1")
    print("Fonte do texto:", arc1911.PASTA_ARC)
    print()

    # (a)
    try:
        with open(ARQ, encoding="utf-8") as f:
            itens = json.load(f)
        print("(a) JSON valido: OK")
    except Exception as e:  # noqa
        print("(a) JSON INVALIDO:", e)
        return 1
    if len(itens) != 100:
        erros.append("(a) esperado 100 itens, achado %d" % len(itens))
    print("(a) itens:", len(itens))

    vocab = set()
    vocab_maius = set()
    for t in arc1911.carregar().values():
        for w in re.findall(r"[A-Za-zÀ-ÿ]+", t):
            vocab.add(w.lower())
            if w[0].isupper():
                vocab_maius.add(w)
    for livro in arc1911.numero_do_livro():
        for w in livro.split():
            vocab_maius.add(w)

    campos = ["id", "livro", "historia", "pergunta", "opcoes", "correta",
              "versiculo", "texto", "aprendizado"]
    perguntas = collections.Counter()
    letras = collections.Counter()
    por_livro = collections.Counter()
    fora_vocab = collections.Counter()

    for it in itens:
        i = it.get("id", "?")
        for c in campos:
            if c not in it:
                erros.append("%s: falta o campo %s" % (i, c))
        if any(c not in it for c in campos):
            continue
        op = it["opcoes"]
        # (b)
        if len(op) != 4 or op[3] != D:
            erros.append("(b) %s: precisa de 4 opcoes e D = '%s'" % (i, D))
        if len(set(op)) != len(op):
            erros.append("(b) %s: opcoes repetidas" % i)
        if it["correta"] not in "ABCD" or len(it["correta"]) != 1:
            erros.append("(b) %s: campo correta invalido" % i)
        letras[it["correta"]] += 1
        por_livro[it["livro"]] += 1
        # (c)
        try:
            vs = arc1911.versiculos(it["versiculo"])
            oficial = arc1911.texto(it["versiculo"])
            if it["texto"] != oficial:
                erros.append("(c) %s: texto DIFERENTE do ARC em %s" % (i, it["versiculo"]))
            if not it["versiculo"].startswith(it["livro"] + " "):
                erros.append("(c) %s: versiculo nao e do livro %s" % (i, it["livro"]))
        except Exception as e:  # noqa
            erros.append("(c) %s: %s" % (i, e))
            continue
        # historia estrela e trecho
        est = arc1911.estrelas(it["livro"])
        if it["historia"] not in est:
            erros.append("%s: historia '%s' nao e linha estrela de %s" % (i, it["historia"], it["livro"]))
        else:
            ref_h, linha_h = est[it["historia"]]
            m = re.match(r"^.+ (\d+):(\d+)(?:-(\d+))?$", it["versiculo"])
            cap, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
            if not arc1911.dentro_do_trecho(ref_h, cap, a, b):
                erros.append("%s: %s fora do trecho da historia (%s)" % (i, it["versiculo"], ref_h))
            if re.search(r"pesad|[Ee]vitar especular|dif[ií]cil interpreta", linha_h):
                avisos.append("%s: a linha da historia tem aviso; conferir: %s" % (i, it["historia"]))
            if "⚠" in linha_h:
                avisos.append("%s: historia marcada com ⚠" % i)
        # (d)
        if it["correta"] in "ABC":
            resp = op["ABC".index(it["correta"])]
            texto_n = set(palavras(sem_acento(it["texto"])))
            chaves = [w for w in palavras(sem_acento(resp)) if len(w) >= 3 and w not in VAZIAS]
            achou = [w for w in chaves if w in texto_n]
            if not achou:
                erros.append("(d) %s: nenhuma palavra-chave de '%s' no texto" % (i, resp))
            elif len(achou) * 2 < len(chaves):
                avisos.append("(d) %s: so %d de %d palavras da resposta no texto (%s)"
                              % (i, len(achou), len(chaves), resp))
        # (e)
        perguntas[sem_acento(it["pergunta"]).strip(" ?.")] += 1
        # nomes proprios e vocabulario
        for campo in [it["pergunta"], it["aprendizado"]] + op[:3]:
            for k, w in enumerate(re.findall(r"[A-Za-zÀ-ÿ]+", campo)):
                inicio_de_frase = k == 0 or re.search(r"[.:?!]\s+" + re.escape(w), campo)
                if (w[0].isupper() and not inicio_de_frase
                        and w.lower() not in vocab and w not in vocab_maius):
                    erros.append("%s: nome/palavra '%s' nao existe na ARC" % (i, w))
                elif w.lower() not in vocab and len(w) > 2:
                    fora_vocab[w.lower()] += 1
        # aprendizado (a frase de convite 'Leia ...' conta junto)
        n_pal = len(it["aprendizado"].split())
        if n_pal > 20:
            erros.append("%s: aprendizado com %d palavras (max 20)" % (i, n_pal))
        if "Leia " not in it["aprendizado"]:
            erros.append("%s: aprendizado sem convite 'Leia ...'" % i)
        if re.search(r"crian[cç]a", json.dumps(it, ensure_ascii=False), re.I):
            erros.append("%s: contem a palavra proibida 'criança'" % i)

    # (e)
    for p, n in perguntas.items():
        if n > 1:
            erros.append("(e) pergunta repetida %dx: %s" % (n, p))
    print("(e) perguntas distintas:", len(perguntas))

    # (f)
    tot = sum(letras.values()) or 1
    print("(f) respostas por letra: " + ", ".join("%s=%d" % (l, letras[l]) for l in "ABCD"))
    print("(f) proporcao de D: %.1f%% (alvo ~16,7%%, 1 em 6)" % (100.0 * letras["D"] / tot))
    if not (12 <= letras["D"] <= 22):
        erros.append("(f) proporcao de D fora de 12 a 22 por 100")

    # distribuicao
    n_at = sum(n for l, n in por_livro.items() if l in AT)
    print()
    print("Distribuicao: AT=%d, NT=%d, livros diferentes=%d" % (n_at, tot - n_at, len(por_livro)))
    for l in arc1911.numero_do_livro():
        if por_livro[l]:
            print("   %-18s %d" % (l, por_livro[l]))
    if len(por_livro) < 40:
        erros.append("menos de 40 livros diferentes")
    for l in LIMITE_10:
        if por_livro[l] > 10:
            erros.append("%s passa de 10 perguntas" % l)

    # outros arquivos
    for nome in ["LEIA-ME.md", os.path.join("perguntas", "lote-01.md")]:
        p = os.path.join(RAIZ, nome)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                if re.search(r"crian[cç]a", f.read(), re.I):
                    erros.append("%s contem a palavra proibida 'criança'" % nome)

    print()
    if fora_vocab:
        print("Info: palavras das perguntas que nao aparecem no texto ARC (vocabulario comum):")
        print("   " + ", ".join(sorted(fora_vocab)))
        print()
    print("AVISOS: %d" % len(avisos))
    for a in avisos:
        print("   - " + a)
    print("ERROS: %d" % len(erros))
    for e in erros:
        print("   - " + e)
    print()
    print("RESULTADO:", "PASSOU" if not erros else "FALHOU")
    return 0 if not erros else 1


if __name__ == "__main__":
    sys.exit(main())
