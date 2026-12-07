# Quiz Bíblico - Passatempo Bíblico

## 📥 [BAIXAR O APLICATIVO PARA ANDROID (toque aqui)](https://github.com/RomuloCSR/quiz-biblico-celular-android-apk/releases/latest/download/QuizBiblico.apk)

**Gratuito · Sem anúncios · Funciona sem internet · Sempre a versão mais nova**

<img src="app/_capturas/01-inicio-celular.png" alt="Tela inicial do Quiz Bíblico" width="230"> <img src="app/_capturas/05-resposta-certa-celular.png" alt="Resposta certa com o versículo" width="230"> <img src="app/_capturas/21-desafio-livro-claro-celular.png" alt="Placar final com o próximo desafio" width="230">

## O que é

**Sabedoria e Conhecimento** na palma da mão, para quem lê a Bíblia e quer crescer no conhecimento:

* **1.338 perguntas** dos **66 livros** da Bíblia.
* Jogue no **Geral** (Bíblia toda), no **Antigo Testamento**, no **Novo Testamento** ou **por livro**.
* Cada pergunta tem **3 respostas e uma certa**. As perguntas são sorteadas e não se repetem até acabar.
* Na dúvida, toque na **dica**: ela mostra o versículo. Depois de responder, você lê o versículo e o aprendizado.
* **Placar** no fim de cada rodada e um **próximo desafio**, sempre um pouco maior.
* Cores e modo claro ou escuro.
* **Base:** Bíblia Almeida ARC-1911 · Ver. 11/26.

## Instalar no Android em 3 passos

1. Toque em **BAIXAR O APLICATIVO** acima. O arquivo `QuizBiblico.apk` será baixado.
2. Abra o arquivo baixado (pela notificação ou pela pasta *Downloads*).
3. Se o Android pedir, toque em **Configurações** → **Permitir desta fonte** → **Instalar**.
   Se aparecer o aviso do **Google Play Protect**, toque em **Mais detalhes** → **Instalar sem análise**.

> Já tem o aplicativo? É só baixar e instalar de novo por cima. Não precisa desinstalar.

**Indique para quem precisa:** dentro do app, toque em **Indicar o app**, ou envie este link pelo WhatsApp:

```
https://github.com/RomuloCSR/quiz-biblico-celular-android-apk/releases/latest/download/QuizBiblico.apk
```

## 💻 [BAIXAR PARA COMPUTADOR WINDOWS](https://github.com/RomuloCSR/quiz-biblico-windows-app/releases/latest/download/QuizBiblico-Windows.zip)

1. Clique com o botão direito em `QuizBiblico-Windows.zip` → **Extrair tudo** → **Extrair**.
2. Abra a pasta **QuizBiblico** e dê **2 cliques** em **QuizBiblico.exe**.
3. Se aparecer **"O Windows protegeu o computador"**: clique em **Mais informações** → **Executar assim mesmo**.

Não precisa instalar. Funciona no Windows 11 ou no Windows 10 atualizado, sem internet.

## 🐧 [BAIXAR PARA COMPUTADOR LINUX](https://github.com/RomuloCSR/quiz-biblico-aplicativo-linux/releases/latest/download/QuizBiblico-Linux.tar.gz)

1. Clique com o botão direito em `QuizBiblico-Linux.tar.gz` → **Extrair aqui**.
2. Abra a pasta **QuizBiblico** e dê **2 cliques** em **quiz-biblico** (se perguntar, **Executar**).
3. Para pôr no menu: botão direito em **instalar-menu.sh** → **Executar como programa**.
4. Se não abrir, no Terminal (uma vez só): `sudo apt install -y libwebkit2gtk-4.1-0`

Para Ubuntu 24.04 ou mais novo. Para remover: `~/.local/share/quiz-biblico-app/desinstalar.sh`

## Este aplicativo é seguro?

**Sim.** É um projeto independente, gratuito e sem fins lucrativos, com o código aberto aqui no **GitHub**.

* **Por que o Android mostra um aviso?** O Android avisa sobre qualquer aplicativo que não esteja na loja oficial (Google Play). É um aviso padrão e não quer dizer que o aplicativo tenha problema.
* **Sem internet e sem coleta de dados:** o aplicativo não pede nenhuma permissão, nem a de internet. Não há anúncios nem rastreamento. O progresso fica guardado só no seu celular.
* **Transparência:** todo o código e todas as perguntas estão abertos nesta página para qualquer pessoa conferir.

## Arquivos

Tudo o que o projeto usa está neste repositório. Nenhum programa lê pasta de fora.

**Dados e texto**
* `perguntas/livros/` - as perguntas, um arquivo por livro (66 arquivos)
* `texto/biblia-arc1911/` - o texto da Bíblia ARC-1911 versão 11/2026, um arquivo por livro (de onde sai o versículo de cada pergunta)
* `texto/historias-biblicas/` - as histórias de cada livro usadas para escolher as perguntas
* `scripts/` - programas que montam e conferem os dados das perguntas

**App**
* `app/ui/` - a tela do quiz (HTML, CSS e JavaScript, sem bibliotecas de fora)
* `app/android/` - o aplicativo Android, que abre a tela do quiz
* `app/windows/` e `app/linux/` - os aplicativos de computador, que abrem a mesma tela

**Site** (www.biblialivre.app.br/quiz-biblico/)
* `site/quiz-biblico/` - o site pronto, a pasta que vai para o servidor
* `site/scripts/` - programas que geram e conferem o site
* `site/assets/` - estilo e JavaScript próprios do site
* `site/copiado/` - lista dos livros do site da Bíblia ARC-1911 (cópia)

## Autor, colaboração e licença

* **Autor:** Romulo CSR ([github.com/RomuloCSR](https://github.com/RomuloCSR)). Veja também os aplicativos da **Bíblia Almeida ARC-1911** para Android, Windows, Linux e macOS.
* **Texto bíblico:** Almeida Revista e Corrigida (ARC-1911, Domínio Público), com atualização ortográfica e gramatical (Edição 11/2026).
* **Encontrou um erro numa pergunta?** Avise pela aba **Issues** deste repositório. Obrigado!
* **Licença do código:** GPL-3.0 (arquivo `LICENSE`).
* **Doação espontânea para a obra via PIX:** `21980934118`
