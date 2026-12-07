#!/usr/bin/env python3
"""Confere o site gerado (site/quiz-biblico/). Saída: _docs/verificacao.txt

1. Perguntas: dados/todas.js e dados/livro-NN.js = perguntas/livros/*.json, campo a campo
   (byte a byte), com a resposta certa decodificada igual à "correta" da fonte.
2. Links internos (href/src relativos e âncoras): 0 quebrados. Links para fora da pasta listados.
3. Links para o site da Bíblia ARC-1911: os do HTML e os que o quiz.js monta a partir de cada
   "versiculo", conferidos contra site/copiado/livros-urls.tsv. Com --online, também confere no
   endereço público (biblialivre.app.br) que cada página ARC e o bible-quiz existem; sem --online
   esse item é pulado com aviso.

Uso (na pasta site/):  python3 scripts/verificar_site.py [--online]
4. <title> (<= 50) e description (<= 70) únicos; canonical; sitemap = canonical.
5. Nenhuma resposta exposta: a palavra "correta" não aparece em nenhum arquivo, e nenhum texto de
   resposta certa nem de pergunta aparece no HTML.
6. Pastas com index.html (noindex, refresh); sem dependência externa; sem a palavra "criança";
   menção à ARC-1911 com "versão com atualização ortográfica e gramatical 11/2026" em toda página.
"""
import glob
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)  # pasta site/ do repositório
JSONS = os.path.join(os.path.dirname(RAIZ), "perguntas", "livros")
TSV = os.path.join(RAIZ, "copiado", "livros-urls.tsv")
SITE = os.path.join(RAIZ, "quiz-biblico")
ONLINE = "--online" in sys.argv[1:]
# o que pode ficar em site/ ao lado de quiz-biblico/ (não vai para o servidor)
FORA_DO_ENVIO = {"scripts", "assets", "copiado", "_docs", ".gitignore", ".gitattributes", "LEIA-ME.md"}
BASE = "https://www.biblialivre.app.br/quiz-biblico/"
SERVIDOR = "https://www.biblialivre.app.br/"
ARC = "https://www.biblialivre.app.br/biblia-almeida-arc-1911/"
EDICAO = "versão com atualização ortográfica e gramatical 11/2026"
BAIXAR = [
    "https://github.com/RomuloCSR/quiz-biblico-celular-android-apk/releases/latest/download/QuizBiblico.apk",
    "https://github.com/RomuloCSR/quiz-biblico-windows-app/releases/latest/download/QuizBiblico-Windows.zip",
    "https://github.com/RomuloCSR/quiz-biblico-aplicativo-linux/releases/latest/download/QuizBiblico-Linux.tar.gz",
]


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.scripts, self.css = [], set(), [], []
        self.titulo = self.desc = self.canon = self.refresh = None
        self.noindex = False
        self.texto = []
        self._t = False

    def handle_starttag(self, tag, at):
        a = dict(at)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canon = a.get("href")
        else:
            for k in ("href", "src"):
                if k in a:
                    self.links.append(a[k])
        if tag == "script" and "src" in a:
            self.scripts.append(a["src"])
        if tag == "link" and a.get("rel") == "stylesheet":
            self.css.append(a.get("href"))
        if tag == "meta" and a.get("name") == "robots" and "noindex" in a.get("content", ""):
            self.noindex = True
        if tag == "meta" and (a.get("http-equiv") or "").lower() == "refresh":
            self.refresh = a.get("content", "").split("url=", 1)[-1]
            self.links.append(self.refresh)
        if tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content")
        if tag == "title":
            self._t = True; self.titulo = ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._t = False

    def handle_data(self, d):
        if self._t:
            self.titulo += d
        self.texto.append(d)


def ler_dados_js(caminho):
    """QUIZ.p[N] = [...]; -> {N: [...]}"""
    out = {}
    for ln in open(caminho, encoding="utf-8").read().splitlines():
        m = re.match(r"^QUIZ\.p\[(\d+)\] = (\[.*\]);$", ln)
        if m:
            out[int(m.group(1))] = json.loads(m.group(2))
    return out


