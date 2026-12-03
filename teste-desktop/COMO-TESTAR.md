# Quiz Bíblico — como testar no computador (versão de teste)

Isto é só um **teste**. Ainda não está no GitHub para o público.

Arquivos (na pasta `Documentos\Quiz-Biblia-ARC1911\teste-desktop\`):

| Arquivo | SHA-256 |
|---|---|
| `QuizBiblico-Windows-teste.zip` | `2962ef6abdd1b31286f870252a236f745b8422110b382b31a292948f6f6b6773` |
| `QuizBiblico-Linux-teste.tar.gz` | `415f5e805bb1932098daf6b8f629c6bb6f6b34b533599d238d03ca932d3acf30` |

## Windows (3 passos)

1. Clique com o botão direito em `QuizBiblico-Windows-teste.zip` → **Extrair tudo** → **Extrair**.
2. Abra a pasta **QuizBiblico** e dê **2 cliques** em **QuizBiblico.exe**.
3. Se aparecer **"O Windows protegeu o computador"**: clique em **Mais informações** →
   **Executar assim mesmo**.

Não precisa instalar. O progresso fica guardado no computador (pasta `%LOCALAPPDATA%\QuizBiblico`).

## Linux (Ubuntu 24.04 ou mais novo)

1. Clique com o botão direito em `QuizBiblico-Linux-teste.tar.gz` → **Extrair aqui**.
2. Abra a pasta **QuizBiblico** e dê **2 cliques** em **quiz-biblico** (se perguntar, **Executar**).
3. Para pôr no menu: botão direito em **instalar-menu.sh** → **Executar como programa**.
   Depois procure **Quiz Bíblico** no menu.
4. Se não abrir, no Terminal (uma vez só, pede a senha):
   `sudo apt install -y libwebkit2gtk-4.1-0`

Para remover do menu: no Terminal, `~/.local/share/quiz-biblico-app/desinstalar.sh`.

## O que testar

- [ ] A janela abre com o título **Quiz Bíblico** e o ícone novo (livro com **?**).
- [ ] **Geral**, **Antigo Testamento**, **Novo Testamento** e **Por livro**.
- [ ] **Dica**, resposta **certa** (verde) e **errada** (vermelha), **Próxima pergunta**.
- [ ] Termine um livro pequeno (ex.: **3 João**): placar final e **Aceitar o desafio**.
- [ ] **Cores** (bolinha) e **claro/escuro** (lua / sol).
- [ ] **Indicar o app**: aparece "Copiado!". Cole (Ctrl+V) no WhatsApp Web ou no e-mail.
- [ ] **Sobre** (botão ?) → **Abrir GitHub** abre no navegador do computador.
- [ ] Aumente e diminua a janela: a tela se ajusta.
- [ ] **Feche e abra de novo**: cor, modo, ponto onde parou e livros terminados continuam.
- [ ] Funciona **sem internet**.

Mande os prints do que achar estranho para os próximos ajustes.
