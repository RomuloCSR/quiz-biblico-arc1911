# -*- coding: utf-8 -*-
"""Lote atos-cartas-1: gera e confere perguntas de Atos a Colossenses.
O campo 'texto' e a 'dica' saem do arc1911.py (nunca digitados)."""
import json, os, re, sys
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", ".."))
import arc1911  # noqa

SAIDA = os.path.join(AQUI, "..", "..", "..", "perguntas", "livros")

# (ref, pergunta, [A, B, C], correta, fim do aprendizado)
LIVROS = {
"44-ACT": ("ACT", "Atos", 30, [
("Atos 1:8", "Antes de subir, o que Jesus disse que os discípulos receberiam?", ["A virtude do Espírito Santo", "Ouro e prata para a viagem", "Um reino em Jerusalém"], "A", "a promessa de que seriam testemunhas até aos confins da terra"),
("Atos 1:9", "Quando Jesus foi elevado às alturas, o que o ocultou dos olhos dos discípulos?", ["Um fogo do céu", "Uma nuvem", "Uma grande tempestade"], "B", "como os discípulos viram Jesus ser elevado às alturas"),
("Atos 1:26", "Depois que lançaram sortes, quem foi contado com os onze apóstolos?", ["Barnabé", "Estevão", "Matias"], "C", "como os discípulos oraram e escolheram quem tomaria o lugar no apostolado"),
("Atos 2:4", "O que começaram a fazer os que foram cheios do Espírito Santo?", ["Falar noutras línguas", "Construir um templo", "Voltar para a Galileia"], "A", "o que aconteceu no dia de Pentecostes"),
("Atos 2:41", "Quantas almas se ajuntaram à igreja naquele dia, depois da palavra de Pedro?", ["Quase quinhentas", "Quase três mil", "Doze apenas"], "B", "como os que receberam a palavra foram batizados"),
("Atos 3:6", "Que disse Pedro ao coxo que pedia esmola na porta do templo?", ["Toma esta prata e vai", "Espera até amanhã", "Não tenho prata nem ouro; mas o que tenho isso te dou"], "C", "como o coxo se levantou e entrou no templo louvando a Deus"),
("Atos 4:12", "Segundo Pedro, em que nome há salvação?", ["Só no nome de Jesus Cristo", "No nome de Moisés", "No nome dos sacerdotes"], "A", "a ousadia de Pedro diante do conselho"),
("Atos 4:13", "Por que o conselho se maravilhou de Pedro e João?", ["Eram ricos e famosos", "Mostravam ousadia, sendo homens sem letras", "Tinham estudado com Gamaliel"], "B", "que conheciam que eles haviam estado com Jesus"),
("Atos 5:29", "Quando foram proibidos de ensinar, que responderam Pedro e os apóstolos?", ["Vamos obedecer ao conselho", "Ficaremos calados por um tempo", "Mais importa obedecer a Deus do que aos homens"], "C", "como os apóstolos continuaram a anunciar Jesus"),
("Atos 7:60", "Pondo-se de joelhos, que clamou Estevão com grande voz?", ["Senhor, castiga-os", "Senhor, não lhes imputes este pecado", "Senhor, livra-me agora"], "B", "a oração de Estevão pelos que estavam contra ele"),
("Atos 8:35", "Começando na Escritura que o eunuco lia, o que Filipe lhe anunciou?", ["As leis do Egito", "A história de Moisés", "A Jesus"], "C", "como o eunuco ouviu, creu e continuou jubiloso o seu caminho"),
("Atos 9:4", "Caindo em terra no caminho, que voz ouviu Saulo?", ["Saulo, Saulo, por que me persegues?", "Saulo, volta para Jerusalém", "Saulo, tu és um profeta"], "A", "como o Senhor apareceu a Saulo no caminho de Damasco"),
("Atos 9:11", "Para que rua o Senhor mandou Ananias ir procurar Saulo?", ["Rua chamada Formosa", "Rua chamada Direita", "Rua do templo"], "B", "como Ananias obedeceu e foi ao encontro de Saulo"),
("Atos 9:36", "Que diz o texto de Tabita, a discípula de Jope?", ["Era rica e vivia num palácio", "Ensinava na sinagoga", "Estava cheia de boas obras e esmolas"], "C", "como Pedro orou e Tabita se levantou"),
("Atos 10:34-35", "Que reconheceu Pedro na casa de Cornélio?", ["Que Deus não faz acepção de pessoas", "Que só os judeus podem ouvir a palavra", "Que os romanos não podem ser batizados"], "A", "como Deus levou Pedro à casa de Cornélio"),
("Atos 11:26", "Em que cidade os discípulos foram chamados cristãos pela primeira vez?", ["Jerusalém", "Antioquia", "Roma"], "B", "como a igreja de Antioquia cresceu com Barnabé e Saulo"),
("Atos 12:7", "Que aconteceu quando o anjo tocou Pedro na prisão?", ["Os guardas acordaram", "A prisão pegou fogo", "Caíram-lhe das mãos as cadeias"], "C", "como o anjo do Senhor livrou Pedro da prisão"),
("Atos 12:12", "Ao sair da prisão, para onde Pedro foi?", ["À casa de Maria, mãe de João Marcos", "Ao templo", "À casa de Herodes"], "A", "que muitos estavam juntos orando enquanto Pedro estava preso"),
("Atos 13:2", "Em Antioquia, quem o Espírito Santo mandou apartar para a obra?", ["Pedro e João", "Barnabé e Saulo", "Silas e Timóteo"], "B", "como a igreja jejuou, orou e enviou Barnabé e Saulo"),
("Atos 14:12", "Em Listra, que nome deram a Paulo, porque era o que falava?", ["Júpiter", "Apolo", "Mercúrio"], "C", "como Paulo e Barnabé recusaram ser honrados como deuses"),
("Atos 15:39", "Depois da contenda com Paulo, quem Barnabé levou consigo para Chipre?", ["Marcos", "Silas", "Lucas"], "A", "como Paulo e Barnabé seguiram caminhos diferentes"),
("Atos 16:25", "Que faziam Paulo e Silas na prisão, perto da meia-noite?", ["Dormiam", "Oravam e cantavam hinos a Deus", "Planejavam fugir"], "B", "o que aconteceu na prisão de Filipos"),
("Atos 16:31", "Que responderam Paulo e Silas ao carcereiro que perguntou o que faria para se salvar?", ["Dá esmolas aos pobres", "Vai ao templo de Jerusalém", "Crê no Senhor Jesus Cristo, e serás salvo"], "C", "como o carcereiro e a sua casa creram em Deus"),
("Atos 17:11", "Por que os de Bereia foram mais nobres do que os de Tessalônica?", ["Examinavam cada dia nas Escrituras", "Davam muitas ofertas", "Tinham uma sinagoga maior"], "A", "como os de Bereia receberam a palavra de bom grado"),
("Atos 17:23", "Que estava escrito no altar que Paulo achou em Atenas?", ["AO DEUS DE ROMA", "AO DEUS DESCONHECIDO", "AO DEUS DO MAR"], "B", "como Paulo anunciou aos atenienses o Deus que fez o mundo"),
("Atos 18:3", "Qual era o ofício de Aquila e Priscila, que Paulo também tinha?", ["Pescar", "Cobrar impostos", "Fazer tendas"], "C", "como Paulo trabalhava e pregava em Corinto"),
("Atos 20:35", "Que palavras do Senhor Jesus Paulo lembrou aos anciãos de Éfeso?", ["Mais bem-aventurada coisa é dar do que receber", "Guardai o que é vosso", "Quem trabalha não precisa ajudar"], "A", "a despedida de Paulo dos anciãos de Éfeso"),
("Atos 26:28", "Depois de ouvir Paulo, que disse o rei Agripa?", ["Quero ser batizado hoje", "Por pouco não me persuades a que me faça cristão", "Nunca ouvi falar desse Jesus"], "B", "como Paulo contou a Agripa a sua história"),
("Atos 27:23-24", "Na tempestade, que disse o anjo de Deus a Paulo?", ["Volta para Jerusalém", "Salta do navio sozinho", "Não temas: Deus te deu todos quantos navegam contigo"], "C", "como todos os do navio se salvaram em terra"),
("Atos 28:30-31", "Em Roma, que fez Paulo durante dois anos na casa que alugara?", ["Pregava o reino de Deus com toda a ousadia", "Ficou calado esperando o julgamento", "Só fazia tendas"], "A", "como o livro termina com a palavra pregada sem impedimento"),
]),
"45-ROM": ("ROM", "Romanos", 20, [
("Romanos 1:7", "A quem Paulo escreveu esta carta?", ["Aos que estão em Roma", "Às igrejas da Galácia", "Aos de Corinto"], "A", "a saudação de Paulo aos amados de Deus em Roma"),
("Romanos 1:16", "Por que Paulo não se envergonhava do evangelho de Cristo?", ["Porque era fácil de entender", "Porque é o poder de Deus para salvação", "Porque os romanos o aprovavam"], "B", "que o evangelho é para todo aquele que crê"),
("Romanos 1:17", "Segundo o que está escrito, de que viverá o justo?", ["Das suas obras", "Da lei", "Da fé"], "C", "como a justiça de Deus se descobre no evangelho"),
("Romanos 3:23", "Segundo Paulo, quem pecou e está destituído da glória de Deus?", ["Todos", "Só os gentios", "Só os que não iam ao templo"], "A", "como Deus justifica pela fé em Jesus Cristo"),
("Romanos 4:3", "Que foi imputado a Abraão como justiça?", ["A sua circuncisão", "Ter crido a Deus", "As suas muitas ofertas"], "B", "o exemplo da fé de Abraão"),
("Romanos 5:1", "Sendo justificados pela fé, que temos com Deus?", ["Medo", "Uma dívida", "Paz"], "C", "o que temos por nosso Senhor Jesus Cristo"),
("Romanos 5:8", "Como Deus recomenda o seu amor para conosco?", ["Cristo morreu por nós, sendo nós ainda pecadores", "Dando riquezas aos bons", "Esperando que fôssemos perfeitos"], "A", "o grande amor de Deus por nós"),
("Romanos 6:23", "Qual é o dom gratuito de Deus?", ["Uma vida sem trabalho", "A vida eterna, por Cristo Jesus", "O salário do pecado"], "B", "a diferença entre o salário do pecado e o dom de Deus"),
("Romanos 8:1", "Segundo Paulo, o que não há para os que estão em Cristo Jesus?", ["Lutas", "Tristeza", "Nenhuma condenação"], "C", "a vida segundo o espírito"),
("Romanos 8:28", "Para quem todas as coisas contribuem juntamente para o bem?", ["Para os que amam a Deus", "Para os mais ricos", "Para os que nunca erram"], "A", "a esperança dos que são chamados por Deus"),
("Romanos 8:38-39", "Segundo Paulo, o que nos poderá separar do amor de Deus que está em Cristo?", ["Só a morte", "Nenhuma criatura, nem mesmo a morte", "Só os principados"], "B", "que nada nos separa do amor de Deus"),
("Romanos 10:9", "Que acontece a quem confessa ao Senhor Jesus e crê que Deus o ressuscitou?", ["Fica livre de toda prova", "Torna-se perfeito logo", "Será salvo"], "C", "o que dizem a boca e o coração de quem crê"),
("Romanos 10:17", "Segundo Paulo, de onde vem a fé?", ["Do ouvir a palavra de Deus", "Do ver milagres", "Dos sonhos"], "A", "por que é preciso anunciar a palavra"),
("Romanos 12:2", "Em vez de se conformar com este mundo, que Paulo pede?", ["Fugir das cidades", "Transformar-se pela renovação do entendimento", "Imitar os costumes de Roma"], "B", "qual é a boa, agradável e perfeita vontade de Deus"),
("Romanos 12:15", "Que pede Paulo para com os que choram?", ["Que os evitemos", "Que os corrijamos", "Que choremos com eles"], "C", "como viver em amor uns com os outros"),
("Romanos 12:21", "Como Paulo ensina a vencer o mal?", ["Com o bem", "Com vingança", "Com silêncio"], "A", "como tratar quem nos faz mal"),
("Romanos 13:10", "Segundo Paulo, qual é o cumprimento da lei?", ["Os sacrifícios", "O amor", "O jejum"], "B", "que o amor não faz mal ao próximo"),
("Romanos 15:4", "Para que foram escritas as coisas que de antes foram escritas?", ["Para condenar o povo", "Só para os sábios", "Para nosso ensino, para termos esperança"], "C", "a consolação que as Escrituras dão"),
("Romanos 16:1", "Que irmã Paulo recomendou, que servia na igreja em Cenchrea?", ["Febe", "Lídia", "Priscila"], "A", "os muitos irmãos e irmãs que Paulo saudou"),
("Romanos 16:22", "Quem escreveu esta carta com a sua mão e também saudou os irmãos?", ["Lucas", "Tércio", "Silas"], "B", "as saudações no fim da carta"),
]),
"46-1CO": ("1CO", "1 Coríntios", 20, [
("1 Coríntios 1:2", "A que igreja Paulo escreveu esta carta?", ["À igreja de Deus que está em Corinto", "À igreja em Éfeso", "À igreja em Filipos"], "A", "a saudação de Paulo aos santificados em Cristo Jesus"),
("1 Coríntios 1:18", "Para os que são salvos, o que é a palavra da cruz?", ["Loucura", "O poder de Deus", "Uma história antiga"], "B", "a diferença entre a sabedoria do mundo e a de Deus"),
("1 Coríntios 2:9", "Que diz o texto das coisas que Deus preparou para os que o amam?", ["Já foram todas vistas", "São só para os anjos", "O olho não viu, e o ouvido não ouviu"], "C", "como o Espírito revela as coisas de Deus"),
("1 Coríntios 3:6", "Paulo plantou e Apolos regou. Quem deu o crescimento?", ["Deus", "Pedro", "A própria igreja"], "A", "que os servos de Deus são cooperadores"),
("1 Coríntios 3:11", "Que fundamento, segundo Paulo, já está posto?", ["A lei de Moisés", "Jesus Cristo", "O templo de Jerusalém"], "B", "como cada um deve ver como edifica"),
("1 Coríntios 3:16", "Sendo vós o templo de Deus, quem habita em vós?", ["Um anjo", "A lei", "O Espírito de Deus"], "C", "que somos lavoura e edifício de Deus"),
("1 Coríntios 4:2", "Que se requer nos dispenseiros?", ["Que cada um se ache fiel", "Que sejam ricos", "Que falem bonito"], "A", "como Paulo via o seu serviço a Cristo"),
("1 Coríntios 6:19", "Que diz Paulo do nosso corpo?", ["Não tem valor", "É o templo do Espírito Santo", "Pertence só a nós mesmos"], "B", "por que devemos glorificar a Deus no nosso corpo"),
("1 Coríntios 9:24", "Na comparação com os que correm no estádio, como Paulo manda correr?", ["Devagar, sem pressa", "Só quando houver público", "De tal maneira que alcanceis o prêmio"], "C", "a carreira do crente"),
("1 Coríntios 10:13", "Que faz Deus, que é fiel, junto com a tentação?", ["Dá também saída, para a podermos suportar", "Deixa tentar acima do que podemos", "Afasta-se até ela passar"], "A", "como a história de Israel nos serve de aviso"),
("1 Coríntios 10:31", "Quer comais quer bebais, que manda Paulo?", ["Comei só nos dias de festa", "Fazei tudo para glória de Deus", "Bebei só água"], "B", "como buscar o bem do próximo em tudo"),
("1 Coríntios 11:24", "Na ceia, que disse o Senhor ao partir o pão?", ["Guardai este pão para amanhã", "Dai este pão aos pobres", "Fazei isto em memória de mim"], "C", "como Paulo ensinou a ceia do Senhor"),
("1 Coríntios 12:12", "Que comparação Paulo usa para dizer que muitos membros são um só?", ["O corpo", "Uma casa", "Um rebanho"], "A", "que cada membro tem o seu lugar no corpo de Cristo"),
("1 Coríntios 13:4", "Qual destas coisas o texto diz da caridade?", ["É invejosa", "É sofredora e benigna", "Ensoberbece-se"], "B", "como é a caridade"),
("1 Coríntios 13:13", "Das três que permanecem, qual é a maior?", ["A fé", "A esperança", "A caridade"], "C", "por que a caridade é o caminho mais excelente"),
("1 Coríntios 14:33", "Deus não é Deus de confusão. De que é ele Deus?", ["De paz", "De medo", "De silêncio"], "A", "que tudo na igreja deve ser feito com ordem"),
("1 Coríntios 15:3-4", "Segundo as Escrituras, em que dia Cristo ressuscitou?", ["No sétimo dia", "No terceiro dia", "No quadragésimo dia"], "B", "o evangelho que Paulo entregou aos coríntios"),
("1 Coríntios 15:6", "Depois de ressuscitar, por quantos irmãos Cristo foi visto de uma vez?", ["Doze", "Setenta", "Mais de quinhentos"], "C", "as testemunhas da ressurreição de Cristo"),
("1 Coríntios 15:55", "Que pergunta o texto faz à morte?", ["Onde está, ó morte, o teu aguilhão?", "Por que vieste, ó morte?", "Quando virás, ó morte?"], "A", "a vitória que Deus nos dá por Jesus Cristo"),
("1 Coríntios 16:14", "Como Paulo manda que sejam feitas todas as vossas coisas?", ["Com pressa", "Com caridade", "Com medo"], "B", "os últimos conselhos de Paulo aos coríntios"),
]),
"47-2CO": ("2CO", "2 Coríntios", 20, [
("2 Coríntios 1:3-4", "Para que Deus nos consola em toda a nossa tribulação?", ["Para consolarmos os que estiverem em tribulação", "Para nunca mais sofrermos", "Para nos gloriarmos"], "A", "o Deus de toda a consolação"),
("2 Coríntios 3:3", "Os coríntios eram a carta de Cristo escrita com quê?", ["Com tinta", "Com o Espírito de Deus vivo", "Em tábuas de pedra"], "B", "a carta escrita nas tábuas de carne do coração"),
("2 Coríntios 3:17", "Que há onde está o Espírito do Senhor?", ["Medo", "Silêncio", "Liberdade"], "C", "como Deus nos fez ministros do novo testamento"),
("2 Coríntios 4:7", "Em que temos este tesouro, segundo Paulo?", ["Em vasos de barro", "Em cofres de ouro", "No templo"], "A", "que a excelência do poder é de Deus"),
("2 Coríntios 4:16", "Ainda que o homem exterior se corrompa, que acontece ao interior?", ["Corrompe-se também", "Renova-se de dia em dia", "Fica sempre igual"], "B", "por que Paulo não desfalecia"),
("2 Coríntios 4:18", "Que diz o texto das coisas que se não veem?", ["São temporais", "Não têm valor", "São eternas"], "C", "em que coisas devemos atentar"),
("2 Coríntios 5:7", "Como andamos, segundo Paulo?", ["Por fé, e não por vista", "Por vista, e não por fé", "Pelas próprias forças"], "A", "a confiança de Paulo no Senhor"),
("2 Coríntios 5:17", "Se alguém está em Cristo, o que é?", ["O mesmo de antes", "Nova criatura", "Um anjo"], "B", "que as coisas velhas já passaram"),
("2 Coríntios 5:20", "Como Paulo chama os que falam da parte de Cristo?", ["Juízes", "Sacerdotes", "Embaixadores"], "C", "o chamado para nos reconciliarmos com Deus"),
("2 Coríntios 6:2", "Segundo o texto, quando é o dia da salvação?", ["Agora", "Só no fim do mundo", "Depois da velhice"], "A", "o tempo aceitável de que Paulo fala"),
("2 Coríntios 7:10", "Que obra a tristeza segundo Deus?", ["A morte", "Arrependimento para a salvação", "Desânimo"], "B", "a diferença entre as duas tristezas"),
("2 Coríntios 8:9", "Sendo rico, que fez Jesus Cristo por amor de vós?", ["Ficou longe", "Deu ouro aos apóstolos", "Fez-se pobre"], "C", "a graça de nosso Senhor Jesus Cristo"),
("2 Coríntios 9:7", "Que tipo de doador Deus ama?", ["O que dá com alegria", "O que dá mais que todos", "O que dá por necessidade"], "A", "como contribuir de coração"),
("2 Coríntios 10:17", "Em quem deve gloriar-se aquele que se gloria?", ["Em si mesmo", "No Senhor", "Nos seus mestres"], "B", "quem é aprovado pelo Senhor"),
("2 Coríntios 11:25", "Quantas vezes Paulo diz que sofreu naufrágio?", ["Uma vez", "Sete vezes", "Três vezes"], "C", "como Paulo se gloria nas coisas da sua fraqueza"),
("2 Coríntios 11:33", "Como Paulo escapou em Damasco?", ["Descido num cesto por uma janela da muralha", "Escondido num navio", "Vestido de soldado"], "A", "como Deus guardou Paulo nos perigos"),
("2 Coríntios 12:2", "Até onde foi arrebatado o homem em Cristo de que Paulo fala?", ["Ao monte Sinai", "Ao terceiro céu", "A Jerusalém"], "B", "as revelações de que Paulo fala com humildade"),
("2 Coríntios 12:7", "Por que foi dado a Paulo um espinho na carne?", ["Para castigar um pecado", "Para que deixasse de pregar", "Para que não se exaltasse"], "C", "como Paulo orou ao Senhor sobre o espinho"),
("2 Coríntios 12:9", "Que disse o Senhor a Paulo sobre a sua fraqueza?", ["A minha graça te basta", "Logo ficarás curado", "Deixa de orar"], "A", "que o poder de Cristo se aperfeiçoa na fraqueza"),
("2 Coríntios 13:11", "No fim da carta, que Paulo pede aos irmãos?", ["Que se separem", "Que vivam em paz", "Que voltem à lei"], "B", "a bênção final de Paulo"),
]),
"48-GAL": ("GAL", "Gálatas", 20, [
("Gálatas 1:1", "Segundo Paulo, por quem ele foi feito apóstolo?", ["Pelos apóstolos de Jerusalém", "Por Jesus Cristo e por Deus Pai", "Por um conselho de homens"], "B", "como Paulo defende o evangelho que recebeu"),
("Gálatas 1:2", "A quem foi escrita esta carta?", ["Às igrejas da Galácia", "À igreja em Roma", "Aos de Colossos"], "A", "a saudação de Paulo e dos irmãos que estavam com ele"),
("Gálatas 1:10", "Que diz Paulo de si mesmo, se ainda procurasse comprazer aos homens?", ["Seria um bom líder", "Ganharia muitos amigos", "Não seria servo de Cristo"], "C", "que Paulo queria ser servo de Cristo"),
("Gálatas 1:18", "Passados três anos, quantos dias Paulo ficou com Pedro em Jerusalém?", ["Quinze dias", "Quarenta dias", "Três dias"], "A", "o que Paulo fez depois que Deus lhe revelou seu Filho"),
("Gálatas 2:9", "Que fizeram Tiago, Cefas e João, ao conhecer a graça dada a Paulo?", ["Mandaram-no embora", "Deram as destras de parceria a ele e a Barnabé", "Pediram-lhe que ficasse em Jerusalém"], "B", "como Paulo foi enviado aos gentios"),
("Gálatas 2:11", "Que fez Paulo quando Pedro chegou a Antioquia?", ["Recebeu-o com festa", "Pediu-lhe a bênção", "Resistiu-lhe na cara, porque era repreensível"], "C", "por que Paulo falou a Pedro diante de todos"),
("Gálatas 2:20", "Segundo Paulo, quem vive nele?", ["Cristo", "A lei", "Os seus desejos"], "A", "o Filho de Deus que amou Paulo e se entregou por ele"),
("Gálatas 3:11", "Pela lei, quem será justificado diante de Deus?", ["Os que guardam muitos preceitos", "Ninguém", "Só os sacerdotes"], "B", "que o justo viverá pela fé"),
("Gálatas 3:28", "Segundo o texto, em quem todos vós sois um?", ["Em Abraão", "Na lei", "Em Cristo Jesus"], "C", "que todos são filhos de Deus pela fé"),
("Gálatas 4:4", "Vindo a plenitude dos tempos, que fez Deus?", ["Enviou o seu Filho, nascido de mulher", "Deu uma nova lei", "Levantou um rei em Israel"], "A", "como passamos de servos a filhos"),
("Gálatas 4:6", "Que clama o Espírito do Filho, enviado aos nossos corações?", ["Hosana", "Aba, Pai", "Amém"], "B", "que somos filhos e herdeiros por Deus"),
("Gálatas 5:1", "Que pede Paulo sobre a liberdade com que Cristo nos libertou?", ["Que a guardemos em segredo", "Que voltemos ao jugo", "Que estejamos firmes nela"], "C", "o jugo da servidão de que Paulo fala"),
("Gálatas 5:13", "Como Paulo manda usar a liberdade?", ["Servindo uns aos outros pela caridade", "Fazendo o que a carne quer", "Vivendo cada um para si"], "A", "o chamado à liberdade"),
("Gálatas 5:14", "Em que palavra se cumpre toda a lei?", ["Guardarás o sábado", "Amarás ao teu próximo como a ti mesmo", "Não furtarás"], "B", "como andar em Espírito"),
("Gálatas 5:22-23", "Qual destas virtudes faz parte do fruto do Espírito?", ["Riqueza", "Fama", "Mansidão"], "C", "a lista completa do fruto do Espírito"),
("Gálatas 6:2", "Que devemos levar uns dos outros, para cumprir a lei de Cristo?", ["As cargas", "As riquezas", "As culpas"], "A", "como ajudar o irmão com mansidão"),
("Gálatas 6:7", "Que diz o texto sobre aquilo que o homem semear?", ["Será esquecido", "Isso também ceifará", "Outro o ceifará"], "B", "que Deus não se deixa escarnecer"),
("Gálatas 6:9", "Por que não devemos nos cansar de fazer bem?", ["Porque o mal acaba logo", "Porque os homens nos louvarão", "Porque a seu tempo ceifaremos"], "C", "o convite a fazer bem a todos"),
("Gálatas 6:11", "Como Paulo diz que escreveu com sua própria mão?", ["Com grandes letras", "Com tinta vermelha", "Em hebraico"], "A", "as últimas palavras de Paulo aos gálatas"),
("Gálatas 6:14", "Em que Paulo diz que se gloria?", ["Na lei", "Na cruz de nosso Senhor Jesus Cristo", "Na sua tribo"], "B", "a nova criatura de que Paulo fala"),
]),
"49-EPH": ("EPH", "Efésios", 20, [
("Efésios 1:1", "A quem Paulo escreveu esta carta?", ["Aos santos que estão em Éfeso", "À igreja de Corinto", "Aos irmãos da Galácia"], "A", "as bênçãos que temos em Cristo"),
("Efésios 1:7", "Que temos em Cristo, segundo as riquezas da sua graça?", ["Ouro e prata", "A redenção pelo seu sangue", "Um reino na terra"], "B", "a remissão das ofensas em Cristo"),
("Efésios 2:8-9", "Segundo Paulo, pelo que somos salvos?", ["Pelas nossas obras", "Pela nossa força", "Pela graça, por meio da fé"], "C", "que a salvação é dom de Deus"),
("Efésios 2:10", "Para que fomos criados em Cristo Jesus?", ["Para as boas obras", "Para ficar parados", "Para julgar os outros"], "A", "que somos feitura de Deus"),
("Efésios 2:14", "Que derribou Cristo, que é a nossa paz?", ["As muralhas de Jericó", "A parede de separação", "O templo de Jerusalém"], "B", "como Cristo fez de dois povos um"),
("Efésios 3:1", "Por amor de quem Paulo diz ser prisioneiro de Jesus Cristo?", ["Dos romanos", "Dos fariseus", "De vós, os gentios"], "C", "o mistério que foi revelado a Paulo"),
("Efésios 3:20", "Que diz o texto do que Deus é poderoso para fazer?", ["Muito mais abundantemente do que pedimos ou pensamos", "Só o que pedimos", "Menos do que pensamos"], "A", "a oração de Paulo pelos efésios"),
("Efésios 4:5", "Segundo o texto, quantos senhores, fés e batismos há?", ["Muitos, um para cada igreja", "Um só Senhor, uma só fé, um só batismo", "Dois de cada"], "B", "o chamado para guardar a unidade do Espírito"),
("Efésios 4:11", "Qual destes dons o texto diz que ele deu?", ["Reis", "Soldados", "Evangelistas"], "C", "para que foram dados esses dons"),
("Efésios 4:26", "Que diz o texto sobre a ira?", ["Não se ponha o sol sobre a vossa ira", "Guardai a ira por um ano", "Mostrai a ira a todos"], "A", "como deixar a velha maneira de viver"),
("Efésios 4:28", "Que deve fazer aquele que furtava?", ["Esconder o que furtou", "Trabalhar, para repartir com quem tem necessidade", "Mudar de cidade"], "B", "como vive o novo homem"),
("Efésios 4:29", "Que palavra deve sair da nossa boca?", ["Palavra para fazer rir", "Palavra dura", "Só a que for boa para edificação"], "C", "o cuidado com as palavras"),
("Efésios 4:32", "Como devemos perdoar uns aos outros?", ["Como Deus nos perdoou em Cristo", "Só uma vez", "Só aos amigos"], "A", "o chamado a ser benignos e misericordiosos"),
("Efésios 5:8", "Que éramos antes, e que somos agora no Senhor?", ["Fracos, e agora fortes", "Trevas, e agora luz", "Pobres, e agora ricos"], "B", "como andar como filhos da luz"),
("Efésios 5:18", "Em vez de embriagar-se com vinho, de que Paulo manda encher-se?", ["Da sabedoria dos homens", "De comida", "Do Espírito"], "C", "como andar prudentemente, como sábios"),
("Efésios 6:1", "Que pede Paulo aos filhos?", ["Sede obedientes a vossos pais no Senhor", "Saí logo de casa", "Fazei o que quiserdes"], "A", "os conselhos de Paulo para a casa"),
("Efésios 6:2", "Que diz o texto do mandamento Honra a teu pai e a tua mãe?", ["É o último mandamento", "É o primeiro mandamento com promessa", "Vale só para os jovens"], "B", "a promessa ligada a esse mandamento"),
("Efésios 6:11", "Para que devemos revestir-nos de toda a armadura de Deus?", ["Para fazer guerra contra os homens", "Para parecer fortes", "Para estar firmes contra as ciladas do diabo"], "C", "cada peça da armadura de Deus"),
("Efésios 6:17", "Na armadura de Deus, o que é a espada do Espírito?", ["A palavra de Deus", "A fé", "A oração"], "A", "a armadura que Deus nos dá"),
("Efésios 6:21", "Quem Paulo enviou para informar os efésios de tudo?", ["Timóteo", "Tíquico", "Tito"], "B", "a despedida de Paulo aos efésios"),
]),
"50-PHP": ("PHP", "Filipenses", 12, [
("Filipenses 1:1", "Quem envia esta carta aos santos em Filipos?", ["Paulo e Timóteo", "Paulo e Barnabé", "Pedro e João"], "A", "a alegria de Paulo pelos filipenses"),
("Filipenses 1:21", "Que diz Paulo do viver e do morrer?", ["O viver é cansaço, e o morrer é fim", "O viver é Cristo, e o morrer é ganho", "O viver é riqueza, e o morrer é perda"], "B", "como Paulo esperava em Cristo, mesmo preso"),
("Filipenses 2:5", "Que sentimento Paulo pede que haja em nós?", ["O dos sábios gregos", "O dos fariseus", "O mesmo que houve em Cristo Jesus"], "C", "como Cristo se humilhou"),
("Filipenses 2:10-11", "Que confessará toda a língua?", ["Que Jesus Cristo é o Senhor", "Que Paulo é apóstolo", "Que a lei salva"], "A", "o nome que é sobre todo o nome"),
("Filipenses 2:14", "Como Paulo manda fazer todas as coisas?", ["Com pressa", "Sem murmurações nem contendas", "Só aos domingos"], "B", "como resplandecer como luminares no mundo"),
("Filipenses 3:5", "De que tribo era Paulo?", ["De Judá", "De Levi", "De Benjamin"], "C", "o que Paulo deixou por amor de Cristo"),
("Filipenses 3:13-14", "Que faz Paulo com as coisas que atrás ficam?", ["Esquece-se delas e prossegue para o alvo", "Fica pensando nelas", "Volta para buscá-las"], "A", "o prêmio da soberana vocação de Deus"),
("Filipenses 4:4", "Quando devemos regozijar-nos no Senhor?", ["Só nos dias bons", "Sempre", "Só na igreja"], "B", "os conselhos finais de Paulo"),
("Filipenses 4:6", "Em vez de estar solícitos, que Paulo manda fazer?", ["Guardar tudo em silêncio", "Trabalhar mais", "Levar as petições a Deus em oração, com ação de graças"], "C", "a paz de Deus que guarda os corações"),
("Filipenses 4:8", "Em que coisas Paulo manda pensar?", ["No que é verdadeiro, justo e puro", "Nos problemas de amanhã", "No mal que os outros fizeram"], "A", "a lista do que é de boa fama"),
("Filipenses 4:11", "Que diz Paulo que já aprendeu?", ["A pedir sempre mais", "A contentar-se com o que tem", "A não precisar de ninguém"], "B", "como Paulo vivia na fartura e na necessidade"),
("Filipenses 4:13", "Naquele que o fortalece, que diz Paulo que pode?", ["Pouca coisa", "Só pregar", "Todas as coisas"], "C", "a força que Paulo achava em Cristo"),
]),
"51-COL": ("COL", "Colossenses", 12, [
("Colossenses 1:2", "A quem foi escrita esta carta?", ["Aos irmãos fiéis que estão em Colossos", "Aos de Tessalônica", "Aos de Roma"], "A", "a saudação de Paulo e Timóteo"),
("Colossenses 1:7", "De quem os colossenses aprenderam a graça de Deus?", ["De Apolos", "De Epafras", "De Silas"], "B", "a oração de Paulo pelos colossenses"),
("Colossenses 1:16", "Segundo o texto, por quem e para quem foram criadas todas as coisas?", ["Pelos anjos e para eles", "Pelos principados e para eles", "Pelo Filho e para ele"], "C", "quem é o Filho do amor de Deus"),
("Colossenses 2:7", "Como Paulo pede que estejamos em Cristo?", ["Arraigados e sobre-edificados nele", "Soltos e livres de tudo", "Escondidos do mundo"], "A", "o cuidado com a tradição dos homens"),
("Colossenses 3:2", "Segundo Paulo, em que coisas devemos pensar?", ["Nas que são da terra", "Nas que são de cima", "Nas riquezas"], "B", "a nova vida com Cristo"),
("Colossenses 3:13", "Se alguém tiver queixa contra outro, que Paulo manda fazer?", ["Esperar que peça perdão", "Contar a todos", "Perdoar, assim como Cristo vos perdoou"], "C", "como suportar uns aos outros"),
("Colossenses 3:14", "O que é o vínculo da perfeição?", ["A caridade", "A ciência", "A lei"], "A", "com que devemos nos revestir"),
("Colossenses 3:16", "O que deve habitar em vós abundantemente?", ["A riqueza", "A palavra de Cristo", "O medo"], "B", "o lugar dos hinos e cânticos espirituais"),
("Colossenses 3:23", "Como devemos fazer tudo quanto fizermos?", ["Para sermos vistos", "Só quando alguém manda", "Do coração, como ao Senhor"], "C", "como trabalhar de coração"),
("Colossenses 4:6", "Como deve ser a nossa palavra?", ["Sempre agradável, adubada com sal", "Dura e sem graça", "Muita e sem pensar"], "A", "como andar com sabedoria para com os de fora"),
("Colossenses 4:14", "Como Paulo chama a Lucas?", ["O pescador", "O médico amado", "O escriba"], "B", "os irmãos que estavam com Paulo"),
("Colossenses 4:16", "Depois de lida a carta, o que Paulo manda fazer?", ["Guardá-la em segredo", "Queimá-la", "Lê-la também na igreja dos laodicenses"], "C", "as saudações no fim da carta"),
]),
}


