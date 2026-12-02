# -*- coding: utf-8 -*-
"""Confere perguntas/lote-01.json contra o texto oficial ARC-1911.

Rodar no WSL:  python3 scripts/conferir.py > conferencia-lote-01.txt
Sai com codigo 0 se tudo passar, 1 se houver ERRO.

(a) JSON valido e 100 itens
(b) 3 opcoes (A, B, C), exatamente uma certa, sem 'Nenhuma das respostas acima'
(c) 'texto' igual ao arquivo ARC, letra por letra (1 a 3 versiculos)
(d) palavra-chave da resposta certa aparece no texto
(e) nenhuma opcao errada parece certa (todas as palavras dela no texto = ERRO)
(f) 'dica' existe e e 'Dica: leia <ref curta do versiculo>'
(g) nenhuma pergunta repetida
(h) no maximo 5 perguntas de numero
(i) certa equilibrada entre A, B e C
Extras: historia e linha estrela do livro; versiculo dentro do trecho dela;
nomes proprios como na ARC; aprendizado ate 25 palavras e com convite 'Leia ...';
palavra proibida 'criança' ausente; distribuicao por livro.
As 100 opcoes erradas tambem foram revistas a mao (ver LEIA-ME).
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
LIVROS = list(arc1911.numero_do_livro().keys())
AT = set(LIVROS[:39])
LIMITE_10 = {"Gênesis", "Êxodo", "Mateus", "Marcos", "Lucas", "João", "Atos"}
VAZIAS = set("""a o e as os de da do das dos em no na nos nas um uma para por com que se
nao sem mas ao aos so seu sua seus suas lhe ele ela eles todo toda isso este esta""".split())
NUMEROS = set("""dois duas tres quatro cinco seis sete oito nove dez onze doze treze vinte
trinta quarenta cinquenta sessenta setenta cem mil""".split())
CAMPOS = ["id", "livro", "historia", "pergunta", "opcoes", "correta", "dica",
          "versiculo", "texto", "aprendizado"]

erros, avisos = [], []


def sem_acento(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def palavras(s):
    return re.findall(r"[a-z]+", sem_acento(s))


def chaves(s):
    return [w for w in palavras(s) if len(w) >= 3 and w not in VAZIAS]


def de_numero(it):
    p = sem_acento(it["pergunta"])
    certa = it["opcoes"]["ABC".index(it["correta"])]
    return (bool(re.search(r"\bquant[oa]s\b|\bquanto tempo\b|\bidade\b", p))
            or bool(NUMEROS & set(palavras(certa))))


# Revisadas a mao: a errada usa palavras do versiculo, mas o proprio versiculo
# a NEGA ou a poe em contraste. Nao pode ser lida como certa.
CONTRASTE = {
    "1 Samuel 16:7": "o Senhor nao olha a aparencia nem a altura",
    "Provérbios 15:1": "a palavra de dor suscita a ira, nao desvia o furor",
    "Joel 2:13": "rasgai o coracao, e nao os vestidos",
    "Zacarias 4:6": "nao por forca nem por violencia",
    "Romanos 12:21": "nao te deixes vencer do mal",
    "1 Coríntios 13:4": "a caridade nao e invejosa",
    "1 Coríntios 3:6": "Apolos regou; Deus deu o crescimento",
    "2 Coríntios 9:7": "nao com tristeza, ou por necessidade",
    "Colossenses 3:1-2": "e nao nas que sao da terra",
    "Colossenses 3:2": "e nao nas que sao da terra",
    "Tiago 1:19": "pronto para ouvir, tardio para falar e para se irar",
}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    print("CONFERENCIA - Quiz Biblico ARC-1911 - Lote 1 (estrutura: 3 respostas + dica)")
    print("Fonte do texto:", arc1911.PASTA_ARC)
    print()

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

    vocab, vocab_maius = set(), set(LIVROS) | {w for l in LIVROS for w in l.split()}
    for t in arc1911.carregar().values():
        for w in re.findall(r"[A-Za-zÀ-ÿ]+", t):
            vocab.add(w.lower())
            if w[0].isupper():
                vocab_maius.add(w)

    perguntas = collections.Counter()
    letras = collections.Counter()
    por_livro = collections.Counter()
    numero = []

    for it in itens:
        i = it.get("id", "?")
        faltam = [c for c in CAMPOS if c not in it]
        if faltam:
            erros.append("%s: faltam campos %s" % (i, faltam))
            continue
        op = it["opcoes"]
        # (b)
        if len(op) != 3:
            erros.append("(b) %s: precisa de 3 opcoes" % i)
            continue
        if len(set(op)) != 3:
            erros.append("(b) %s: opcoes repetidas" % i)
        if it["correta"] not in ("A", "B", "C"):
            erros.append("(b) %s: correta deve ser A, B ou C" % i)
            continue
        if any("nenhuma das respostas" in sem_acento(o) for o in op):
            erros.append("(b) %s: ainda tem 'Nenhuma das respostas acima'" % i)
        letras[it["correta"]] += 1
        por_livro[it["livro"]] += 1
        # (c)
        try:
            oficial = arc1911.texto(it["versiculo"])
        except Exception as e:  # noqa
            erros.append("(c) %s: %s" % (i, e))
            continue
        if it["texto"] != oficial:
            erros.append("(c) %s: texto DIFERENTE do ARC em %s" % (i, it["versiculo"]))
        if not it["versiculo"].startswith(it["livro"] + " "):
            erros.append("(c) %s: versiculo nao e do livro %s" % (i, it["livro"]))
        # (f)
        if it["dica"] != arc1911.dica(it["versiculo"]):
            erros.append("(f) %s: dica '%s' nao bate com %s" % (i, it["dica"], it["versiculo"]))
        # (d) e (e)
        texto_n = set(palavras(it["texto"]))
        certa = op["ABC".index(it["correta"])]
        ck = chaves(certa)
        achou = [w for w in ck if w in texto_n]
        if not achou:
            erros.append("(d) %s: nenhuma palavra-chave de '%s' no texto" % (i, certa))
        elif len(achou) * 2 < len(ck):
            avisos.append("(d) %s: so %d de %d palavras da certa no texto (%s)" % (i, len(achou), len(ck), certa))
        for k, o in enumerate(op):
            if "ABC"[k] == it["correta"]:
                continue
            ek = chaves(o)
            if ek and all(w in texto_n for w in ek):
                if it["versiculo"] in CONTRASTE:
                    avisos.append("(e) %s: errada '%s' revisada a mao (%s)"
                                  % (i, o, CONTRASTE[it["versiculo"]]))
                    continue
                erros.append("(e) %s: a errada '%s' tem todas as palavras no texto; pode parecer certa" % (i, o))
        # (g)
        perguntas[sem_acento(it["pergunta"]).strip(" ?.")] += 1
        # (h)
        if de_numero(it):
            numero.append(i)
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
            if "⚠" in linha_h:
                avisos.append("%s: historia com aviso ⚠ (pergunta segue o aviso): %s" % (i, it["historia"]))
        # nomes proprios como na ARC
        for campo in [it["pergunta"], it["aprendizado"]] + op:
            for k, w in enumerate(re.findall(r"[A-Za-zÀ-ÿ]+", campo)):
                inicio = k == 0 or re.search(r"[.:?!]\s+" + re.escape(w), campo)
                if w[0].isupper() and not inicio and w.lower() not in vocab and w not in vocab_maius:
                    erros.append("%s: nome '%s' nao existe na ARC" % (i, w))
        # aprendizado
        n_pal = len(it["aprendizado"].split())
        if n_pal > 25:
            erros.append("%s: aprendizado com %d palavras (max 25)" % (i, n_pal))
        if not it["aprendizado"].startswith("Leia " + it["livro"] + " "):
            erros.append("%s: aprendizado deve convidar 'Leia %s ...'" % (i, it["livro"]))

    for p, n in perguntas.items():
        if n > 1:
            erros.append("(g) pergunta repetida %dx: %s" % (n, p))
    print("(g) perguntas distintas:", len(perguntas))

    print("(h) perguntas de numero: %d (max 5): %s" % (len(numero), ", ".join(numero)))
    if len(numero) > 5:
        erros.append("(h) mais de 5 perguntas de numero")

    print("(i) certa por letra: " + ", ".join("%s=%d" % (l, letras[l]) for l in "ABC"))
    if letras and max(letras.values()) - min(letras[l] for l in "ABC") > 3:
        erros.append("(i) certa desequilibrada entre A, B e C")

    tot = sum(por_livro.values())
    n_at = sum(n for l, n in por_livro.items() if l in AT)
    print()
    print("Distribuicao: AT=%d, NT=%d, livros diferentes=%d" % (n_at, tot - n_at, len(por_livro)))
    for l in LIVROS:
        if por_livro[l]:
            print("   %-18s %d" % (l, por_livro[l]))
    if len(por_livro) < 40:
        erros.append("menos de 40 livros diferentes")
    for l in LIMITE_10:
        if por_livro[l] > 10:
            erros.append("%s passa de 10 perguntas" % l)

    for nome in ["LEIA-ME.md", os.path.join("perguntas", "lote-01.md"), os.path.join("perguntas", "lote-01.json")]:
        p = os.path.join(RAIZ, nome)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                if re.search(r"crian[cç]a", f.read(), re.I):
                    erros.append("%s contem a palavra proibida" % nome)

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
