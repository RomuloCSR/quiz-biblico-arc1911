# -*- coding: utf-8 -*-
"""Lote evangelhos: monta 40-MAT, 41-MRK, 42-LUK, 43-JHN.
Cada item: (pergunta, [A, B, C] na ordem final, letra_da_certa, referencia, aprendizado).
O texto e a dica vem do arquivo ARC por script (arc1911.py)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..")))
import arc1911  # noqa

SAIDA = os.path.abspath(os.path.join(AQUI, "..", "..", "..", "perguntas", "livros"))

MAT = [
 ("No começo de Mateus, Jesus Cristo é chamado filho de quem?", ["De Davi e de Abraão", "De Moisés e de Aarão", "De Elias e de Eliseu"], "A", "Mateus 1:1", "Leia Mateus 1 e veja a geração de Jesus Cristo, desde Abraão."),
 ("Por que o menino devia ser chamado JESUS?", ["Porque seria rei em Jerusalém", "Porque ele salvaria o seu povo dos seus pecados", "Porque nasceria no templo"], "B", "Mateus 1:21", "Leia Mateus 1 e veja o que o anjo disse a José sobre o nome do menino."),
 ("Em que cidade nasceu Jesus, segundo Mateus?", ["Nazaré da Galileia", "Cafarnaum", "Belém de Judeia"], "C", "Mateus 2:1", "Leia Mateus 2 e veja como os magos vieram do oriente procurar o menino."),
 ("Que dádivas os magos ofertaram ao menino?", ["Ouro, incenso e mirra", "Prata, azeite e vinho", "Pão, peixes e mel"], "A", "Mateus 2:11", "Leia Mateus 2 e veja como os magos se prostraram e adoraram o menino."),
 ("De que se alimentava João Batista no deserto?", ["De pão e azeitonas", "De gafanhotos e mel silvestre", "De peixes do Jordão"], "B", "Mateus 3:4", "Leia Mateus 3 e veja a vida simples de João e a sua pregação."),
 ("Depois do batismo de Jesus, o que disse a voz dos céus?", ["Ouvi a João, o profeta", "Preparai o caminho do Senhor", "Este é o meu Filho amado, em quem me comprazo"], "C", "Mateus 3:17", "Leia Mateus 3 e veja o que aconteceu quando Jesus foi batizado."),
 ("Tentado a fazer pão das pedras, o que Jesus respondeu?", ["Nem só de pão viverá o homem, mas de toda a palavra que sai da boca de Deus", "Ainda não é chegada a minha hora", "Dai-lhes vós de comer"], "A", "Mateus 4:4", "Leia Mateus 4 e veja como Jesus respondeu às tentações com o que está escrito."),
 ("Jesus chamou Pedro e André dizendo que os faria o quê?", ["Reis de Israel", "Pescadores de homens", "Guardas do templo"], "B", "Mateus 4:18-19", "Leia Mateus 4 e veja como Jesus chamou os primeiros discípulos junto ao mar."),
 ("No sermão do monte, Jesus disse aos discípulos: Vós sois...", ["Os donos da terra", "O fermento dos fariseus", "A luz do mundo"], "C", "Mateus 5:14", "Leia Mateus 5 e veja por que a luz não deve ficar escondida."),
 ("Segundo Jesus, o que devemos buscar primeiro?", ["O reino de Deus e a sua justiça", "As riquezas da terra", "O louvor dos homens"], "A", "Mateus 6:33", "Leia Mateus 6 e veja o que Jesus ensina sobre a ansiedade e o cuidado de Deus."),
 ("Quem escuta as palavras de Jesus e as pratica é comparado a quem?", ["Ao homem que edificou sobre a areia", "Ao homem prudente, que edificou a sua casa sobre a rocha", "Ao homem que não edificou casa"], "B", "Mateus 7:24", "Leia Mateus 7 e veja o que aconteceu às duas casas na tempestade."),
 ("Na tempestade do mar, o que Jesus fez depois de falar aos discípulos?", ["Mandou remar até a praia", "Dormiu de novo no barco", "Repreendeu os ventos e o mar, e houve grande bonança"], "C", "Mateus 8:26", "Leia Mateus 8 e veja a pergunta de Jesus aos homens de pouca fé."),
 ("Onde estava Mateus quando Jesus lhe disse: Segue-me?", ["Assentado na alfândega", "Pescando no mar", "Orando no templo"], "A", "Mateus 9:9", "Leia Mateus 9 e veja o que Mateus fez logo que ouviu Jesus."),
 ("Por que Jesus disse aos discípulos: Não temais?", ["Porque nunca seriam perseguidos", "Porque até os cabelos da cabeça estão contados, e valem mais que muitos passarinhos", "Porque eram mais fortes que todos"], "B", "Mateus 10:30-31", "Leia Mateus 10 e veja o cuidado do Pai com os seus."),
 ("O que Jesus promete aos cansados e oprimidos que vêm a ele?", ["Riqueza", "Um lugar no templo", "Alívio"], "C", "Mateus 11:28", "Leia Mateus 11 e veja o convite de Jesus a todos os cansados."),
 ("Quem Jesus chamou de meu irmão, e irmã e mãe?", ["Qualquer que fizer a vontade de seu Pai que está nos céus", "Só os que eram da sua família", "Só os doze discípulos"], "A", "Mateus 12:50", "Leia Mateus 12 e veja quem Jesus considera da sua família."),
 ("Na parábola do semeador, quem é a semente lançada em boa terra?", ["Quem ouve a palavra e logo a esquece", "Quem ouve e compreende a palavra, e dá fruto", "Quem nunca ouviu a palavra"], "B", "Mateus 13:23", "Leia Mateus 13 e veja os quatro tipos de terra da parábola."),
 ("Quanto alimento os discípulos tinham para a multidão?", ["Sete pães e alguns peixes", "Doze pães e três peixes", "Cinco pães e dois peixes"], "C", "Mateus 14:17", "Leia Mateus 14 e veja o que Jesus fez com tão pouco."),
 ("Andando sobre as águas, por que Pedro começou a afundar?", ["Sentiu o vento forte e teve medo", "A água ficou funda demais", "Jesus mandou que voltasse"], "A", "Mateus 14:30", "Leia Mateus 14 e veja o que Pedro clamou e o que Jesus fez."),
 ("O que Jesus disse à mulher cananeia que insistiu pela filha?", ["Volta outro dia", "Ó mulher! grande é a tua fé", "Não é tempo de cura"], "B", "Mateus 15:28", "Leia Mateus 15 e veja como a fé daquela mulher foi atendida."),
 ("Quando Jesus perguntou quem ele era, o que respondeu Simão Pedro?", ["Tu és Elias que voltou", "Tu és um dos profetas", "Tu és o Cristo, o Filho de Deus vivo"], "C", "Mateus 16:16", "Leia Mateus 16 e veja o que Jesus disse a Pedro depois dessa resposta."),
 ("Quem Jesus levou ao alto monte onde se transfigurou?", ["Pedro, Tiago e João", "André, Filipe e Tomé", "Mateus, Judas e Simão"], "A", "Mateus 17:1-2", "Leia Mateus 17 e veja como o rosto de Jesus resplandeceu como o sol."),
 ("Os discípulos perguntaram quem poderá salvar-se. O que Jesus disse que é possível a Deus?", ["Só as coisas pequenas", "Tudo", "Só o que os homens conseguem"], "B", "Mateus 19:26", "Leia Mateus 19 e veja a pergunta dos discípulos e a resposta de Jesus."),
 ("Segundo Jesus, para que veio o Filho do homem?", ["Para ser servido por todos", "Para ser rei de um povo só", "Não para ser servido, mas a servir, e dar a sua vida em resgate por muitos"], "C", "Mateus 20:28", "Leia Mateus 20 e veja o que Jesus ensina sobre quem quer ser o primeiro."),
 ("O que Jesus fez ao entrar no templo de Deus?", ["Expulsou os que vendiam e compravam no templo", "Ofereceu um cordeiro", "Pagou o tributo do templo"], "A", "Mateus 21:12", "Leia Mateus 21 e veja como Jesus chamou o templo de casa de oração."),
 ("Qual é o grande mandamento citado por Jesus?", ["Guardarás o sábado acima de tudo", "Amarás o Senhor teu Deus de todo o teu coração, alma e pensamento", "Darás o dízimo de tudo"], "B", "Mateus 22:37", "Leia Mateus 22 e veja também o segundo mandamento, semelhante ao primeiro."),
 ("Na parábola dos talentos, o que o senhor disse ao servo que foi fiel?", ["Devolve o que te dei", "Esconde o talento na terra", "Bem está, servo bom e fiel"], "C", "Mateus 25:21", "Leia Mateus 25 e veja o que aconteceu a cada servo."),
 ("O que Pedro fez quando se lembrou das palavras de Jesus sobre o galo?", ["Saiu dali e chorou amargamente", "Fugiu para a Galileia", "Voltou a pescar"], "A", "Mateus 26:75", "Leia Mateus 26 e veja como Jesus tinha avisado Pedro antes."),
 ("Quem foi obrigado a levar a cruz de Jesus?", ["José de Arimateia", "Simão, um homem cireneu", "Um soldado romano"], "B", "Mateus 27:32", "Leia Mateus 27 e veja o caminho de Jesus até a cruz."),
 ("O que o anjo disse às mulheres no sepulcro?", ["Ele foi levado pelos discípulos", "Esperai aqui até a tarde", "Não está aqui, porque já ressuscitou, como havia dito"], "C", "Mateus 28:6", "Leia Mateus 28 e veja o que Jesus mandou os discípulos fazerem."),
]

MRK = [
 ("Onde Jesus foi batizado por João?", ["No Jordão", "No mar da Galileia", "No tanque de Siloé"], "A", "Marcos 1:9", "Leia Marcos 1 e veja o que aconteceu quando Jesus saiu da água."),
 ("O que fizeram os pescadores quando Jesus os chamou?", ["Pediram tempo para pensar", "Deixaram logo as suas redes e o seguiram", "Voltaram para casa"], "B", "Marcos 1:17-18", "Leia Marcos 1 e veja quem foram os primeiros chamados."),
 ("Como os amigos levaram o paralítico até Jesus, por causa da multidão?", ["Esperaram a multidão sair", "Entraram pela porta dos fundos", "Descobriram o telhado e baixaram o leito"], "C", "Marcos 2:4", "Leia Marcos 2 e veja o que Jesus disse ao ver a fé deles."),
 ("Segundo Jesus, quem necessita de médico?", ["Os que estão doentes", "Os sãos", "Os sacerdotes"], "A", "Marcos 2:17", "Leia Marcos 2 e veja por que Jesus comia com os pecadores."),
 ("Quem Jesus chama de meu irmão, e minha irmã, e minha mãe?", ["Os que moram em Nazaré", "Qualquer que fizer a vontade de Deus", "Só os seus parentes"], "B", "Marcos 3:35", "Leia Marcos 3 e veja quem estava sentado ao redor de Jesus."),
 ("O que Jesus disse ao mar na tempestade?", ["Leva-nos à outra margem", "Afasta-te de nós", "Cala-te, aquieta-te"], "C", "Marcos 4:39", "Leia Marcos 4 e veja a pergunta dos discípulos depois da bonança."),
 ("Quem se prostrou aos pés de Jesus pedindo pela filha moribunda?", ["Jairo, um dos principais da sinagoga", "Um centurião romano", "Nicodemos, um fariseu"], "A", "Marcos 5:22-23", "Leia Marcos 5 e veja o que Jesus fez na casa de Jairo."),
 ("O que Jesus disse à mulher que tocou nas suas vestes?", ["Não me toques", "Filha, a tua fé te salvou; vai em paz", "Mostra-te ao sacerdote"], "B", "Marcos 5:34", "Leia Marcos 5 e veja a fé daquela mulher no meio da multidão."),
 ("Em sua terra, como o povo chamou Jesus?", ["O filho do sumo sacerdote", "O pescador de Cafarnaum", "O carpinteiro, filho de Maria"], "C", "Marcos 6:3", "Leia Marcos 6 e veja por que Jesus fez poucas maravilhas ali."),
 ("Andando sobre o mar, o que Jesus disse aos discípulos assustados?", ["Tende bom ânimo; sou eu, não temais", "Por que não remais?", "Ficai quietos no barco"], "A", "Marcos 6:50", "Leia Marcos 6 e veja o que aconteceu com o vento quando Jesus subiu ao barco."),
 ("Depois que Jesus curou o surdo, o que o povo dizia?", ["Este é João Batista", "Tudo faz bem: faz ouvir os surdos e falar os mudos", "Ele faz isto pelo poder dos homens"], "B", "Marcos 7:37", "Leia Marcos 7 e veja como Jesus curou o homem surdo."),
 ("Segundo Jesus, o que de nada aproveitaria ao homem?", ["Trabalhar e repartir com os pobres", "Orar e jejuar em segredo", "Ganhar todo o mundo e perder a sua alma"], "C", "Marcos 8:36", "Leia Marcos 8 e veja o que Jesus diz sobre segui-lo."),
 ("O que o pai do menino disse a Jesus, clamando com lágrimas?", ["Eu creio, Senhor! ajuda a minha incredulidade", "Eu não creio em nada", "Senhor, não és capaz"], "A", "Marcos 9:24", "Leia Marcos 9 e veja o que Jesus disse sobre tudo ser possível ao que crê."),
 ("Segundo Jesus, quem quiser ser o primeiro deve ser o quê?", ["O mais rico de todos", "O derradeiro de todos e o servo de todos", "O mestre de todos"], "B", "Marcos 9:35", "Leia Marcos 9 e veja do que os discípulos discutiam no caminho."),
 ("O que Bartimeu, o cego, clamava junto ao caminho de Jericó?", ["Dai-me uma esmola", "Mestre, onde moras?", "Jesus, filho de Davi! tem misericórdia de mim"], "C", "Marcos 10:46-47", "Leia Marcos 10 e veja o que Bartimeu pediu e recebeu."),
 ("O que Jesus manda fazer quando estamos orando e temos algo contra alguém?", ["Perdoar", "Parar de orar", "Esperar o outro pedir perdão"], "A", "Marcos 11:25", "Leia Marcos 11 e veja o que Jesus ensina sobre fé e oração."),
 ("Por que a pobre viúva deitou mais do que todos na arca do tesouro?", ["Porque deu muitas moedas de ouro", "Porque, da sua pobreza, deitou tudo o que tinha", "Porque deu na frente de todos"], "B", "Marcos 12:43-44", "Leia Marcos 12 e veja o que Jesus observava junto à arca do tesouro."),
 ("Em Betânia, o que a mulher fez com o vaso de alabastro?", ["Guardou-o para o sepulcro", "Vendeu-o para os pobres", "Quebrou o vaso e derramou o unguento de nardo sobre a cabeça de Jesus"], "C", "Marcos 14:3", "Leia Marcos 14 e veja como Jesus defendeu aquela mulher."),
 ("Diante da cruz, o que disse o centurião?", ["Verdadeiramente este homem era o Filho de Deus", "Este homem era um profeta qualquer", "Ninguém sabe quem ele era"], "A", "Marcos 15:39", "Leia Marcos 15 e veja o que o centurião viu diante da cruz."),
 ("Depois de ressuscitado, o que Jesus mandou os discípulos fazerem?", ["Ficar escondidos em Jerusalém", "Ir por todo o mundo e pregar o evangelho a toda a criatura", "Voltar a pescar na Galileia"], "B", "Marcos 16:15", "Leia Marcos 16 e veja como os discípulos saíram a pregar."),
]

LUK = [
 ("A quem Lucas diz escrever o seu relato, no começo do livro?", ["Ao rei Herodes", "A Pilatos", "Ao excelente Teófilo"], "C", "Lucas 1:3", "Leia Lucas 1 e veja por que Lucas escreveu tudo por sua ordem."),
 ("O que o anjo disse a Maria sobre o poder de Deus?", ["Para Deus nada será impossível", "Deus faz só o que os homens pedem", "Deus fará isto daqui a muitos anos"], "A", "Lucas 1:37", "Leia Lucas 1 e veja a resposta de Maria ao anjo."),
 ("Por que o menino Jesus foi deitado numa manjedoura?", ["Porque era costume da família", "Porque não havia lugar para eles na estalagem", "Porque os pastores pediram"], "B", "Lucas 2:7", "Leia Lucas 2 e veja quem veio visitar o menino naquela noite."),
 ("Que novas de grande alegria o anjo deu aos pastores?", ["Que o rei Herodes tinha morrido", "Que haveria fartura de pão", "Que na cidade de Davi nasceu o Salvador, que é Cristo, o Senhor"], "C", "Lucas 2:10-11", "Leia Lucas 2 e veja o que os pastores fizeram depois."),
 ("O que João mandou fazer a quem tivesse duas túnicas?", ["Repartir com o que não tem", "Vender uma delas", "Levar ao templo"], "A", "Lucas 3:11", "Leia Lucas 3 e veja o que João pediu a cada grupo que o ouvia."),
 ("Na sinagoga de Nazaré, qual livro foi dado a Jesus para ler?", ["O livro de Moisés", "O livro do profeta Isaías", "O livro dos Salmos"], "B", "Lucas 4:16-17", "Leia Lucas 4 e veja o que Jesus leu e disse naquele sábado."),
 ("Depois de trabalhar a noite toda sem nada, o que Simão disse a Jesus?", ["Não adianta lançar outra vez", "Vamos embora, Mestre", "Sobre tua palavra, lançarei a rede"], "C", "Lucas 5:5-6", "Leia Lucas 5 e veja o que aconteceu depois que Simão obedeceu."),
 ("Como Jesus ensina a tratar os outros?", ["Como vós quereis que os homens vos façam, da mesma maneira lhes fazei vós", "Tratar bem só quem nos trata bem", "Pagar o mal com o mal"], "A", "Lucas 6:31", "Leia Lucas 6 e veja o que Jesus ensina sobre amar até os inimigos."),
 ("Ao ver a viúva chorando o filho único, o que Jesus sentiu e disse?", ["Ficou indiferente e seguiu viagem", "Moveu-se de íntima compaixão e disse-lhe: Não chores", "Mandou chamar os sacerdotes"], "B", "Lucas 7:13-14", "Leia Lucas 7 e veja o que Jesus fez na cidade de Naim."),
 ("Depois de acalmar o vento e as ondas, o que Jesus perguntou aos discípulos?", ["Quem acordou primeiro?", "Por que trouxestes o barco?", "Onde está a vossa fé?"], "C", "Lucas 8:24-25", "Leia Lucas 8 e veja o espanto dos discípulos diante do que viram."),
 ("Quem lança mão do arado e olha para trás, segundo Jesus...", ["Não é apto para o reino de Deus", "Trabalha melhor", "Deve começar de novo amanhã"], "A", "Lucas 9:62", "Leia Lucas 9 e veja o que Jesus disse aos que queriam segui-lo."),
 ("Na parábola, o que o samaritano fez pelo homem ferido no caminho?", ["Passou de largo", "Atou-lhe as feridas, levou-o a uma estalagem e cuidou dele", "Chamou os guardas e foi embora"], "B", "Lucas 10:33-34", "Leia Lucas 10 e veja a pergunta: quem foi o próximo daquele homem?"),
 ("Na casa de Marta, o que Jesus disse sobre Maria?", ["Que devia ajudar a irmã na cozinha", "Que perdia o seu tempo", "Que escolheu a boa parte, a qual não lhe será tirada"], "C", "Lucas 10:42", "Leia Lucas 10 e veja onde Maria estava enquanto Marta servia."),
 ("O que Jesus ensinou sobre pedir a Deus?", ["Pedi, e dar-se-vos-á: buscai, e achareis", "Pedi uma vez só por ano", "Não peçais nada a Deus"], "A", "Lucas 11:9", "Leia Lucas 11 e veja como o Pai dá boas coisas aos que lhe pedem."),
 ("Contra o que Jesus mandou se acautelar, dizendo que a vida não está nos bens?", ["Contra a pobreza", "Contra a avareza", "Contra o trabalho"], "B", "Lucas 12:15", "Leia Lucas 12 e veja a parábola do rico que só pensava em celeiros."),
 ("O que aconteceu à mulher encurvada havia dezoito anos quando Jesus pôs as mãos sobre ela?", ["Continuou encurvada", "Foi mandada embora da sinagoga", "Logo se endireitou e glorificava a Deus"], "C", "Lucas 13:11-13", "Leia Lucas 13 e veja por que alguns reclamaram daquela cura no sábado."),
 ("Segundo Jesus, o que acontece com quem a si mesmo se humilhar?", ["Será exaltado", "Será esquecido", "Será humilhado"], "A", "Lucas 14:11", "Leia Lucas 14 e veja a lição sobre os primeiros lugares à mesa."),
 ("O que fez o homem quando achou a ovelha perdida?", ["Vendeu-a no mercado", "Pô-la sobre os ombros e chamou os amigos para se alegrarem", "Deixou-a no deserto"], "B", "Lucas 15:4-6", "Leia Lucas 15 e veja a alegria do céu por um pecador que se arrepende."),
 ("Quando o filho que se perdeu voltou, o que fez o pai?", ["Esperou o filho pedir perdão de joelhos", "Mandou-o trabalhar com os servos", "Viu-o de longe, correu, lançou-se-lhe ao pescoço e o beijou"], "C", "Lucas 15:20", "Leia Lucas 15 e veja a festa que o pai fez pelo filho."),
 ("O que Jesus diz de quem é fiel no mínimo?", ["Também é fiel no muito", "Só é fiel no pouco", "Não merece confiança"], "A", "Lucas 16:10", "Leia Lucas 16 e veja o que Jesus ensina sobre servir a Deus e às riquezas."),
 ("Dos leprosos curados, quem voltou para dar graças a Jesus?", ["Um sacerdote", "Um samaritano", "Todos voltaram"], "B", "Lucas 17:15-16", "Leia Lucas 17 e veja a pergunta de Jesus sobre os outros que não voltaram."),
 ("Na parábola, o que o publicano dizia ao orar?", ["Graças te dou porque não sou como os outros", "Eu jejuo duas vezes na semana", "Ó Deus, tem misericórdia de mim, pecador!"], "C", "Lucas 18:13", "Leia Lucas 18 e veja qual dos dois homens desceu justificado para casa."),
 ("Por que Zaqueu subiu a uma figueira brava?", ["Para ver Jesus, pois era de pequena estatura", "Para colher figos", "Para fugir da multidão"], "A", "Lucas 19:2-4", "Leia Lucas 19 e veja o que Jesus disse a Zaqueu ao passar por ali."),
 ("Na casa de Zaqueu, Jesus disse que o Filho do homem veio para quê?", ["Para cobrar impostos", "Para buscar e salvar o que se havia perdido", "Para visitar só os justos"], "B", "Lucas 19:10", "Leia Lucas 19 e veja como Zaqueu mudou depois de receber Jesus."),
 ("Perguntado sobre o tributo, o que Jesus respondeu?", ["Não pagueis nada a César", "Dai tudo a César", "Dai pois a César o que é de César, e a Deus o que é de Deus"], "C", "Lucas 20:25", "Leia Lucas 20 e veja por que os que perguntaram ficaram calados."),
 ("Segundo Jesus, o que não há de passar, mesmo que passem o céu e a terra?", ["As suas palavras", "O templo de Jerusalém", "Os reinos da terra"], "A", "Lucas 21:33", "Leia Lucas 21 e veja o conselho de Jesus para vigiar e orar."),
 ("Orando antes de ser preso, o que Jesus disse ao Pai?", ["Faça-se só a minha vontade", "Não se faça a minha vontade, senão a tua", "Livra-me agora, sem demora"], "B", "Lucas 22:42", "Leia Lucas 22 e veja o que Jesus pediu aos discípulos naquela noite."),
 ("Na cruz, o que Jesus disse sobre os que o crucificavam?", ["Pai, castiga-os", "Lembrai-vos disto para sempre", "Pai, perdoa-lhes, porque não sabem o que fazem"], "C", "Lucas 23:34", "Leia Lucas 23 e veja como Jesus falou de perdão até na cruz."),
 ("O que Jesus prometeu ao malfeitor que lhe pediu: lembra-te de mim?", ["Hoje estarás comigo no Paraíso", "Talvez um dia", "Pede primeiro aos sacerdotes"], "A", "Lucas 23:42-43", "Leia Lucas 23 e veja a diferença entre os dois malfeitores."),
 ("Em que momento os dois discípulos reconheceram Jesus à mesa?", ["Quando ele cantou um hino", "Quando ele tomou o pão, abençoou e partiu", "Quando ele mostrou o caminho"], "B", "Lucas 24:30-31", "Leia Lucas 24 e veja a conversa no caminho que ardia no coração deles."),
]

JHN = [
 ("Como começa o Evangelho de João?", ["No princípio era o Verbo, e o Verbo estava com Deus, e o Verbo era Deus", "No princípio criou Deus os céus e a terra", "Livro da geração de Jesus Cristo"], "A", "João 1:1", "Leia João 1 e veja o que o texto diz sobre o Verbo e a luz."),
 ("Ao ver Jesus, como João o chamou?", ["O filho do carpinteiro", "O Cordeiro de Deus, que tira o pecado do mundo", "O novo rei de Israel"], "B", "João 1:29", "Leia João 1 e veja como os primeiros discípulos foram atrás de Jesus."),
 ("Onde Jesus principiou os seus sinais?", ["Em Jerusalém", "Em Belém", "Em Caná da Galileia"], "C", "João 2:11", "Leia João 2 e veja o que Jesus fez na festa de casamento."),
 ("O que Jesus disse a Nicodemos que é preciso para ver o reino de Deus?", ["Nascer de novo", "Ser fariseu", "Ir ao templo todo dia"], "A", "João 3:1-3", "Leia João 3 e veja a conversa de Jesus com Nicodemos à noite."),
 ("Segundo João 3:16, o que Deus deu porque amou o mundo?", ["A lei de Moisés", "O seu Filho unigênito", "A terra de Canaã"], "B", "João 3:16", "Leia João 3 e veja que todo aquele que nele crê tem a vida eterna."),
 ("O que Jesus pediu à mulher de Samaria junto ao poço?", ["Que fosse chamar os discípulos", "Que lhe desse pão", "Dá-me de beber"], "C", "João 4:7", "Leia João 4 e veja a conversa de Jesus com aquela mulher."),
 ("O que acontece a quem beber da água que Jesus der?", ["Nunca terá sede", "Terá sede de novo amanhã", "Ficará rico"], "A", "João 4:14", "Leia João 4 e veja o que a mulher contou na cidade."),
 ("O que Jesus mandou o homem enfermo fazer junto ao tanque?", ["Esperar o anjo mover a água", "Levantar-se, tomar a sua cama e andar", "Ir mostrar-se ao sacerdote"], "B", "João 5:8", "Leia João 5 e veja há quanto tempo aquele homem estava enfermo."),
 ("Quem tinha os cinco pães de cevada e os dois peixinhos?", ["Filipe", "Pedro", "Um rapaz"], "C", "João 6:9", "Leia João 6 e veja o que Jesus fez com o pouco daquele rapaz."),
 ("O que Jesus disse de si mesmo depois de alimentar a multidão?", ["Eu sou o pão da vida", "Eu sou o rei dos pães", "Eu sou o maná do deserto"], "A", "João 6:35", "Leia João 6 e veja o que acontece a quem vem a Jesus."),
 ("O que os servidores disseram quando voltaram sem prender Jesus?", ["Ele fugiu de nós", "Nunca homem algum falou assim como este homem", "Ele estava escondido"], "B", "João 7:46", "Leia João 7 e veja a divisão do povo por causa de Jesus."),
 ("Segundo Jesus, o que tem quem o segue?", ["Muitas riquezas", "Fama entre os homens", "Não andará em trevas, mas terá a luz da vida"], "C", "João 8:12", "Leia João 8 e veja por que Jesus disse: Eu sou a luz do mundo."),
 ("Onde Jesus mandou o cego de nascença se lavar?", ["No tanque de Siloé", "No rio Jordão", "No mar da Galileia"], "A", "João 9:7", "Leia João 9 e veja o que aconteceu quando ele voltou vendo."),
 ("Interrogado pelos fariseus, o que o homem curado disse que sabia?", ["Que Jesus era pecador", "Uma coisa sei: havendo eu sido cego, agora vejo", "Que tudo foi um engano"], "B", "João 9:25", "Leia João 9 e veja a coragem daquele homem diante dos fariseus."),
 ("O que faz o bom Pastor, segundo Jesus?", ["Vende as ovelhas", "Foge quando vem o lobo", "Dá a sua vida pelas ovelhas"], "C", "João 10:11", "Leia João 10 e veja como as ovelhas conhecem a voz do pastor."),
 ("A Marta, o que Jesus disse de si mesmo?", ["Eu sou a ressurreição e a vida", "Eu sou só um mestre", "Eu sou o profeta Elias"], "A", "João 11:25", "Leia João 11 e veja a fé de Marta e o que Jesus fez por Lázaro."),
 ("O que Maria fez com o unguento de nardo puro?", ["Vendeu-o para os pobres", "Ungiu os pés de Jesus e os enxugou com os seus cabelos", "Guardou-o no templo"], "B", "João 12:3", "Leia João 12 e veja como a casa se encheu do cheiro do unguento."),
 ("O que Jesus fez com a bacia e a toalha?", ["Lavou as próprias mãos", "Preparou a ceia", "Começou a lavar os pés aos discípulos"], "C", "João 13:5", "Leia João 13 e veja o exemplo que Jesus disse ter dado."),
 ("Qual foi o novo mandamento que Jesus deu?", ["Que vos ameis uns aos outros, como eu vos amei", "Que guardeis o jejum", "Que subais a Jerusalém todo ano"], "A", "João 13:34", "Leia João 13 e veja como todos conheceriam os discípulos de Jesus."),
 ("O que Jesus respondeu a Tomé sobre o caminho?", ["Há muitos caminhos até o Pai", "Eu sou o caminho, e a verdade e a vida", "O caminho é a lei de Moisés"], "B", "João 14:6", "Leia João 14 e veja a promessa das muitas moradas na casa do Pai."),
 ("Na comparação da videira, o que são os discípulos?", ["As raízes", "Os frutos caídos", "As varas"], "C", "João 15:5", "Leia João 15 e veja por que é preciso permanecer em Jesus."),
 ("Por que Jesus disse: tende bom ânimo, mesmo com aflição no mundo?", ["Porque ele venceu o mundo", "Porque a aflição acabaria logo", "Porque os discípulos eram fortes"], "A", "João 16:33", "Leia João 16 e veja a paz que Jesus promete aos seus."),
 ("Na oração de Jesus, o que é a verdade?", ["O que cada um acha", "A palavra do Pai", "A lei de Roma"], "B", "João 17:17", "Leia João 17 e veja tudo o que Jesus pediu ao Pai pelos discípulos."),
 ("Depois de perguntar: Que é a verdade?, o que Pilatos disse aos judeus?", ["Ele é culpado", "Levai-o ao rei Herodes", "Não acho nele crime algum"], "C", "João 18:38", "Leia João 18 e veja a conversa de Jesus com Pilatos."),
 ("Na cruz, a quem Jesus entregou o cuidado de sua mãe?", ["Ao discípulo a quem ele amava", "A Pedro", "A José de Arimateia"], "A", "João 19:26-27", "Leia João 19 e veja que o discípulo a recebeu em sua casa."),
 ("Quando Maria Magdalena reconheceu Jesus ressuscitado?", ["Quando viu as suas vestes", "Quando ele a chamou pelo nome: Maria!", "Quando os anjos apontaram para ele"], "B", "João 20:16", "Leia João 20 e veja o recado que Jesus mandou aos discípulos."),
 ("O que Tomé disse quando Jesus lhe mostrou as mãos e o lado?", ["Ainda não creio", "Mestre, és tu um espírito?", "Senhor meu, e Deus meu!"], "C", "João 20:27-28", "Leia João 20 e veja o que Jesus disse sobre os que não viram e creram."),
 ("Para que foram escritas as coisas deste livro, segundo João?", ["Para que creiais que Jesus é o Cristo, o Filho de Deus, e tenhais vida", "Para contar a história dos reis", "Para ensinar leis do templo"], "A", "João 20:31", "Leia João 20 e veja como o próprio livro explica o seu propósito."),
 ("O que aconteceu quando os discípulos lançaram a rede à banda direita do barco?", ["A rede veio vazia", "Já não a podiam tirar, pela multidão dos peixes", "O barco virou"], "B", "João 21:6", "Leia João 21 e veja quem reconheceu primeiro que era o Senhor."),
 ("Depois de perguntar três vezes: Amas-me?, o que Jesus mandou Pedro fazer?", ["Voltar a pescar", "Ficar calado", "Apascentar as suas ovelhas"], "C", "João 21:17", "Leia João 21 e veja como Jesus restaurou Pedro à beira do mar."),
]

LIVROS = [("40-MAT", "MAT", "Mateus", MAT, 30), ("41-MRK", "MRK", "Marcos", MRK, 20),
          ("42-LUK", "LUK", "Lucas", LUK, 30), ("43-JHN", "JHN", "João", JHN, 30)]


def montar():
    os.makedirs(SAIDA, exist_ok=True)
    for arq, sig, nome, itens, qtd in LIVROS:
        assert len(itens) == qtd, (arq, len(itens))
        out = []
        for i, (perg, ops, letra, ref, apr) in enumerate(itens, 1):
            opcoes = list(ops)
            out.append({"id": "%s-%03d" % (sig, i), "livro": nome, "pergunta": perg,
                        "opcoes": opcoes, "correta": letra, "dica": arc1911.dica(ref),
                        "versiculo": ref, "texto": arc1911.texto(ref), "aprendizado": apr})
        with open(os.path.join(SAIDA, arq + ".json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print(arq, len(out))


if __name__ == "__main__":
    montar()
