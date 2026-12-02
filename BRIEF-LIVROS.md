# Brief: perguntas por livro (Quiz Bíblico ARC-1911)

Escrito em 02/12/2026 para os agentes escritores. Leia inteiro antes de começar.

## O que o dono quer (palavras dele)

- "Não importa a quantidade de perguntas. Vamos usar assim. exemplo perguntas pertinentes ao livro de Mateus. Usar um modo aleatório para as perguntas."
- "Perguntas sobre o Livro de Apocalipse. Modo aleatório só para perguntas deste livros. Ou conhecimento geral. Bíblia toda em modo aleatório."
- "O projeto QUIZ é para com foco no leitor sem tempo. fraco de leitura e aproveitar o QUIZ para crescer em conhecimento e raciocínio e motivar a leitura da Bíblia."
- "Faça as perguntas na linguagem padrão Bíblia ARC-1911 no modo versão 11/2026."
- Estrutura: "Pergunta principal. 3 respostas para múltipla escolha. Opção 4 tipo dica da resposta leia o Mt 1:1."
- "Coloque aqueles que são bons em leitura e interpretação de textos."

## A fonte é o TEXTO BÍBLICO do livro, não só as histórias

- Texto oficial (único válido): `C:\Users\Shalom\Documents\Biblia-ARC1911-atualizada-txt\NN-XXX.txt` (formato `Livro C:V texto`). LEIA O LIVRO INTEIRO que você recebeu.
- Guia opcional de temas: `C:\Users\Shalom\Documents\Histórias-Bíblicas-txt\NN-XXX.md` (linhas com ⭐ e avisos como "Tema pesado", "Evitar especular"). Respeite os avisos. Mas o livro inteiro vale: Salmos, Provérbios, profetas e cartas também têm perguntas (o que o texto diz, ensina, pede, promete; quem escreveu para quem; imagens e comparações do texto).
- Cubra o livro do começo ao fim (espalhe pelos capítulos).

## Quantas perguntas por livro

| Capítulos do livro | Perguntas |
|---|---|
| 20 ou mais | 30 |
| 6 a 19 | 20 |
| 2 a 5 | 12 |
| 1 | 6 |

## Regras de cada pergunta

1. Linguagem e nomes como no texto ARC-1911 atualizado (grafia igual ao arquivo). Frases curtas, uma ideia por pergunta, para o leitor com pouca prática. Nada de linguagem infantil. A palavra "criança" não aparece como público em nenhum arquivo.
2. Faça pensar, não só decorar: misture "quem/o que" com "por que", "o que aconteceu depois", "o que o texto ensina". No máximo 15% de perguntas de número.
3. 3 opções (A, B, C), exatamente UMA certa pelo texto. Erradas plausíveis, mas nunca também certas e nunca confusas (ex.: não usar a mãe de Moisés como errada em "quem achou Moisés"). Reparta a certa entre A, B e C.
4. `dica`: `Dica: leia <ref curta>` com abreviação padrão (Gn, Êx, Lv, Nm, Dt, Js, Jz, Rt, 1Sm, 2Sm, 1Rs, 2Rs, 1Cr, 2Cr, Ed, Ne, Et, Jó, Sl, Pv, Ec, Ct, Is, Jr, Lm, Ez, Dn, Os, Jl, Am, Ob, Jn, Mq, Na, Hc, Sf, Ag, Zc, Ml, Mt, Mc, Lc, Jo, At, Rm, 1Co, 2Co, Gl, Ef, Fp, Cl, 1Ts, 2Ts, 1Tm, 2Tm, Tt, Fm, Hb, Tg, 1Pe, 2Pe, 1Jo, 2Jo, 3Jo, Jd, Ap), apontando para o versículo que prova a resposta.
5. `versiculo`: referência exata (1 a 3 versículos). `texto`: COPIADO POR SCRIPT do arquivo ARC (nunca digitado). Use `C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911\scripts\arc1911.py` (só leia/importe; não edite).
6. `aprendizado`: até 25 palavras, só o que o texto diz, termina convidando a ler: "Leia Mateus 5 e veja ...". Sem doutrina, interpretação ou títulos que o texto não usa (ex.: "heróis da fé", "homem simples", "bom pastor" fora de João 10).
7. Sem temas pesados (suicídio, violência sexual, detalhes de morte), sem polêmica doutrinária, sem especulação. Profecias e Apocalipse: pergunte só o que o texto diz, nunca o que "significa".
8. Não copie perguntas de sites ou livros. Escreva as suas.

## Formato

Um arquivo por livro, só para os SEUS livros: `C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911\perguntas\livros\NN-XXX.json` (UTF-8), lista de objetos:

`{ "id": "MAT-001", "livro": "Mateus", "pergunta": "...", "opcoes": ["...", "...", "..."], "correta": "A"|"B"|"C", "dica": "Dica: leia Mt 1:1", "versiculo": "Mateus 1:1", "texto": "...", "aprendizado": "Leia Mateus 1 e veja ..." }`

`id` = sigla de 3 letras do arquivo (GEN, MAT, REV...) + número de 3 dígitos.

## Regras de trabalho

- Escreva SÓ os arquivos dos seus livros em `perguntas\livros\` e, se precisar, scripts seus em `scripts\agentes\<seu-nome-de-lote>\`. Não edite `lote-01.*`, `conferir.py`, `arc1911.py`, `montar_lote01.py`, LEIA-ME nem arquivos de outros livros. Outros agentes escrevem os outros livros ao mesmo tempo.
- Não faça git add, commit nem push (o assistente faz o commit no fim).
- Confira por script, antes de terminar, em cada arquivo seu: JSON válido; quantidade certa; 3 opções; 1 certa A-C; `texto` igual ao ARC letra por letra; `dica` = `versiculo`; sem perguntas repetidas; "criança" ausente.
- No fim, relate em pt-BR curto: livros feitos, quantas perguntas em cada, resultado da conferência e DÚVIDAS PARA O DONO (uma por linha). PARE.
