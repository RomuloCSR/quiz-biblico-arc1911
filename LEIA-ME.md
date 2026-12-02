# Quiz Bíblico ARC-1911 — Lote 1

Perguntas e respostas para o crente passar o tempo e crescer no conhecimento bíblico. Ainda não é o app: aqui estão só as perguntas.

## Objetivo (palavras do dono)

"O projeto QUIZ é para com foco no leitor sem tempo. fraco de leitura e aproveitar o QUIZ para crescer em conhecimento e raciocínio e motivar a leitura da Bíblia."

Por isso cada pergunta é curta, com uma ideia só, e faz pensar. O campo `aprendizado` termina com um convite para ler a passagem inteira (ex.: "Leia Gênesis 22:1-19.").

## Regras seguidas

- Público: crente leigo, com pouca prática de leitura. Modo único (um só nível).
- Linguagem da Bíblia ARC-1911 versão 11/2026: nomes e palavras como estão em `C:\Users\Shalom\Documents\Biblia-ARC1911-atualizada-txt` (ex.: Aarão, Jabes, Susan, caridade, bicha, figueira brava).
- 4 opções; a D é sempre "Nenhuma das respostas acima". A D é a certa em 17 de 100 (cerca de 1 em 6).
- Toda pergunta vem de uma história ⭐ de `C:\Users\Shalom\Documents\Histórias-Bíblicas-txt`, e o versículo fica dentro do trecho dela.
- O campo `texto` é copiado pelo script do arquivo ARC-1911 (kernel 2026-12-01), letra por letra. Nenhuma outra versão.
- Sem temas pesados, sem polêmica e sem especulação. Nas 5 histórias com aviso ⚠ (Mar Vermelho, mãos de Moisés, chamado de Samuel, Jó perde tudo, ovelhas e bodes), a pergunta segue o aviso: fica só no texto e no ponto bom da história.

## Arquivos

- `perguntas\lote-01.json`: as 100 perguntas (para o app).
- `perguntas\lote-01.md`: as mesmas, para leitura e revisão.
- `scripts\montar_lote01.py`: gera o JSON e o MD (o texto bíblico vem do arquivo ARC).
- `scripts\conferir.py`: confere tudo. Resultado em `conferencia-lote-01.txt`.
- `scripts\arc1911.py`: lê o texto ARC e as histórias ⭐.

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

1. A D certa em 17 de 100 (1 em 6) está bom, ou quer mais ou menos?
2. Na história "A oração de Jabez" o título usa "Jabez", mas o texto ARC diz "Jabes". Na pergunta usei "Jabes". Corrigir o título no arquivo de histórias?
3. O convite no aprendizado ficou "Leia [livro capítulo:versículos]." com o trecho da história. Prefere outro jeito, como "Leia Gênesis 22 e veja como Abraão confiou"?
4. Algumas perguntas mostram 2 versículos no texto (ex.: 1 Reis 19:11-12). Está bom, ou quer sempre 1 versículo só?
5. Palavras da ARC que o leitor talvez não conheça (bicha = víbora, boieiro, solicitude, caridade = amor): deixar assim, ou o app mostra um pequeno glossário?
6. Perguntas de número (ex.: dias do muro, idade de Josias) são boas para variar, ou prefere menos delas?
