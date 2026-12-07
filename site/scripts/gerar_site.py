#!/usr/bin/env python3
"""Gera o site estático do Quiz Bíblico (Passatempo Bíblico) em site/quiz-biblico/.

Fontes (só leitura, todas dentro deste repositório):
  perguntas/livros/NN-XXX.json                 as 1.338 perguntas (66 livros)
  app/ui/css/estilo.css, js/sorteio.js, icone.svg   tela dos apps
  app/linux/quiz-biblico.png                   ícone em PNG
  site/copiado/livros-urls.tsv                 pastas do site da Bíblia ARC-1911 (cópia)
Nada é escrito à mão: perguntas, versículos e aprendizados saem dos JSON como estão.
A resposta certa nunca vai para o HTML; no arquivo de dados ela vai codificada (campo "c").

Uso (na pasta site/):  python3 scripts/gerar_site.py
"""
import glob
import html
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)  # pasta site/ do repositório
QUIZ = os.path.dirname(RAIZ)  # raiz do repositório
JSONS = os.path.join(QUIZ, "perguntas", "livros")
UI = os.path.join(QUIZ, "app", "ui")
TSV = os.path.join(RAIZ, "copiado", "livros-urls.tsv")
ASSETS = os.path.join(RAIZ, "assets")
SAIDA = os.path.join(RAIZ, "quiz-biblico")

BASE = "https://www.biblialivre.app.br/quiz-biblico/"
ARC = "https://www.biblialivre.app.br/biblia-almeida-arc-1911/"
EDICAO = "versão com atualização ortográfica e gramatical 11/2026"
ARC_NOME = "Bíblia Almeida ARC-1911"
GITHUB = "https://github.com/RomuloCSR"
GITHUB_QUIZ = "https://github.com/RomuloCSR/quiz-biblico-arc1911"
PIX = "21980934118"
APPS_ARC = [
    ("App Windows", "https://github.com/RomuloCSR/biblia-almeida-1911-windows-app"),
    ("Android APK", "https://github.com/RomuloCSR/biblia-almeida-1911-celular-android-apk"),
    ("App Linux", "https://github.com/RomuloCSR/biblia-almeida-arc1911-aplicativo-linux"),
]
BAIXAR = [
    ("Android", "arquivo .apk", "https://github.com/RomuloCSR/quiz-biblico-celular-android-apk/releases/latest/download/QuizBiblico.apk"),
    ("Windows", "arquivo .zip", "https://github.com/RomuloCSR/quiz-biblico-windows-app/releases/latest/download/QuizBiblico-Windows.zip"),
    ("Linux", "arquivo .tar.gz", "https://github.com/RomuloCSR/quiz-biblico-aplicativo-linux/releases/latest/download/QuizBiblico-Linux.tar.gz"),
]
CAMPOS = ["id", "livro", "pergunta", "opcoes", "correta", "dica", "versiculo", "texto", "aprendizado"]
RE_REF = re.compile(r"^(.+) (\d+):([\d,\-–]+)$")
E = html.escape


def milhar(n):
    return f"{n:,}".replace(",", ".")


def plural(n, um, varios):
    return f"{milhar(n)} {um if n == 1 else varios}"


def codigo_certo(qid, indice):
    """Mesma conta do quiz.js (indiceCerto), ao contrário."""
    return (indice + sum(ord(c) for c in qid) % 3) % 3


def ler_tsv():
    linhas = open(TSV, encoding="utf-8").read().splitlines()[1:]
    arc = {}
    for ln in linhas:
        arq, nome, pasta, pag, caps, _ = ln.split("\t")
        arc[nome] = {"slug": pasta.rstrip("/"), "pagina": pag, "caps": int(caps)}
    if len(arc) != 66:
        sys.exit("livros-urls.tsv: esperava 66 livros")
    return arc


