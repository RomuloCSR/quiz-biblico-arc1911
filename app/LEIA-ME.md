# Quiz Bíblico ARC-1911 — tela única (HTML + CSS + JS)

Projeto: **Quiz Bíblico ARC-1911** (repositório local `C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911`).
Esta é a tela que os 3 apps vão abrir depois (Android WebView, Windows WebView2, Linux GTK WebKit).
Os apps ainda **não** foram feitos.

## Como abrir

Dê dois cliques em `C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911\app\ui\index.html`.
Abre no navegador direto do disco, sem internet e sem servidor.

## O que tem na tela

1. **Início**: topo "Passatempo Bíblico" / "Sabedoria e Conhecimento"; no corpo o título "Quiz Bíblico", a frase das regras e os botões
   Geral (1.338), Antigo Testamento (884), Novo Testamento (454) e Por livro.
2. **Por livro**: os 66 livros com o número de perguntas de cada um.
3. **Pergunta**: "Mateus · 3 de 30", a pergunta, 3 botões A, B, C (a ordem das respostas muda a
   cada vez) e o botão "💡 Dica: leia Mt 1:21", que mostra o versículo sem responder e sem tirar ponto.
4. **Depois de responder**: verde na certa, vermelho na escolhida errada, o versículo com a
   referência, o aprendizado e o botão "Próxima pergunta". Placar "Acertos: X de Y" da rodada.
5. **Sorteio sem repetir**: em cada modo, nenhuma pergunta repete até saírem todas; depois embaralha
   de novo e avisa. O progresso fica guardado no aparelho (localStorage). Se o aparelho não deixar
   guardar, o quiz funciona do mesmo jeito, só não lembra ao fechar.
6. **Base do app**: a linha amarela do topo mostra "Bíblia Almeida ARC-1911 · Versão 11/2026" em todas as
   telas. O rodapé é só uma barra fina na cor do topo. PIX e GitHub ficam no Sobre (botão ?).
7. **Cor** (botão redondo: Padrão, Azul, Vinho, Verde) e **modo claro e escuro** (botão ☽ / ☀), como no site. Sem anúncios, sem rastreamento, sem bibliotecas
   ou fontes da internet.

Visual igual ao Android APK da Bíblia: topo #2C3E50, título branco, linha amarela #F7DC6F,
botões roxos #6200EE (no escuro #BB86FC com letra preta). Respostas com 64 px de altura e letra 19 px.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `app\ui\index.html` | a tela única |
| `app\ui\css\estilo.css` | cores e tamanhos |
| `app\ui\js\tema.js` | aplica o modo claro/escuro antes de desenhar |
| `app\ui\js\sorteio.js` | sorteio sem repetir |
| `app\ui\js\quiz.js` | telas, respostas, dica, placar, Sobre |
| `app\ui\dados\perguntas.js` | as 1.338 perguntas (gerado, não editar à mão) |
| `app\ferramentas\capturas.ps1` | tira as capturas e roda o teste do sorteio |
| `app\ferramentas\teste-sorteio.html` | teste do sorteio (abre no navegador também) |
| `app\ferramentas\moldura-celular.html` | moldura 412x915 só para as capturas |
| `app\_capturas\` | capturas celular e PC + `teste-sorteio.txt` |
| `scripts\gerar_dados_ui.py` | gera `perguntas.js` a partir dos 66 JSON |
| `scripts\conferir_dados_ui.py` | confere que `perguntas.js` é igual aos 66 JSON |

## Como atualizar as perguntas

Depois de mudar qualquer `perguntas\livros\NN-XXX.json`, no PowerShell:

```
wsl --cd /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911 -e sh -c "python3 -B scripts/gerar_dados_ui.py && python3 -B scripts/conferir_dados_ui.py"
```

Tem que aparecer `RESULTADO: OK, iguais`. Para refazer capturas e teste:

```
powershell -ExecutionPolicy Bypass -File C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911\app\ferramentas\capturas.ps1
```

## Verificação feita em 02/12/2026

- Dados: 66 livros e 1.338 perguntas, iguais campo a campo aos JSON (`RESULTADO: OK, iguais`).
- Sorteio: 200 sorteios em Geral, AT, NT, Mateus e Judas, mais 2 voltas inteiras em Geral (2.677),
  também fechando e abrindo no meio: 0 repetidas antes de acabar a volta. `RESULTADO: PASSOU`
  (`app\_capturas\teste-sorteio.txt`).
- Capturas com Edge headless, celular 412x915 e PC 1360x768: início, por livro, pergunta, dica
  aberta, resposta certa, resposta errada com versículo, modo escuro (pergunta, errada, início) e Sobre.
- Não foi testado ainda dentro dos apps (WebView, WebView2, WebKitGTK), porque eles não existem.

## DÚVIDAS PARA O DONO

1. **Dica**: o versículo da dica muitas vezes já contém a resposta (ex.: Mt 1:21). Foi feito como
   você pediu ("mostra o versículo"). Fica assim, ou a dica mostra só a referência para a pessoa
   abrir a Bíblia?
2. **Título**: resolvido em 02/12/2026 (topo "Passatempo Bíblico", corpo "Quiz Bíblico").
3. **Sobre**: escrevi "Para crescer no conhecimento e motivar a leitura da Bíblia", tirado do objetivo
   que você deu. Fica, muda ou sai?
4. **Botão Abrir GitHub** leva a github.com/RomuloCSR (como no APK). O quiz vai ter repositório
   público próprio para apontar para ele?
5. **Placar**: conta só a rodada (zera ao voltar ao Início). Quer também um total guardado
   (ex.: "Mateus: 25 de 30 certas")?

## Versão 0.2 (02/12/2026)

- **Link do Indicar o app**: fica na constante `LINK_DOWNLOAD` no começo de `app\ui\js\quiz.js`.
  Hoje aponta para https://github.com/RomuloCSR/quiz-biblico-arc1911/releases/latest, que **ainda não existe**.
  Troque ali quando o repositório for criado.
- **Ícone**: desenho em `app\ui\icone.svg` (também é o favicon). O Android usa o vetor
  `app\android\app\src\main\res\drawable\ic_quiz_frente.xml` (adaptive icon) e os PNG gerados por
  `app\ferramentas\gerar-icones.ps1`.
- **Placar final** ao acabar as perguntas do modo, **Próxima** fixo na base, números dos versículos
  sobrescritos, foco sem moldura no toque, símbolos do topo maiores.
- **APK de teste**: `wsl -e bash /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911/app/android/montar-apk-teste.sh`
