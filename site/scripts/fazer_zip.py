#!/usr/bin/env python3
"""Cria o zip para extrair em public_html: contém a pasta quiz-biblico/.
Usa '/' nos nomes (o Compress-Archive do PowerShell 5.1 grava '\\', que dá problema no Linux do servidor).
Uso (na pasta site/): python3 scripts/fazer_zip.py [destino.zip]   (padrão: site/_docs/quiz-biblico-site-AAAA-MM-DD.zip)"""
import datetime
import os
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = RAIZ  # a pasta quiz-biblico/ fica direto em site/
PASTA = "quiz-biblico"
hoje = datetime.date.today().isoformat()
destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, "_docs", f"quiz-biblico-site-{hoje}.zip")

os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
n = 0
with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for d, subs, fs in os.walk(os.path.join(SITE, PASTA)):
        subs.sort()
        for f in sorted(fs):
            p = os.path.join(d, f)
            z.write(p, os.path.relpath(p, SITE).replace(os.sep, "/"))
            n += 1
with zipfile.ZipFile(destino) as z:
    ruins = [i for i in z.namelist() if not i.startswith(PASTA + "/") or "\\" in i]
    erro = z.testzip()
print(f"{destino}: {n} arquivos, {os.path.getsize(destino)/1024/1024:.2f} MB, nomes ruins={len(ruins)}, testzip={erro}")