def ler_livros(arc):
    arquivos = sorted(glob.glob(os.path.join(JSONS, "[0-9][0-9]-*.json")))
    if len(arquivos) != 66:
        sys.exit(f"esperava 66 arquivos em {JSONS}, achei {len(arquivos)}")
    livros, ids = [], set()
    for caminho in arquivos:
        m = re.match(r"^(\d\d)-([0-9A-Z]{3})\.json$", os.path.basename(caminho))
        if not m:
            sys.exit("nome inesperado: " + caminho)
        num = int(m.group(1))
        perguntas = json.load(open(caminho, encoding="utf-8"))
        nome = perguntas[0]["livro"]
        if nome not in arc:
            sys.exit(f"livro {nome!r} não está no livros-urls.tsv")
        lista, caps = [], set()
        for q in perguntas:
            falta = [c for c in CAMPOS if c not in q]
            if falta or len(q["opcoes"]) != 3 or q["correta"] not in ("A", "B", "C"):
                sys.exit(f"pergunta ruim {q.get('id')}: {falta}")
            if q["id"] in ids or q["livro"] != nome:
                sys.exit("id repetido ou livro trocado: " + q["id"])
            ids.add(q["id"])
            r = RE_REF.match(q["versiculo"])
            if not r or r.group(1) not in arc or not 1 <= int(r.group(2)) <= arc[r.group(1)]["caps"]:
                sys.exit(f"referência fora da ARC: {q['id']} {q['versiculo']}")
            if r.group(1) == nome:
                caps.add(int(r.group(2)))
            lista.append({
                "id": q["id"], "p": q["pergunta"], "o": q["opcoes"],
                "c": codigo_certo(q["id"], "ABC".index(q["correta"])),
                "d": q["dica"], "v": q["versiculo"], "t": q["texto"], "a": q["aprendizado"],
            })
        livros.append({
            "n": num, "nome": nome, "s": arc[nome]["slug"], "t": "AT" if num <= 39 else "NT",
            "q": len(lista), "perguntas": lista, "caps": sorted(caps), "arc": arc[nome],
        })
    return livros


def pag_livro(l):
    return f"quiz-de-{l['s']}.html"


# ---------------------------------------------------------------- partes comuns

def cabeca(titulo, desc, url, pre, tipo="website"):
    if len(titulo) > 50 or len(desc) > 70:
        sys.exit(f"título/descrição longos: {titulo!r} {desc!r}")
    return (
        '<!DOCTYPE html>\n<html lang="pt-BR" data-cor="padrao" data-modo="claro">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        f"<title>{E(titulo)}</title>\n"
        f'<meta name="description" content="{E(desc)}">\n'
        f'<link rel="canonical" href="{url}">\n'
        f'<meta property="og:type" content="{tipo}">\n'
        '<meta property="og:locale" content="pt_BR">\n'
        '<meta property="og:site_name" content="Quiz Bíblico">\n'
        f'<meta property="og:title" content="{E(titulo)}">\n'
        f'<meta property="og:description" content="{E(desc)}">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta property="og:image" content="{BASE}imagens/icone.png">\n'
        '<meta name="theme-color" content="#2C3E50">\n'
        f'<link rel="icon" href="{pre}imagens/icone.svg" type="image/svg+xml">\n'
        f'<link rel="icon" href="{pre}imagens/icone.png" type="image/png">\n'
        # ?v=: o navegador busca o estilo novo logo depois de cada envio (03/12/2026)
        f'<link rel="stylesheet" href="{pre}css/estilo.css?v=20261203c">\n'
        f'<script src="{pre}js/tema.js"></script>\n'
        f'<script src="{pre}js/relogio.js" defer></script>\n'
        "</head>\n"
    )


CASA = ('<svg class="simbolo" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.6 1.9 11.1a1.1 1.1 0 0 0 1.4 1.7l.9-.8V20a1.4 1.4 0 0 0 1.4 1.4h4.3v-6.2h4.2v6.2h4.3a1.4 1.4 0 0 0 1.4-1.4v-8l.9.8a1.1 1.1 0 0 0 1.4-1.7Z"/></svg>')