def montar():
    tudo = {}
    for arq, (sigla, livro, total, itens) in LIVROS.items():
        lista = []
        for i, (ref, perg, opcoes, correta, fim) in enumerate(itens, 1):
            cap = re.match(r"^.+ (\d+):", ref).group(1)
            lista.append({
                "id": "%s-%03d" % (sigla, i),
                "livro": livro,
                "pergunta": perg,
                "opcoes": opcoes,
                "correta": correta,
                "dica": arc1911.dica(ref),
                "versiculo": ref,
                "texto": arc1911.texto(ref),
                "aprendizado": "Leia %s %s e veja %s." % (livro, cap, fim),
            })
        tudo[arq] = (total, lista)
    return tudo


def conferir(arq, total, lista):
    erros = []
    if len(lista) != total:
        erros.append("quantidade %d != %d" % (len(lista), total))
    vistas = set()
    cont = {"A": 0, "B": 0, "C": 0}
    numeros = 0
    for q in lista:
        i = q["id"]
        if len(q["opcoes"]) != 3 or len(set(q["opcoes"])) != 3:
            erros.append(i + " opcoes")
        if q["correta"] not in "ABC" or len(q["correta"]) != 1:
            erros.append(i + " correta")
        else:
            cont[q["correta"]] += 1
        if q["texto"] != arc1911.texto(q["versiculo"]):
            erros.append(i + " texto")
        if q["dica"] != "Dica: leia " + arc1911.ref_curta(q["versiculo"]):
            erros.append(i + " dica")
        if q["pergunta"] in vistas:
            erros.append(i + " repetida")
        vistas.add(q["pergunta"])
        if len(q["aprendizado"].split()) > 25:
            erros.append(i + " aprendizado longo")
        if not q["aprendizado"].startswith("Leia " + q["livro"] + " "):
            erros.append(i + " aprendizado inicio")
        if "criança" in json.dumps(q, ensure_ascii=False).lower():
            erros.append(i + " criança")
        if re.search(r"\bQuant[oa]s\b", q["pergunta"]):
            numeros += 1
    if numeros > total * 0.15:
        erros.append("perguntas de numero: %d" % numeros)
    return erros, cont, numeros


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(SAIDA, exist_ok=True)
    falhou = False
    for arq, (total, lista) in montar().items():
        caminho = os.path.join(SAIDA, arq + ".json")
        with open(caminho, "w", encoding="utf-8", newline="\n") as f:
            json.dump(lista, f, ensure_ascii=False, indent=2)
            f.write("\n")
        with open(caminho, encoding="utf-8") as f:
            relida = json.load(f)
        erros, cont, num = conferir(arq, total, relida)
        falhou |= bool(erros)
        print(arq, len(relida), "perguntas", cont, "numero:", num, "OK" if not erros else erros)
    sys.exit(1 if falhou else 0)