def no_ar(urls):
    """Confere no endereço público que cada URL responde 200. Devolve a lista das que falharam."""
    from concurrent.futures import ThreadPoolExecutor
    from urllib.request import Request, urlopen

    def um(u):
        erro = "sem 200"
        for metodo in ("HEAD", "GET"):
            try:
                with urlopen(Request(u, method=metodo, headers={"User-Agent": "verificar_site.py"}), timeout=30) as r:
                    if r.status == 200:
                        return None
            except Exception as e:  # noqa
                erro = str(e)
        return f"{u} ({erro})"

    with ThreadPoolExecutor(8) as ex:
        return [r for r in ex.map(um, sorted(urls)) if r]


def indice_certo(q):
    return (q["c"] - sum(ord(c) for c in q["id"]) % 3 + 3) % 3


def main():
    rel, falhas = [], []

    def dizer(s=""):
        print(s); rel.append(s)

    def falhou(s):
        falhas.append(s); dizer("  FALHA: " + s)

    # ---------- fonte ----------
    fonte = {}
    for arq in sorted(glob.glob(os.path.join(JSONS, "[0-9][0-9]-*.json"))):
        fonte[int(os.path.basename(arq)[:2])] = json.load(open(arq, encoding="utf-8"))
    n_fonte = sum(len(v) for v in fonte.values())
    dizer(f"Fonte: {n_fonte} perguntas em {len(fonte)} livros ({JSONS})")
    tsv = {}
    for ln in open(TSV, encoding="utf-8").read().splitlines()[1:]:
        _, nome, pasta, pag, caps, _ = ln.split("\t")
        tsv[nome] = (pasta.rstrip("/"), pag, int(caps))
    validos = set()
    for slug, pag, caps in tsv.values():
        validos.add(f"{slug}/{pag}")
        validos.update(f"{slug}/{slug}{c}.html" for c in range(1, caps + 1))

    # ---------- 1. perguntas ----------
    dizer("")
    dizer("1. Perguntas no site x fonte")
    meta_txt = open(os.path.join(SITE, "dados", "livros.js"), encoding="utf-8").read()
    total_meta = int(re.search(r"QUIZ\.total = (\d+);", meta_txt).group(1))
    meta = json.loads(re.search(r"QUIZ\.livros = (\[.*\]);", meta_txt).group(1))
    todas = ler_dados_js(os.path.join(SITE, "dados", "todas.js"))
    por_livro = {}
    for n in range(1, 67):
        por_livro.update(ler_dados_js(os.path.join(SITE, "dados", f"livro-{n:02d}.js")))
    mapa = {"id": "id", "p": "pergunta", "o": "opcoes", "d": "dica", "v": "versiculo", "t": "texto", "a": "aprendizado"}

    def comparar(nome_arq, dados):
        dif = falt = 0
        for n, lista in fonte.items():
            site = dados.get(n, [])
            if len(site) != len(lista):
                falt += abs(len(site) - len(lista))
            for qf, qs in zip(lista, site):
                iguais = all(json.dumps(qs[k], ensure_ascii=False).encode() == json.dumps(qf[v], ensure_ascii=False).encode()
                             for k, v in mapa.items())
                if not iguais or "ABC"[indice_certo(qs)] != qf["correta"] or set(qs) != set(mapa) | {"c"}:
                    dif += 1
        n_site = sum(len(v) for v in dados.values())
        dizer(f"  {nome_arq}: {n_site} perguntas | faltando/a mais: {falt} | diferentes: {dif}")
        if n_site != n_fonte or falt or dif:
            falhou(f"{nome_arq} não bate com a fonte")
    comparar("dados/todas.js", todas)
    comparar("dados/livro-01..66.js", por_livro)
    ok_meta = total_meta == n_fonte and len(meta) == 66 and all(
        m["q"] == len(fonte[m["n"]]) and m["nome"] == fonte[m["n"]][0]["livro"] and m["s"] == tsv[m["nome"]][0] for m in meta)
    dizer(f"  dados/livros.js: total {total_meta}, 66 livros com nome, pasta e contagem certos: {ok_meta}")
    if not ok_meta:
        falhou("dados/livros.js")

    # ---------- páginas ----------
    arquivos = [os.path.join(d, f) for d, _, fs in os.walk(SITE) for f in fs]
    htmls = [p for p in arquivos if p.endswith(".html")]
    lidos = {p: Leitor() for p in htmls}
    for p, r in lidos.items():
        r.feed(open(p, encoding="utf-8").read())
    redir = {p: r for p, r in lidos.items() if r.noindex}
    paginas = {p: r for p, r in lidos.items() if p not in redir}
    relp = lambda p: os.path.relpath(p, SITE).replace(os.sep, "/")

    # ---------- 2. links internos ----------
    dizer("")
    dizer("2. Links internos")
    quebrados, fora, n_links = [], set(), 0
    for p, r in lidos.items():
        for l in r.links:
            u = urlsplit(l)
            if u.scheme or l.startswith("//"):
                continue
            n_links += 1
            alvo = os.path.normpath(os.path.join(os.path.dirname(p), unquote(u.path))) if u.path else p
            if u.path.endswith("/") or os.path.isdir(alvo):
                alvo = os.path.join(alvo, "index.html")
            if not os.path.abspath(alvo).startswith(os.path.abspath(SITE) + os.sep):
                fora.add(os.path.relpath(alvo, os.path.dirname(SITE)).replace(os.sep, "/"))
                continue
            if not os.path.isfile(alvo):
                quebrados.append(f"{relp(p)} -> {l}")
            elif u.fragment and alvo.endswith(".html") and not u.fragment.startswith(("quiz", "livros", "inicio")):
                if u.fragment not in lidos[os.path.normpath(alvo)].ids:
                    quebrados.append(f"{relp(p)} -> {l} (âncora)")
    dizer(f"  {n_links} links internos conferidos, quebrados: {len(quebrados)}")
    for q in quebrados[:20]:
        falhou(q)
    dizer("  Links para fora da pasta (ficam no servidor biblialivre.app.br): " + ", ".join(sorted(fora)))
    # bible-quiz/ = versão em inglês, no ar desde 03/12/2026 (link só na página inicial)
    esperados_fora = {"biblia-almeida-arc-1911/index.html", "bible-quiz/index.html", "politica-de-privacidade.html"}
    for f in fora - esperados_fora:
        falhou("link para fora inesperado: " + f)
    urls_fora = {SERVIDOR + (f[:-len("index.html")] if f.endswith("/index.html") else f) for f in fora & esperados_fora}

    # ---------- 3. links ARC ----------
    dizer("")
    dizer("3. Links para o site da Bíblia ARC-1911 (livros-urls.tsv)")
    arc_html, ruins = set(), []
    for p, r in lidos.items():
        for l in r.links:
            if l.startswith(ARC):
                arc_html.add(l)
                resto = l[len(ARC):]
                if resto and resto not in validos:
                    ruins.append(f"{relp(p)} -> {l}")
    arc_js, n_ref = set(), 0
    for n, lista in fonte.items():
        for q in lista:
            m = re.match(r"^(.+) (\d+):", q["versiculo"])
            n_ref += 1
            if not m or m.group(1) not in tsv:
                ruins.append(f"{q['id']} {q['versiculo']}"); continue
            slug = tsv[m.group(1)][0]
            resto = f"{slug}/{slug}{m.group(2)}.html"
            arc_js.add(resto)
            if resto not in validos:
                ruins.append(f"{q['id']} -> {resto}")
    dizer(f"  No HTML: {len(arc_html)} endereços diferentes | montados pelo quiz.js: {n_ref} referências, "
          f"{len(arc_js)} capítulos diferentes | ruins: {len(ruins)}")
    for q in ruins[:20]:
        falhou("link ARC: " + q)
    publicas = urls_fora | arc_html | {ARC + r for r in arc_js}
    if ONLINE:
        fora_do_ar = no_ar(publicas)
        dizer(f"  No ar (endereço público): {len(publicas) - len(fora_do_ar)} de {len(publicas)} respondem 200")
        for q in fora_do_ar[:20]:
            falhou("fora do ar: " + q)
    else:
        dizer(f"  AVISO: conferência no endereço público pulada ({len(publicas)} páginas ARC/bible-quiz/política). "
              "Rode com --online para conferir.")

    # ---------- 4. títulos, descrições, canonical, sitemap ----------
    dizer("")
    dizer("4. Títulos, descrições, canonical e sitemap")
    titulos, descs, prob = {}, {}, []
    for p, r in paginas.items():
        rp = relp(p)
        esperado = BASE if rp == "index.html" else BASE + rp
        if r.canon != esperado:
            prob.append(f"canonical {rp}: {r.canon}")
        titulos.setdefault(r.titulo, []).append(rp)
        descs.setdefault(r.desc, []).append(rp)
        if not r.titulo or len(r.titulo) > 50:
            prob.append(f"title > 50: {rp}")
        if not r.desc or len(r.desc) > 70:
            prob.append(f"description > 70: {rp}")
    for p, r in redir.items():
        alvo = os.path.normpath(os.path.join(os.path.dirname(p), r.refresh or ""))
        canon = BASE if alvo == os.path.join(SITE, "index.html") else BASE + relp(alvo)
        if not (relp(p).endswith("index.html") and os.path.isfile(alvo) and r.canon == canon):
            prob.append(f"index de pasta ruim: {relp(p)}")
    rep_t = [k for k, v in titulos.items() if len(v) > 1]
    rep_d = [k for k, v in descs.items() if len(v) > 1]
    maior_t = max(len(t) for t in titulos)
    maior_d = max(len(d) for d in descs)
    dizer(f"  {len(paginas)} páginas | maior title {maior_t} | maior description {maior_d} | "
          f"títulos repetidos {len(rep_t)} | descrições repetidas {len(rep_d)} | problemas {len(prob)}")
    for q in prob[:20] + rep_t + rep_d:
        falhou(str(q))
    sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    canon = sorted(r.canon for r in paginas.values())
    dizer(f"  sitemap.xml: {len(locs)} URLs, iguais aos canonical das {len(canon)} páginas: {sorted(locs) == canon}")
    if sorted(locs) != canon:
        falhou("sitemap x canonical")

    # ---------- 5. respostas ----------
    dizer("")
    dizer("5. Nenhuma resposta exposta")
    com_correta = [relp(p) for p in arquivos if not p.endswith(".png") and "correta" in open(p, encoding="utf-8").read()]
    dizer(f"  Arquivos com a palavra 'correta': {len(com_correta)} {com_correta}")
    if com_correta:
        falhou("'correta' em arquivo do site")
    textos_html = {p: html.unescape(" ".join(r.texto)) + " " + open(p, encoding="utf-8").read() for p, r in lidos.items()}
    expostas, perguntas_html, n_certas, nomes_livro = [], [], 0, []
    partes_nomes = {w for nome in tsv for w in [nome, nome.split(" ", 1)[-1]]}
    for lista in fonte.values():
        for q in lista:
            certa = q["opcoes"]["ABC".index(q["correta"])]
            n_certas += 1
            if certa in partes_nomes:
                # a resposta é o nome de um livro ("Marcos", "Timóteo"): aparece na lista de livros, não como resposta
                nomes_livro.append(f"{q['id']} '{certa}'")
            for p, t in textos_html.items():
                if certa not in partes_nomes and len(certa) >= 4 and re.search(r"(?<![\wÀ-ÿ])" + re.escape(certa) + r"(?![\wÀ-ÿ])", t):
                    expostas.append(f"{q['id']} '{certa}' em {relp(p)}")
                if q["pergunta"] in t:
                    perguntas_html.append(f"{q['id']} em {relp(p)}")
    curtas = sum(1 for lista in fonte.values() for q in lista if len(q["opcoes"]["ABC".index(q["correta"])]) < 4)
    dizer(f"  {n_certas} respostas certas procuradas nos {len(htmls)} HTML: encontradas {len(expostas)} "
          f"(respostas com menos de 4 letras, não procuradas: {curtas})")
    for q in expostas[:30]:
        dizer("    " + q)
    dizer(f"  Respostas que são nome de livro (aparecem só na lista de livros, sem marca de resposta): "
          f"{len(nomes_livro)} {', '.join(nomes_livro)}")
    dizer(f"  Perguntas escritas no HTML: {len(perguntas_html)}")
    if perguntas_html:
        falhou("pergunta no HTML")

    # ---------- 6. pastas, dependências, palavras ----------
    dizer("")
    dizer("6. Pastas, dependências e textos")
    sem_index = [os.path.relpath(d, SITE) for d, _, fs in os.walk(SITE) if "index.html" not in fs]
    dizer(f"  Pastas: {sum(1 for _ in os.walk(SITE))}, sem index.html: {len(sem_index)} {sem_index} | index de pasta (noindex): {len(redir)}")
    if sem_index:
        falhou("pasta sem index.html")
    soltos = [f for f in os.listdir(os.path.dirname(SITE)) if f != os.path.basename(SITE) and f not in FORA_DO_ENVIO]
    if soltos:
        falhou(f"arquivos soltos fora de quiz-biblico/: {soltos}")
    externos = [f"{relp(p)}: {s}" for p, r in lidos.items() for s in r.scripts + r.css if urlsplit(s).scheme or s.startswith("//")]
    dizer(f"  Scripts/CSS de fora (dependência externa): {len(externos)} {externos}")
    if externos:
        falhou("dependência externa")
    crianca = [relp(p) for p in arquivos if not p.endswith(".png") and re.search("crian[çc]a", open(p, encoding="utf-8").read(), re.I)]
    dizer(f"  Arquivos com a palavra 'criança': {len(crianca)} {crianca}")
    if crianca:
        falhou("palavra criança")
    sem_edicao = [relp(p) for p, r in paginas.items() if EDICAO not in "".join(r.texto)]
    dizer(f"  Páginas sem '{EDICAO}': {len(sem_edicao)} {sem_edicao}")
    if sem_edicao:
        falhou("página sem a menção completa da ARC")
    ini = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
    sem_baixar = [u for u in BAIXAR if u not in ini]
    js = open(os.path.join(SITE, "js", "quiz.js"), encoding="utf-8").read()
    dizer(f"  Botões de download no index: {3 - len(sem_baixar)} de 3 | no texto do Indicar: {sum(u in js for u in BAIXAR)} de 3")
    if sem_baixar or not all(u in js for u in BAIXAR):
        falhou("download")
    bom = [relp(p) for p in arquivos if open(p, "rb").read(3) == b"\xef\xbb\xbf"]
    if bom:
        falhou(f"arquivos com BOM: {bom}")

    # ---------- tamanhos ----------
    dizer("")
    total = sum(os.path.getsize(p) for p in arquivos)
    maior = sorted(((os.path.getsize(p), relp(p)) for p in arquivos), reverse=True)[:4]
    dizer(f"Arquivos: {len(arquivos)} ({len(htmls)} HTML, {len(paginas)} páginas + {len(redir)} index de pasta) | total {total/1024/1024:.2f} MB")
    dizer("Maiores: " + "; ".join(f"{n} {s/1024:.1f} KB" for s, n in maior))

    ok = not falhas and not expostas
    dizer("RESULTADO: " + ("PASSOU" if ok else f"FALHOU ({len(falhas) + (1 if expostas else 0)} problemas)"))
    os.makedirs(os.path.join(RAIZ, "_docs"), exist_ok=True)
    with open(os.path.join(RAIZ, "_docs", "verificacao.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(rel) + "\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