def topo(pre, ingles=False):
    # Link para a versão em inglês, só na página inicial, no topo azul-escuro (dono, 03/12/2026)
    link_en = (f'<a class="link-ingles" id="linkIngles" href="{pre}../bible-quiz/" hreflang="en-US" lang="en-US">'
               'English version (en-US) &rarr;</a>\n') if ingles else ""
    return (
        '<a class="pular" href="#conteudo">Pular para o conteúdo</a>\n'
        # Barra de data e hora antes do banner (PADRAO-SITES.md, item 2.1; dono, 03/12/2026)
        '<div id="data-hora" class="data-hora" aria-live="off"></div>\n'
        f'<a class="banner-arc" href="{pre}../biblia-almeida-arc-1911/">Novidade: <strong>{ARC_NOME}</strong>, '
        f"{EDICAO}. Grátis para Windows, Android e Linux. Conheça &rarr;</a>\n"
        '<header class="topo">\n'
        f'<a class="botao icone" id="btnInicio" href="{pre}index.html" aria-label="Início" title="Início">{CASA}</a>\n'
        '<div class="info">\n<p class="marca">Passatempo Bíblico</p>\n'
        '<p class="edicao"><span class="junto">Bíblia Almeida ARC-1911</span> · <span class="junto">Ver. 11/26</span></p>\n'
        '<p class="onde" id="onde">Sabedoria e Conhecimento</p>\n</div>\n'
        + link_en +
        '<button type="button" class="icone js-so" id="btnCor" title="Cor: Padrão, Azul, Vinho ou Verde" '
        'aria-label="Trocar a cor"><span class="amostra" aria-hidden="true"></span></button>\n'
        '<button type="button" class="icone js-so" id="btnTema" aria-label="Modo escuro" title="Modo claro ou escuro"></button>\n'
        f'<a class="botao icone sobre" id="btnSobre" href="{pre}sobre.html" aria-label="Sobre" title="Sobre">?</a>\n'
        "</header>\n"
    )


def rodape(pre, scripts):
    apps = "".join(
        f'<li><a class="botao contorno" href="{u}" target="_blank" rel="noopener noreferrer">{E(n)} <span aria-hidden="true">↗</span></a></li>\n'
        for n, u in APPS_ARC
    )
    js = "".join(f'<script src="{pre}{s}"></script>\n' for s in scripts)
    return (
        '<div id="aviso-copiado" class="aviso-flutuante" role="status" aria-live="polite" hidden></div>\n'
        '<footer class="rodape-site">\n'
        f'<p class="rodape-titulo">{ARC_NOME}, {EDICAO}, grátis:</p>\n'
        f'<ul class="rodape-apps">\n{apps}</ul>\n'
        f'<p><a class="botao" href="{GITHUB}" target="_blank" rel="noopener noreferrer">'
        'Veja todos os projetos no GitHub (código aberto, para conferir) <span aria-hidden="true">↗</span></a></p>\n'
        '<p class="rodape-aberto">Projeto aberto: github.com/RomuloCSR</p>\n'
        f'<p><a class="botao contorno" href="{pre}../politica-de-privacidade.html">Política de privacidade</a></p>\n'
        "</footer>\n"
        f"{js}</body>\n</html>\n"
    )


def baixar(idt):
    botoes = "".join(
        f'<li><a class="botao" href="{u}" rel="noopener">{n}<small>{E(sub)}</small></a></li>\n'
        for n, sub, u in BAIXAR
    )
    return (
        f'<section class="bloco" aria-labelledby="{idt}">\n'
        f'<h2 id="{idt}">Baixe o Quiz Bíblico grátis</h2>\n'
        "<p>Os apps têm as mesmas perguntas, funcionam sem internet e não têm anúncios.</p>\n"
        f'<ul class="baixar-apps">\n{botoes}</ul>\n'
        '<p class="nota-pequena">Android: baixe o arquivo .apk e toque para instalar.</p>\n'
        "</section>\n"
    )


SEM_JS = ('<noscript><p class="aviso sem-js">Para jogar, ative o JavaScript do navegador. '
          "Os livros, a leitura e os apps continuam abaixo.</p></noscript>\n")

