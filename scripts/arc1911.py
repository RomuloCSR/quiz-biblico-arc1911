# -*- coding: utf-8 -*-
"""Leitura do texto oficial ARC-1911 atualizada (kernel 2026-12-01).

Fonte (somente leitura): Documents/Biblia-ARC1911-atualizada-txt/NN-XXX.txt
Formato de cada linha de versiculo: 'Livro C:V texto'.
"""
import os
import re
import sys

if sys.platform.startswith("win"):
    PASTA_ARC = r"C:\Users\Shalom\Documents\Biblia-ARC1911-atualizada-txt"
else:
    PASTA_ARC = "/mnt/c/Users/Shalom/Documents/Biblia-ARC1911-atualizada-txt"

_LINHA = re.compile(r"^(.+?) (\d+):(\d+) (.*)$")
_cache = None


def carregar():
    """Devolve dict {(livro, cap, vers): texto} com todos os versiculos."""
    global _cache
    if _cache is not None:
        return _cache
    dados = {}
    for nome in sorted(os.listdir(PASTA_ARC)):
        if not re.match(r"^\d\d-[0-9A-Z]{3}\.txt$", nome):
            continue
        with open(os.path.join(PASTA_ARC, nome), encoding="utf-8-sig") as f:
            for linha in f:
                # alguns arquivos trazem marca BOM (U+FEFF) no meio; nao e letra
                linha = linha.rstrip("\r\n").replace("\ufeff", "")
                m = _LINHA.match(linha)
                if m:
                    dados[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4)
    _cache = dados
    return dados


_REF = re.compile(r"^(.+?) (\d+):(\d+)(?:-(\d+))?$")


def versiculos(ref):
    """'1 Reis 19:11-12' -> lista de (numero, texto). Erro se faltar algum."""
    m = _REF.match(ref.replace("\ufeff", "").strip())
    if not m:
        raise ValueError("referencia invalida: " + ref)
    livro, cap, ini = m.group(1), int(m.group(2)), int(m.group(3))
    fim = int(m.group(4) or ini)
    if fim < ini or fim - ini > 2:
        raise ValueError("use 1 a 3 versiculos: " + ref)
    d = carregar()
    out = []
    for v in range(ini, fim + 1):
        chave = (livro, cap, v)
        if chave not in d:
            raise KeyError("versiculo nao encontrado: %s %d:%d" % chave)
        out.append((v, d[chave]))
    return out


def texto(ref):
    """Texto oficial da referencia. Varios versiculos: '11 ... 12 ...'."""
    vs = versiculos(ref)
    if len(vs) == 1:
        return vs[0][1]
    return " ".join("%d %s" % (n, t) for n, t in vs)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    refs = []
    for a in sys.argv[1:]:
        if a.startswith("@"):
            with open(a[1:], encoding="utf-8") as f:
                refs += [l.strip() for l in f if l.strip()]
        else:
            refs.append(a)
    for r in refs:
        try:
            print(r, "=>", texto(r))
        except Exception as e:  # noqa
            print(r, "=> ERRO", e)


# ---------------- Historias de destaque (linhas com estrela) ----------------
if sys.platform.startswith("win"):
    PASTA_HIST = r"C:\Users\Shalom\Documents\Histórias-Bíblicas-txt"
else:
    PASTA_HIST = "/mnt/c/Users/Shalom/Documents/Histórias-Bíblicas-txt"

_ESTRELA = re.compile(r"^- ⭐ \*\*(.+?)\*\*\s*\|\s*Ref\.\s*([^|]+?)\s*(?:\||$)")


def numero_do_livro():
    """{'Gênesis': '01', ...} lido da primeira linha de cada arquivo ARC."""
    out = {}
    for nome in sorted(os.listdir(PASTA_ARC)):
        if re.match(r"^\d\d-[0-9A-Z]{3}\.txt$", nome):
            with open(os.path.join(PASTA_ARC, nome), encoding="utf-8-sig") as f:
                out[f.readline().strip().replace("\ufeff", "")] = nome[:2]
    return out


def estrelas(livro):
    """{titulo: (referencia abreviada, linha inteira)} das linhas com estrela."""
    num = numero_do_livro()[livro]
    out = {}
    for nome in sorted(os.listdir(PASTA_HIST)):
        if nome.startswith(num + "-") and nome.endswith(".md"):
            with open(os.path.join(PASTA_HIST, nome), encoding="utf-8-sig") as f:
                for linha in f:
                    m = _ESTRELA.match(linha.strip())
                    if m:
                        out[m.group(1).strip()] = (m.group(2).strip(), linha.strip())
    return out


def ref_por_extenso(livro, ref_abrev):
    """'Gn 22:1-19' -> 'Gênesis 22:1-19' (troca so a abreviatura do livro)."""
    m = re.match(r"^(\d?\s?[^\d\s]+)\s+(\d.*)$", ref_abrev)
    return "%s %s" % (livro, m.group(2)) if m else ref_abrev


def dentro_do_trecho(ref_abrev, cap, v_ini, v_fim):
    """True se cap:v_ini..v_fim cabe num dos trechos da referencia da historia."""
    m = re.match(r"^(\d?\s?[^\d\s]+)\s+(\d.*)$", ref_abrev)
    corpo = m.group(2) if m else ref_abrev
    cap_atual = None
    for parte in re.split(r"[;,]", corpo):
        parte = parte.strip()
        mm = re.match(r"^(?:(\d+):)?(\d+)(?:-(\d+))?$", parte)
        if not mm:
            continue
        if mm.group(1):
            cap_atual = int(mm.group(1))
        a = int(mm.group(2))
        b = int(mm.group(3) or a)
        if cap_atual == cap and a <= v_ini and v_fim <= b:
            return True
    return False


# ---------------- Abreviaturas padrao (ordem dos 66 livros) ----------------
ABREV = ("Gn Êx Lv Nm Dt Js Jz Rt 1Sm 2Sm 1Rs 2Rs 1Cr 2Cr Ed Ne Et Jó Sl Pv Ec Ct "
         "Is Jr Lm Ez Dn Os Jl Am Ob Jn Mq Na Hc Sf Ag Zc Ml Mt Mc Lc Jo At Rm 1Co "
         "2Co Gl Ef Fp Cl 1Ts 2Ts 1Tm 2Tm Tt Fm Hb Tg 1Pe 2Pe 1Jo 2Jo 3Jo Jd Ap").split()


def ref_curta(ref):
    """'Gênesis 1:31' -> 'Gn 1:31'."""
    livros = list(numero_do_livro().keys())
    m = re.match(r"^(.+) (\d+:\d+(?:-\d+)?)$", ref.strip())
    return "%s %s" % (ABREV[livros.index(m.group(1))], m.group(2))


def dica(ref):
    return "Dica: leia " + ref_curta(ref)
