# Quiz Bíblico ARC-1911 — Lote 1

Perguntas e respostas para o crente passar o tempo e crescer no conhecimento bíblico. Ainda não é o app: aqui estão só as perguntas.

## Objetivo (palavras do dono)

"O projeto QUIZ é para com foco no leitor sem tempo. fraco de leitura e aproveitar o QUIZ para crescer em conhecimento e raciocínio e motivar a leitura da Bíblia."

"vamos produzir algo bom, simples e que agregue conhecimento."

## Estrutura (decisão do dono)

"Estrutura Pergunta principal. 3 respostas para múltipla escolha. Opção 4 tipo dica da resposta leia o Mt 1:1."

- Pergunta principal, curta, uma ideia só.
- 3 respostas (A, B, C). Exatamente uma é a certa. A certa está equilibrada: A=34, B=33, C=33.
- Botão de dica, campo `dica`: "Dica: leia At 16:14" (abreviação padrão). Ao tocar, o app mostra o `texto` do versículo. A dica não é resposta e não tira ponto.
- `aprendizado`: uma frase curta que convida a ler o capítulo, ex.: "Leia Gênesis 22 e veja como Abraão confiou em Deus." (até 25 palavras).

## Regras seguidas

- Público: o leitor da Bíblia, o crente leigo com pouca prática de leitura. Modo único (um só nível).
- Linguagem da Bíblia ARC-1911 versão 11/2026: nomes e palavras como estão em `C:\Users\Shalom\Documents\Biblia-ARC1911-atualizada-txt` (ex.: Aarão, Abihu, Jabes, Susan, caridade, bicha, figueira brava).
- O campo `texto` é copiado pelo script do arquivo ARC-1911 (kernel 2026-12-01), letra por letra. Nenhuma outra versão.
- Toda pergunta vem de uma história ⭐ de `C:\Users\Shalom\Documents\Histórias-Bíblicas-txt`, e o versículo fica dentro do trecho dela.
- Sem temas pesados, sem polêmica e sem especulação. Nas 5 histórias com aviso ⚠ (Mar Vermelho, mãos de Moisés, chamado de Samuel, Jó perde tudo, ovelhas e bodes), a pergunta segue o aviso e fica só no ponto bom do texto.
- As opções erradas de todas as 100 perguntas foram revistas à mão: nenhuma também está certa. Quando a errada usa palavras do versículo, é porque o próprio versículo a nega (ex.: "rasgai o vosso coração, e não os vestidos").

## Decisões do assistente (o dono delegou)

- Palavras difíceis da ARC ficam como estão (sem glossário agora).
- Perguntas de número: só 5 no lote (Naamã 7 vezes, Josias 8 anos, muro em 52 dias, Jonas 3 dias, 5 pães e 2 peixinhos). As outras viraram perguntas de raciocínio.
- "Jabez" (título da história) x "Jabes" (texto ARC): a pergunta usa "Jabes". A pasta Histórias-Bíblicas-txt não foi editada.
- 2 versículos no `texto` quando a resposta precisa dos dois.

## Revisão GPT 02/12/2026: 12 ajustes aplicados

Revisor independente (GPT): APROVADO COM AJUSTES (88 OK, 4 ERROS, 8 DÚVIDAS). Aplicadas as 12 sugestões: L01-005, 013, 034, 036, 041, 047, 049, 050, 054, 060, 092, 094. Lista em `C:\Users\Shalom\Documents\Quiz-Biblia-ARC1911-revisao-gpt\problemas.csv`.

## Arquivos

- `perguntas\lote-01.json`: as 100 perguntas (para o app).
- `perguntas\lote-01.md`: as mesmas, para leitura e revisão.
- `scripts\montar_lote01.py`: gera o JSON e o MD (o texto bíblico vem do arquivo ARC).
- `scripts\conferir.py`: confere tudo. Resultado em `conferencia-lote-01.txt`.
- `scripts\arc1911.py`: lê o texto ARC, as histórias ⭐ e as abreviações.

Para refazer (no WSL Ubuntu):

```
cd /mnt/c/Users/Shalom/Documents/Quiz-Biblia-ARC1911
python3 scripts/montar_lote01.py
python3 scripts/conferir.py > conferencia-lote-01.txt
```

## Quantas por livro (100 perguntas, 55 livros)

Antigo Testamento (55): Gênesis 4, Êxodo 5, Levítico 1, Números 2, Deuteronômio 1, Josué 2, Juízes 1, Rute 1, 1 Samuel 3, 2 Samuel 1, 1 Reis 3, 2 Reis 3, 1 Crônicas 1, 2 Crônicas 1, Esdras 1, Neemias 2, Ester 1, Jó 2, Salmos 3, Provérbios 2, Eclesiastes 1, Isaías 1, Jeremias 1, Lamentações 1, Ezequiel 1, Daniel 2, Joel 1, Amós 1, Jonas 1, Miqueias 1, Habacuque 1, Ageu 1, Zacarias 1, Malaquias 1.

Novo Testamento (45): Mateus 5, Marcos 4, Lucas 6, João 5, Atos 5, Romanos 2, 1 Coríntios 2, 2 Coríntios 1, Gálatas 1, Efésios 1, Filipenses 1, Colossenses 1, 1 Tessalonicenses 1, 1 Timóteo 1, 2 Timóteo 1, Filemom 1, Hebreus 2, Tiago 2, 1 Pedro 1, 1 João 1, Apocalipse 1.

## DÚVIDAS PARA O DONO

Nenhuma aberta neste lote. As dúvidas do lote anterior foram decididas pelo assistente, como o dono delegou (ver acima).