TELA_QUIZ = """<section id="telaQuiz" class="tela" hidden aria-labelledby="pergunta">
<div class="indicador">
<span id="indicador" class="chip">Geral · 1 de 1</span>
<span id="placar" class="chip placar">Acertos: 0 de 0</span>
</div>
<p id="aviso" class="aviso" hidden></p>
<p id="livroDaPergunta" class="livro-da-pergunta" hidden></p>
<h1 id="pergunta" class="pergunta" tabindex="-1">Pergunta</h1>
<div class="opcoes" id="opcoes" role="group" aria-label="Respostas"></div>
<button type="button" class="botao contorno dica" id="btnDica" aria-expanded="false" aria-controls="caixaDica">&#128161; <span id="textoDica">Dica</span></button>
<div id="caixaDica" class="caixa versiculo" hidden>
<p class="ref" id="dicaRef"></p>
<p class="verso" id="dicaTexto"></p>
<p class="nota">A dica não é a resposta e não tira ponto.</p>
<a class="botao contorno ler-arc" id="dicaArc" href="ARC" target="_blank" rel="noopener" hidden>Ler o capítulo</a>
</div>
<div id="resultado" class="resultado" hidden>
<p id="veredito" class="veredito" role="status" tabindex="-1"></p>
<div class="caixa versiculo">
<p class="ref" id="respRef"></p>
<p class="verso" id="respTexto"></p>
<a class="botao contorno ler-arc" id="respArc" href="ARC" target="_blank" rel="noopener" hidden>Ler o capítulo</a>
</div>
<div class="caixa aprendizado">
<p class="ref">Aprendizado</p>
<p id="respAprendizado"></p>
</div>
</div>
</section>
<section id="telaFim" class="tela fim" hidden aria-labelledby="fimTitulo">
<h1 id="fimTitulo" class="titulo-grande" tabindex="-1">Resultado</h1>
<p class="fim-modo" id="fimModo"></p>
<p class="fim-numero"><span id="fimAcertos">0</span><span class="fim-de"> de <span id="fimTotal">0</span></span></p>
<p class="fim-frase" id="fimFrase"></p>
<p class="fim-msg" id="fimMsg"></p>
<div class="desafio">
<p id="fimDesafio">Próximo desafio</p>
<button type="button" class="botao grande" id="btnDesafio">Aceitar o desafio &#8250;</button>
</div>
<div class="fim-acoes">
<button type="button" class="botao grande contorno" id="btnDeNovo">Jogar de novo &#8635;</button>
<a class="botao grande contorno" id="btnOutro" href="#inicio">Voltar ao início</a>
</div>
</section>
""".replace('href="ARC"', f'href="{ARC}"')

BASE_FIXA = """<div class="base-fixa">
<div class="barra-proxima" id="barraProxima" hidden>
<button type="button" class="botao grande" id="btnProxima">Próxima pergunta &#8250;</button>
</div>
</div>
"""

INDICAR = '<button type="button" class="botao contorno indicar js-indicar js-so">&#128228; Indicar o app</button>\n'


# ---------------------------------------------------------------- páginas

def pagina_inicio(livros, total):
    pre = ""
    n_at = sum(l["q"] for l in livros if l["t"] == "AT")
    n_nt = total - n_at

    def lista(t):
        return "".join(
            f'<a class="livro" href="{l["s"]}/{pag_livro(l)}#quiz"><span class="livro-nome">{E(l["nome"])}</span>'
            f'<span class="livro-qtd">{plural(l["q"], "pergunta", "perguntas")}</span>'
            f'<span class="livro-feito" data-num="{l["n"]}" hidden></span></a>\n'
            for l in livros if l["t"] == t
        )
    desc = f"Quiz Bíblico grátis: {milhar(total)} perguntas dos 66 livros, com dica e versículo."
    if len(desc) > 70:
        desc = f"Quiz Bíblico: {milhar(total)} perguntas dos 66 livros, com dica e versículo."
    return (
        cabeca("Quiz Bíblico | Passatempo Bíblico ARC-1911", desc, BASE, pre)
        + "<body>\n" + topo(pre, ingles=True)
        + '<main id="conteudo" tabindex="-1">\n'
        + '<section id="telaInicio" class="tela" aria-labelledby="tituloInicio">\n'
        + '<h1 id="tituloInicio" class="titulo-grande">Quiz Bíblico</h1>\n'
        + '<p class="explica">Perguntas sorteadas, 3 respostas e uma certa. Na dúvida, toque na dica e leia o versículo.</p>\n'
        + SEM_JS
        + '<div class="modos">\n'
        + f'<a class="modo" href="#quiz/geral"><span class="modo-nome">Geral</span><span class="modo-sub">Bíblia toda · {plural(total, "pergunta", "perguntas")}</span></a>\n'
        + f'<a class="modo" href="#quiz/at"><span class="modo-nome">Antigo Testamento</span><span class="modo-sub">Gênesis a Malaquias · {plural(n_at, "pergunta", "perguntas")}</span></a>\n'
        + f'<a class="modo" href="#quiz/nt"><span class="modo-nome">Novo Testamento</span><span class="modo-sub">Mateus a Apocalipse · {plural(n_nt, "pergunta", "perguntas")}</span></a>\n'
        + '<a class="modo contorno" href="#livros"><span class="modo-nome">Por livro</span><span class="modo-sub">Escolha um dos 66 livros</span></a>\n'
        + "</div>\n" + INDICAR
        + '<section class="bloco" aria-labelledby="t-passatempo">\n'
        + '<h2 id="t-passatempo">Passatempo Bíblico: Sabedoria e Conhecimento</h2>\n'
        + f"<p>São {milhar(total)} perguntas dos 66 livros da Bíblia, para crescer no conhecimento e motivar a leitura. "
        + f"A base é a {ARC_NOME}, {EDICAO}.</p>\n"
        + "<p>Cada pergunta tem 3 respostas e uma certa. Depois de responder, aparecem o versículo e um aprendizado. "
        + "O seu progresso fica guardado neste aparelho.</p>\n"
        + f'<div class="botoes"><a class="botao contorno" href="{pre}../biblia-almeida-arc-1911/">Ler a Bíblia ARC-1911</a></div>\n'
        + "</section>\n"
        + baixar("t-baixar")
        + "</section>\n"
        + '<section id="telaLivros" class="tela" aria-labelledby="tituloLivros">\n'
        + '<h2 id="tituloLivros" class="titulo-grande">Por livro</h2>\n'
        + '<p class="explica">Toque num livro para começar.</p>\n'
        + f'<h2 class="secao">Antigo Testamento <span class="secao-qtd">39 livros</span></h2>\n<div class="livros">\n{lista("AT")}</div>\n'
        + f'<h2 class="secao">Novo Testamento <span class="secao-qtd">27 livros</span></h2>\n<div class="livros">\n{lista("NT")}</div>\n'
        + "</section>\n"
        + TELA_QUIZ + "</main>\n" + BASE_FIXA
        + rodape(pre, ["dados/livros.js", "dados/todas.js", "js/sorteio.js", "js/quiz.js"])
    )


def pagina_livro(l):
    pre = "../"
    nome, n = l["nome"], l["q"]
    url = f"{BASE}{l['s']}/{pag_livro(l)}"
    titulo = f"Quiz de {nome} | Quiz Bíblico ARC-1911"
    if len(titulo) > 50:
        titulo = f"Quiz de {nome} | Quiz Bíblico"
    pn = plural(n, "pergunta", "perguntas")
    desc = f"Quiz de {nome}: {pn} da Bíblia ARC-1911, com dica e versículo."
    if len(desc) > 70:
        desc = f"Quiz de {nome}: {pn}, com dica e versículo da ARC-1911."
    if len(desc) > 70:
        desc = f"Quiz de {nome}: {pn} com dica e versículo."
    arc_livro = f"{ARC}{l['s']}/{l['arc']['pagina']}"
    caps = "".join(
        f'<li><a class="botao contorno" href="{ARC}{l["s"]}/{l["s"]}{c}.html" target="_blank" rel="noopener" '
        f'title="Ler {E(nome)} {c} na Bíblia ARC-1911">{c}</a></li>\n'
        for c in l["caps"]
    )
    um_cap = len(l["caps"]) == 1
    return (
        cabeca(titulo, desc, url, pre)
        + f'<body data-livro="{l["n"]}">\n' + topo(pre)
        + '<main id="conteudo" tabindex="-1">\n'
        + '<section id="telaInicio" class="tela" aria-labelledby="tituloInicio">\n'
        + f'<h1 id="tituloInicio" class="titulo-grande">Quiz de {E(nome)}</h1>\n'
        + f'<p class="explica">{pn} do livro de {E(nome)}. Cada pergunta tem 3 respostas e uma certa. '
        + "Na dúvida, toque na dica e leia o versículo.</p>\n"
        + SEM_JS
        + f'<a class="botao grande js-so" href="#quiz">Começar o quiz de {E(nome)} &#8250;</a>\n'
        + INDICAR
        + '<section class="bloco" aria-labelledby="t-ler">\n'
        + f'<h2 id="t-ler">Leia {E(nome)} na Bíblia ARC-1911</h2>\n'
        + f"<p>As respostas estão no próprio texto da {ARC_NOME}, {EDICAO}. "
        + ("Leia o capítulo das perguntas:" if um_cap else "Leia os capítulos das perguntas:") + "</p>\n"
        + f'<ul class="grade-caps">\n{caps}</ul>\n'
        + f'<div class="botoes"><a class="botao contorno" href="{arc_livro}" target="_blank" rel="noopener">Abrir o livro de {E(nome)} &#8599;</a>\n'
        + f'<a class="botao contorno" href="{pre}index.html#livros">Escolher outro livro</a></div>\n'
        + "</section>\n"
        + baixar("t-baixar")
        + "</section>\n"
        + TELA_QUIZ + "</main>\n" + BASE_FIXA
        + rodape(pre, ["dados/livros.js", f"dados/livro-{l['n']:02d}.js", "js/sorteio.js", "js/quiz.js"])
    )


def pagina_sobre(total):
    # Estilo do "Sobre o Projeto" dos apps (app/ui/index.html, #sobre), como página.
    pre = ""
    return (
        cabeca("Sobre | Quiz Bíblico ARC-1911", "Sobre o Quiz Bíblico: projeto aberto, apps grátis e contribuições.", BASE + "sobre.html", pre)
        + "<body>\n" + topo(pre)
        + '<main id="conteudo" tabindex="-1">\n<section class="tela sobre-pagina" aria-labelledby="tituloSobre">\n'
        + '<h1 id="tituloSobre">Sobre o Projeto</h1>\n'
        + "<p><strong>Passatempo Bíblico · Quiz Bíblico</strong><br>Sabedoria e Conhecimento</p>\n"
        + f'<p class="edicao-sobre">Base: {ARC_NOME}, {EDICAO}.</p>\n'
        + "<ul>\n"
        + f"<li>{milhar(total)} perguntas dos 66 livros, com dica e versículo.</li>\n"
        + "<li>Jogue aqui no site ou baixe o app grátis (Android, Windows e Linux).</li>\n"
        + "<li>Os apps funcionam sem internet.</li>\n"
        + "<li>Sem anúncios e sem rastreamento.</li>\n"
        + "<li>Para crescer no conhecimento e motivar a leitura da Bíblia.</li>\n"
        + "</ul>\n"
        + "<p>Projeto aberto e contribuições:<br>github.com/RomuloCSR</p>\n"
        + f"<p>Doação espontânea para a obra via PIX: {PIX}</p>\n"
        + '<div class="botoes">\n' + INDICAR.replace("indicar js-indicar", "js-indicar").replace("botao contorno", "botao")
        + f'<a class="botao" href="{GITHUB_QUIZ}" target="_blank" rel="noopener noreferrer">Abrir GitHub</a>\n'
        + '<a class="botao contorno" href="index.html">Voltar ao início</a>\n</div>\n'
        + baixar("t-baixar")
        + "</section>\n</main>\n"
        + rodape(pre, ["dados/livros.js", "js/quiz.js"])
    )


def pagina_redir(destino, canonico, rotulo):
    """index.html mínimo de pasta: abrir a pasta leva à página certa (sem 403, sem lista). Fora do sitemap."""
    return (
        '<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{E(rotulo)}</title>\n"
        '<meta name="robots" content="noindex">\n'
        f'<link rel="canonical" href="{canonico}">\n'
        f'<meta http-equiv="refresh" content="0; url={destino}">\n'
        "</head>\n<body>\n"
        f'<p><a href="{destino}">{E(rotulo)}</a></p>\n'
        "</body>\n</html>\n"
    )


def sitemap(urls):
    corpo = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{corpo}</urlset>\n")


def gravar(rel, texto):
    caminho = os.path.join(SAIDA, rel)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "wb") as fh:
        fh.write(texto.encode("utf-8"))


def ler(caminho):
    return open(caminho, "rb").read().decode("utf-8-sig").replace("\r\n", "\n")


def js_dados(obj_js):
    return ("/* Gerado por scripts/gerar_site.py a partir de Quiz-Biblia-ARC1911/perguntas/livros/*.json. "
            "Não edite à mão. */\n" + obj_js)


def main():
    arc = ler_tsv()
    livros = ler_livros(arc)
    total = sum(l["q"] for l in livros)
    if os.path.isdir(SAIDA):
        shutil.rmtree(SAIDA)
    os.makedirs(SAIDA)

    # css: o estilo da tela dos apps + as partes do site
    gravar("css/estilo.css", ler(os.path.join(UI, "css", "estilo.css")).rstrip("\n") + "\n\n" + ler(os.path.join(ASSETS, "css", "site.css")))
    gravar("js/sorteio.js", ler(os.path.join(UI, "js", "sorteio.js")))
    gravar("js/tema.js", ler(os.path.join(ASSETS, "js", "tema.js")))
    gravar("js/relogio.js", ler(os.path.join(ASSETS, "js", "relogio.js")))
    gravar("js/quiz.js", ler(os.path.join(ASSETS, "js", "quiz.js")))
    gravar("imagens/icone.svg", ler(os.path.join(UI, "icone.svg")))
    shutil.copyfile(os.path.join(QUIZ, "app", "linux", "quiz-biblico.png"), os.path.join(SAIDA, "imagens", "icone.png"))

    # dados
    meta = [{k: l[k] for k in ("n", "nome", "s", "t", "q")} for l in livros]
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    gravar("dados/livros.js", js_dados(
        f"window.QUIZ = window.QUIZ || {{p: {{}}}};\nQUIZ.total = {total};\nQUIZ.livros = {dump(meta)};\n"))
    gravar("dados/todas.js", js_dados("".join(f"QUIZ.p[{l['n']}] = {dump(l['perguntas'])};\n" for l in livros)))
    for l in livros:
        gravar(f"dados/livro-{l['n']:02d}.js", js_dados(f"QUIZ.p[{l['n']}] = {dump(l['perguntas'])};\n"))

    for sub in ("css", "js", "imagens", "dados"):
        gravar(f"{sub}/index.html", pagina_redir("../index.html", BASE, "Quiz Bíblico"))

    urls = [BASE, BASE + "sobre.html"]
    gravar("index.html", pagina_inicio(livros, total))
    gravar("sobre.html", pagina_sobre(total))
    for l in livros:
        gravar(f"{l['s']}/{pag_livro(l)}", pagina_livro(l))
        gravar(f"{l['s']}/index.html", pagina_redir(pag_livro(l), f"{BASE}{l['s']}/{pag_livro(l)}", f"Quiz de {l['nome']}"))
        urls.append(f"{BASE}{l['s']}/{pag_livro(l)}")
    gravar("sitemap.xml", sitemap(urls))
    print(f"livros=66 perguntas={total} paginas={len(urls)} saida={SAIDA}")


if __name__ == "__main__":
    main()
