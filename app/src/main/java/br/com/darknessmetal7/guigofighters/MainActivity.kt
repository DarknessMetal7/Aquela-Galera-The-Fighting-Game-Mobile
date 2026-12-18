package br.com.darknessmetal7.guigofighters

import android.Manifest
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothServerSocket
import android.bluetooth.BluetoothSocket
import android.app.Activity
import android.app.AlertDialog
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.PackageManager
import android.net.wifi.p2p.WifiP2pConfig
import android.net.wifi.p2p.WifiP2pDevice
import android.net.wifi.p2p.WifiP2pManager
import android.os.Build
import android.window.OnBackInvokedCallback
import android.window.OnBackInvokedDispatcher
import android.os.Handler
import android.os.Looper
import android.text.InputType
import android.widget.EditText
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.ColorMatrix
import android.graphics.ColorMatrixColorFilter
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PorterDuff
import android.graphics.PorterDuffXfermode
import android.graphics.Rect
import android.graphics.RectF
import android.graphics.Typeface
import android.media.AudioManager
import android.media.AudioAttributes
import android.media.AudioFormat
import android.media.AudioTrack
import android.media.ToneGenerator
import android.os.Bundle
import android.view.Choreographer
import android.view.MotionEvent
import android.view.View
import android.view.WindowInsets
import android.view.WindowInsetsController
import android.view.WindowManager
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.cos
import kotlin.math.sin
import kotlin.math.ceil
import kotlin.math.floor
import kotlin.math.roundToInt
import kotlin.random.Random
import java.io.BufferedReader
import java.io.Closeable
import java.io.InputStream
import java.io.OutputStream
import java.io.InputStreamReader
import java.io.PrintWriter
import java.net.ConnectException
import java.net.Inet4Address
import java.net.InetSocketAddress
import java.net.NetworkInterface
import java.net.ServerSocket
import java.net.Socket
import java.net.SocketTimeoutException
import java.net.UnknownHostException
import java.util.UUID
import java.util.concurrent.ConcurrentLinkedQueue

/**
 *  Aquela Galera The Fighting Game Mobile 0.30.8 (AUDITORIA
 *  LIMPA: Opcoes agora SALVAM no aparelho -- tempo 30/60/99/
 *  Infinito, dificuldade, som, musica, cenario, hitbox e o
 *  boneco do treino voltam como o Guigo deixou ao reabrir o
 *  jogo; botao VOLTAR do Android nao fecha mais o app no meio
 *  da luta -- pausa na luta, volta nas telas e so sai no
 *  titulo; botao do Darkness (e do Assombrado copiando ele)
 *  diz GARRA, nunca SOCO; TREINO estilo KOF de verdade:
 *  boneco Parado/Defende/CPU nas Opcoes e energia recarrega
 *  sozinha pra testar especial sem esperar. Visual, sprites,
 *  proporcao do Darkness, HUD retrato Opcao A, logo Opcao A e
 *  icone intocados, sem raposa, sem bola roxa). 0.30.7 (VISUAL
 *  ORIGINAL DE VOLTA, pedido do Guigo 2026-12-17: Alex,
 *  Nuscas e Mushi revertidos ao visual de ANTES das
 *  repinturas recentes de roupa, byte a byte dos backups,
 *  sem repintura nova -- ALEX de bandana azul e camiseta
 *  preta (sprites-alex-antes-paleto-mafia.zip, boca original
 *  nitida; SEM paleto, SEM chapeu fedora de mafioso),
 *  NUSCAS de camiseta verde (sprites-antes-roupa-unica.zip;
 *  SEM casaco, SEM touca) e MUSHI de camisa vermelha (idem;
 *  SEM avental de tatuador). Estado 0.30.6 guardado em
 *  tools/sprites-antes-reversao-v307.zip (reversivel).
 *  Mantidos: UMA roupa so por lutador (skin1, sem botao
 *  ROUPA), TODOS na proporcao do Darkness (alturaEscala
 *  1.02, larguraEscala igualada e medida), Darkness de
 *  roupa principal com maos sempre em garra, Batuta como
 *  esta (Punho Sismico), Piu azul detalhado, Assombrado de
 *  olhos vermelhos, boca original sem borrao/rabisco/
 *  overlay de expressao, HUD retrato Opcao A (foto fixa),
 *  tempo nas Opcoes 30/60/99/Infinito, Treino infinito
 *  automatico, logo Opcao A, icone aprovado intocado,
 *  estilos KOF, sem raposa, sem bola roxa). 0.30.6 (UMA ROUPA
 *  SO POR PERSONAGEM, decisao do Guigo 2026-12-17: saiu a
 *  troca de skins -- lista com 1 nome por lutador, sem botao
 *  ROUPA na selecao, CPU/attract/PvP sempre skin 1 e
 *  Assombrado de olhos vermelhos fixos; assets so com skin1
 *  (6 x 30 = 180 PNGs, backup das 900 em
 *  tools/sprites-antes-roupa-unica.zip). Darkness principal e
 *  Batuta mantidos byte a byte. ALEX mafioso de paleto normal
 *  estilo Poderoso Chefao + chapeu fedora iconico no lugar da
 *  bandana, manga do paleto e calca social, sem camisa metal,
 *  corpo normal. MUSHI tatuador unico (@mush.tattooist):
 *  camisa vermelha/preta, avental preto discreto com bolso e
 *  flash de rosa, faixa de tatuagem no braco e fios grisalhos
 *  no cabelo ondulado, bigode forte e rosto preservados, sem
 *  raio/escudo/braco gigante. NUSCAS de casaco grafite sobre
 *  a camiseta verde + touca canelada. PIU azul e bone com
 *  acabamento detalhado (bandas duras, contorno, costuras,
 *  bolso, corrente discreta, paineis do bone), menos cartoon.
 *  Tudo repintura limpa por mascara nas 30 poses de cada um
 *  (tools/aplicar_roupa_unica_v306.py), sem borrao/rabisco,
 *  rostos/proporcao do Darkness/escala e maos em garra do
 *  Darkness preservados. Tempo infinito, HUD retrato Opcao A,
 *  logo/icone, estilos KOF e Punho Sismico intactos, sem
 *  raposa, sem bola roxa). 0.30.5 (BOCA
 *  ORIGINAL NITIDA + ALEX PALETO MAFIA + TEMPO INFINITO,
 *  pedidos do Guigo 2026-12-17: os 430 sprites de Piu/Alex/
 *  Mushi/Batuta voltaram aos ORIGINAIS de
 *  tools/sprites-antes-expressoes.zip, sem redesenho de boca
 *  e sem overlay de expressao por codigo -- ele rejeitou o
 *  borrao/remendo ("Ta com borrao", "Ta estranho"); a
 *  expressao limpa e a original desenhada do sprite, nitida.
 *  Nao reaplicar tools/corrigir_expressoes.py sem ele aprovar
 *  em zoom. ALEX de PALETO MAFIA (escolha dele: "paleto
 *  normal estilo do poderoso chefao da mafia dos filmes",
 *  nao camiseta, nao camisa de metal): paleto escuro normal,
 *  camisa branca, gravata escura, lapelas com contorno firme
 *  e botao nas 5 skins x 30 poses
 *  (tools/corrigir_alex_paleto_mafia.py, backup reversivel em
 *  tools/sprites-alex-antes-paleto-mafia.zip); skin principal
 *  renomeada "Paleto Mafia", rosto/bandana/jeans/pose e
 *  proporcao normal intactos. TEMPO DO ROUND nas Opcoes
 *  cicla 30 -> 60 -> 99 -> INFINITO (sentinela 999, HUD
 *  mostra o simbolo de infinito, round nunca acaba por
 *  tempo, bonus de tempo limitado a 99 pra nao explodir;
 *  PvP manda o mesmo 999 no START/snapshot, sem overflow).
 *  TREINO e tempo infinito AUTOMATICO sempre, sem opcao de
 *  tempo la dentro e sem contagem no HUD. HUD retrato Opcao
 *  A da 0.30.4, logo Opcao A, icone, escala/proporcao,
 *  estilos KOF, garra do Darkness e Punho Sismico intactos,
 *  sem raposa, sem bola roxa). 0.30.4 (HUD RETRATO
 *  OPCAO A, escolhida pelo Guigo 2026-12-17: foto FIXA do rosto
 *  em retrato quadrado de 80px ABAIXO da ponta externa da barra
 *  de vida, estilo KOF classico, nome ao lado -- esquerda
 *  moldura amarela, direita vermelha, fundo roxo escuro
 *  (26,12,48). Recorte rosto/ombros limpo por lutador a partir
 *  do sprite idle (fracoes da largura: Darkness/Assombrado
 *  .32-.76, Batuta .50-.88, Nuscas .42-.82, Piu .42-.90, Mushi
 *  .44-.86, Alex .54-.96; Assombrado na luta usa o recorte do
 *  estilo copiado em silhueta, olhos na cor da skin), quadrado
 *  encaixado sem esticar, reducao com filtro (sem picotar nem
 *  borrar), lado direito espelhado olhando pro centro. O
 *  retratinho antigo era 64px com recorte largo (94% da
 *  largura espremido no quadrado). Chips dos times descem pra
 *  nao colidir, combo desce junto e o botao de pausa sai de
 *  cima do retrato direito e vai pro centro, embaixo do timer.
 *  Logo Opcao A, icone, expressoes, escala/proporcao, estilos
 *  KOF e Punho Sismico intactos, sem sorriso overlay/rabisco,
 *  sem raposa, sem bola roxa). 0.30.3 (TODOS NA
 *  PROPORCAO DO DARKNESS + ALEX NORMAL + GARRA ABERTA, pedido
 *  do Guigo 2026-12-17: todo mundo com o MESMO tamanho e a
 *  MESMA proporcao do Darkness -- alturaEscala 1.02 pra todos
 *  (355px de idle na luta) e larguraEscala nova que iguala a
 *  largura do idle a do Darkness (201px de sprite-fonte):
 *  Darkness/Assombrado 1.0000, Batuta 0.7336 (antes era o
 *  tamanho do Mushi menos musculoso; agora e a proporcao do
 *  Darkness), Nuscas/Piu 0.8204, Mushi 0.7102, Alex 0.6931.
 *  Rosto/roupa/identidade de cada um preservados, so a escala
 *  aperta; hurtbox/pushbox/sombra/alcance iguais pra todos.
 *  ALEX normal, nao forte/musculoso e SEM camisa de metal:
 *  skin principal de camiseta comum lisa cinza (estampa de
 *  caveira/METAL apagada nos sprites das 5 skins, rosto/
 *  bandana/jeans intactos; opcao paleto poser so no render
 *  pra ele escolher). DARKNESS sempre de mao ABERTA em garra
 *  arranhando, nunca punho socando: overlay de mao em garra
 *  (palma + dedos abertos + unhas roxas) sobre o punho do
 *  sprite em toda pose de golpe, junto das trilhas de 3
 *  garras; o soco vira rasgo de garra tambem no desenho.
 *  Logo Opcao A, icone, Punho Sismico do Batuta, estilos KOF
 *  e expressoes sutis intactos, sem raposa, sem bola roxa).
 *  0.30.2 (TAMANHO
 *  COERENTE + RASTRO DO PE, pedido do Guigo 2026-12-17: o Piu
 *  tinha encolhido e o Mushi parecia crescido -- era o
 *  alturaEscala do Piu 0.88 contra 1.06 do Mushi/Batuta, 20%
 *  de diferenca. Faixa KOF coerente pra turma toda, ninguem
 *  encolhe/cresce: Nuscas/Piu 1.00, Darkness 1.02, Alex 1.04,
 *  Assombrado 1.05, Batuta = Mushi 1.06 (igual aprovado).
 *  Sprite, hitbox/hurtbox/pushbox (caixaMundo), sombra,
 *  passada do passo e alcance ja multiplicam alturaEscala e
 *  acompanham sozinhos; selecao/VS dividem por ela (retrato
 *  grande do mesmo tamanho pra todos, igual aprovado). O
 *  meio circulo grosso do chute rodado (drawArc duplo de
 *  150 graus, Nuscas/Piu) e o arco generico do chute viram
 *  RASTRO DO PE: crescente afilado PREENCHIDO seguindo a
 *  trajetoria do pe (raio cresce conforme a perna estende),
 *  em segmentos com fade da cauda pra ponta, ponta fina no
 *  pe e speedlines finas tangentes -- sem semicirculo.
 *  Dano/frame data/PvP/logo Opcao A/icone intactos, sem
 *  bola roxa, sem raposa). 0.30.1 (PUNHO
 *  SISMICO do Batuta, pedido do Guigo 2026-12-17: a onda dele
 *  VOLTA como unico projetil do jogo, com o nome que ele
 *  escolheu -- ESPECIAL (30) solta o Punho Sismico (14) e
 *  BAIXO+ESPECIAL forte (50) solta o Punho Sismico Forte
 *  (20, derruba no acerto); botao vira SISMICO. Ombrada fica
 *  no FRENTE+ESPECIAL (com ARMADURA leve na janela ativa:
 *  absorve um soco/chute sem interromper, dano pela metade)
 *  e no unico de longe; agarrão forte fica no CIMA+ESPECIAL
 *  de perto. Hitbox so no contato real caixa x hurtbox,
 *  clash de projeteis opostos mantido (espelho/Assombrado
 *  copiando o Batuta), CPU e attract soltam de longe/medio e
 *  defendem do projetil, cancel/combo so no HIT (defendido
 *  ou no vazio nao cancela). Ninguem mais solta projetil:
 *  Darkness garras sem bola roxa, Nuscas sem computador,
 *  Piu/Mushi/Alex idem 0.30.0. Flag 16 do snapshot PvP vira
 *  punhoSismico e o forte entra no bit 32 aditivo).
 *  0.30.0 (ESTILOS DE
 *  LUTA KOF pra turma toda, mecanica/ritmo inspirados no KOF
 *  sem asset/nome SNK: BATUTA golpes potentes -- soco pesado
 *  que empurra, ombrada avancando e agarrão forte que projeta
 *  e derruba, SEM projetil naquela versao; NUSCAS
 *  rapido giratorio -- chute rodado, giro avancando que TROCA
 *  DE LADO no acerto e giro de recuo, SEM tema de computador,
 *  SEM janela de erro, SEM lag e SEM projetil; PIU esforcado
 *  atrapalhado -- chute rodado avancando, critico atrapalhado
 *  de vez em quando, tropeco na recuperacao e quack de pato
 *  no taunt; MUSHI judo -- agarrões e projecoes, queda pesada
 *  e contra-ataque de agarrão, SEM raio/escudo/overclock e
 *  sem braco gigante; ALEX rapido preciso -- avanco baixo,
 *  sumico curto e ataque pelas costas com bonus. Darkness
 *  segue nas garras das trevas da 0.29.0; expressoes sutis
 *  so no sprite, sem overlay rabiscado sobre o rosto. Naquela versao ninguem soltava projetil:
 *  especial de todo mundo era corpo a corpo.
 *  0.29.0 (GARRAS DAS
 *  TREVAS + EXPRESSOES, pedido do Guigo 2026-12-17: Darkness
 *  luta com GARRAS na mecanica de sequencia/rekka dos golpes de
 *  garra do Iori no KOF -- so a MECANICA, sem asset/sprite/nome
 *  SNK: SOCO = rasgo descendente, SOCO de novo no acerto =
 *  rasgo cruzado, CHUTE na sequencia = gancho que LANCA (com
 *  BAIXO+CHUTE, gancho rasteiro que DERRUBA); CHUTE neutro =
 *  rasgo largo que tambem abre a sequencia; ESPECIAL avanca
 *  rasgando e apertar de novo no acerto continua ate o 3o
 *  rasgo (so o 1o custa 30; BAIXO+ESPECIAL forte custa 50 e o
 *  3o derruba); FRENTE+ESPECIAL avanca rasgando e pode fechar
 *  a sequencia lancando, TRAS+ESPECIAL recua rasgando e
 *  derruba quem encostar, teleporte arma o rasgo cruzado.
 *  Trilhas de 3 garras preto-roxo desenhadas por codigo na
 *  direcao de cada rasgo, hitbox na mao/garra ativa (contato
 *  real = faisca, igual sempre), cancel SO no hit (block e
 *  whiff encerram a sequencia), CPU e attract usam a sequencia
 *  e nao soltam especial de longe. Sai o projetil do Darkness:
 *  nada de bola roxa, ele agora e lutador de garra corpo a
 *  corpo. EXPRESSOES por estado em TODOS os lutadores, overlay
 *  desenhado por codigo sobre o rosto (sobrancelha/olhos/boca,
 *  posicao aproximada por pose/personagem): guarda SERIO sem
 *  sorriso permanente, ataque esforco, especial/direcional
 *  raiva, apanhar dor, bloqueio tenso, vitoria alegria e taunt
 *  conforme o personagem (Piu bobo alegre, Alex pavio curto,
 *  Mushi drama falando, Nuscas serio lento, Batuta gutural,
 *  Darkness sombrio). Assombrado mantem olhos brilhantes da
 *  silhueta. Logo Opcao A inteira e icone intocados, Batuta
 *  tamanho do Mushi, Darkness magrinho de cabelao roxo, sem
 *  raposa). 0.28.1 (cache LRU + protecao de quadro no Redmi).
 *  0.28.0 (ANIMACAO
 *  FLUIDA PROFISSIONAL, so visual: INBETWEENS por codigo entre os
 *  quadros desenhados -- dx/dy/escala/rotacao/ghost/smear
 *  interpolados com hold+ease estilo KOF (segura a pose, transita
 *  no fim do quadro) em idle/andar/correr/bloquear/agachar/
 *  apanhar/levantar/taunt/vitoria; andar/correr interpolam pela
 *  FASE DA DISTANCIA com dx=0 (pe de apoio ancorado, sem deslize)
 *  e o movimento secundario das faixas (cabelo/roupa) e as linhas
 *  da corrida agora seguem a mesma fase do passo, nao o relogio;
 *  golpe mantem o SNAP do impacto (sem interpolar atravessando
 *  startup->ativo: punho/pe nunca passa da hitbox), com rampa de
 *  smear na antecipacao, follow-through ativo e recuperacao
 *  assentando suave ate a guarda; pulo ganha inclinacao continua
 *  pela velocidade vertical; quantizacao mais fina (rotacao 0,5
 *  grau, deslocamento 1px). Hitbox/hurtbox/pushbox/frame data/
 *  dano/PvP IDENTICOS a 0.27.0 -- caixa continua discreta por
 *  quadro, contato = faisca no mesmo ponto). 0.27.0 (AUDITORIA KOF:
 *  baixo+soco = soco baixo, baixo+chute = rasteira que derruba,
 *  levantar com invulnerabilidade curta; combo dos DOIS lados com
 *  dano decrescente e empurrao crescente, so continua se o alvo
 *  ainda esta em hitstun/no ar; especial sem energia NAO sai de
 *  graca (antes saia forca total e zerava a barra); no ar so
 *  soco/chute, um por pulo, pouso cancela o golpe aereo; defesa
 *  e frente/tras relativos ao OPONENTE (cross-up nao inverte o
 *  bloqueio); projeteis opostos se anulam e atravessam quem esta
 *  invulneravel/caido; lag do Nuscas nao pega em quem defende/
 *  esta invulneravel, agarrão do Batuta ignora defesa mas nao
 *  pega no ar/invulneravel, Freestyle do Piu custa 20; CPU nao
 *  soca no vazio de longe, usa forte com 50, cancela em sequencia
 *  de verdade, rasteira e defesa baixa; timer do HUD nao mostra
 *  mais 61; gradientes/caminhos do cenario e das barras em cache,
 *  sem alocacao por frame). 0.26.1 (onda do Batuta,
 *  K.O. duplo = empate, textos pt-BR). 0.26.0 (BATUTA NO TAMANHO
 *  DO MUSHI E MENOS MUSCULOSO, pedido do Guigo 2026-12-17: alturaEscala
 *  1.20 -> 1.06, igual a do Mushi, e largura do sprite x0.88 em
 *  desenharSprite/rastros -- mesmo rosto barbudo death metal, corpo
 *  menos largo/musculoso; hurtbox/pushbox acompanham: larguraCorpo
 *  1.16 -> 1.02 e alcance do membro 1.10 -> 1.00, pes no chao.
 *  Dano/vida/velocidade/tank intactos). 0.25.0 (IMPACTO/HITBOX/
 *  MOVIMENTO PROFISSIONAIS estilo KOF: faisca arcade nova sem sol/alvo --
 *  nucleo branco alongado na direcao do golpe, lascas triangulares com
 *  gravidade, anel de choque fino expandindo/apagando, speedlines curtas
 *  afiladas e flash branco de 1 tick no defensor; impacto SO nasce no
 *  centro da sobreposicao hitbox x hurtbox (sem contato = sem faisca);
 *  hurtbox cobrindo o corpo desenhado, hitbox so no punho/pe ativo na
 *  altura/largura do sprite, pushbox verde resolvendo o empurrao entre
 *  corpos (treino mostra azul/vermelho/verde alinhadas ao desenho);
 *  hitstop leve 3f/pesado 6f/K.O. 12f congelando lutadores E efeitos,
 *  hitstun/blockstun por forca, cancelamento so no HIT (nao no block nem
 *  no whiff, whiff punivel na recuperacao), corrida com aceleracao,
 *  gravidade de pulo com apice breve, facing lock em golpe/hitstun/ar
 *  (vira so no chao neutro); apanhar no chao mantem os pes no chao com
 *  recuo de tronco (sem flutuar inclinado), sombra eliptica com degrade
 *  radial que encolhe/clareia no pulo e cenario com filtro suave).
 *  0.24.0 (PERSONAGENS DE VOLTA A
 *  ARTE ANTERIOR v22 aprovada: tools/sprites.zip = sprites-antigos-v22.zip,
 *  900 sprites ~440px, revertendo o pixel SNK 128px da 0.23.0 SO nos
 *  personagens -- cenario pixel, impacto KOF e ciclos anti-deslize da
 *  0.23.0 mantidos; magia do Darkness vira CHAMA/GARRA das trevas alongada
 *  preto-roxo com nucleo claro e rastro, sem bola/orbe roxo; Batuta um
 *  pouco mais alto, alturaEscala 1.12 -> 1.20, pes no chao e caixas
 *  escalando junto). 0.23.0 (USINA VIVA PIXEL + IMPACTO KOF +
 *  ANDAR/CORRER ANTI-DESLIZE, so codigo, sem asset novo/copiado: cenario nativo
 *  320x180 SEM desfoque /6 (so veu leve atras dos lutadores) e nearest no
 *  cenario e nos lutadores 128px; plateia em 2 fileiras com parallax proprio,
 *  neon segmentado pixel com falha, placas/feixes em camadas e camera SO
 *  frente/tras suavizada no update (morta no meio, offset quantizado, sem
 *  zoom); faisca/estrela/anel/speedlines nascem no CENTRO EXATO da sobreposicao
 *  hitbox x hurtbox (projetil idem), hitstop congela tambem o relogio visual,
 *  shake/flash proporcionais ao dano com oscilacao deterministica quantizada,
 *  K.O. com hitstop maior + explosao no ultimo contato; ciclo de andar/correr
 *  dirigido pela DISTANCIA percorrida (fasePasso/passada por altura), nao pelo
 *  relogio: recuar toca ao contrario, lag/overclock/velocidade de cada um
 *  mudam a cadencia junto, dx dos quadros de passo zerado (pe de apoio ancorado
 *  no eixo) e poeira/som do passo no contato do ciclo. Mecanicas/dano/PvP
 *  (protocolo intacto) sem mudanca). 0.22.0 (TABELA UNICA 60Hz Mobile=3DS: frame data/buffer 8f/hitstop harmonizados, paleta quantizada aplicada de verdade, estrela de impacto menor; ver docs/planejamento-final-kof.md). 0.21.0 (PRESENCA DE
 * PALCO estilo video/MUGEN: lutador maior (348px/64% da tela,
 * chao em 474), cenario atras bem mais escuro/dessaturado/
 * desfocado e sem grade de perspectiva/neon/plateia competindo
 * (palco limpo, lutador salta), sombra suave estreita +
 * REFLEXO espelhado com fade no piso, impacto com estrela de
 * nucleo branco + espinhos na direcao do golpe (flash de tela
 * cheio bem mais fraco), paleta 20 degraus/saturacao/contorno
 * fino de arcade, camera frente/tras seguindo mais o ponto
 * medio, HUD: gradiente da vida acompanha a cor (antes o pe da
 * barra ficava verde mesmo com vida amarela/vermelha) e nomes
 * maiores. Modos Arcade/VS 1v1/2v2/3v3 CPU/Jogador, logo opcao
 * 1, sprites fieis e mecanicas sem mudanca). 0.20.0 (ANIMACAO
 * FRAME A FRAME DESENHADA de verdade: 16 quadros novos por
 * lutador desenhados das poses fieis aprovadas - idle2/3,
 * andar2/3, correr2/3, pular2, soco2/chute2 antecipacao,
 * especial2 carregando, hit2, bloquear2, agachar2, cair2,
 * taunt2, vitoria2 - x 5 skins = 480 quadros novos, total
 * 900 sprites; clips usam os quadros desenhados em sequencia
 * (andar contato/passagem/contato, golpe antecipacao desenhada
 * -> ativo -> recuperacao), intro da praca animada quadro a
 * quadro com os mesmos sprites fieis (Alex anda em ciclo,
 * antecipa, soca; Mushi apanha em 2 quadros; amigos
 * preocupados cada um no seu jeito). 0.19.0: fonte e
 * cores do nome unificadas com a logo Opcao 1 aprovada em
 * TODAS as telas: AQUELA branco brush inclinado, GALERA roxo
 * vibrante grande, THE FIGHTING GAME branco na barra escura,
 * corte vermelho/roxo; saiu o gotico laranja com espinhos do
 * titulo/intro/menu/creditos/cabecalhos e do icone do
 * launcher, sem redesenhar a logo aprovada e sem lavaredas
 * nas pontas. 0.18.0: menus modernos combinando com a logo
 * opcao 1, sem lavaredas/chamas nas pontas dos menus:
 * fundo luar/praca/show metal escuro roxo/vermelho, paineis
 * inclinados limpos com destaque dourado/roxo pulsante,
 * tipografia grande inclinada, icones desenhados, amigos
 * fieis nas laterais, entrada animada escalonada; titulo,
 * menu, formato Arcade/VS, conexoes VS Jogador, selecao,
 * opcoes, creditos e pontuacoes no mesmo visual; intro da
 * praca com plateia em silhueta e camera subindo ate a lua.
 * Logica/modos/PvP iguais aos da 0.17.0: formatos
 * 1 VS 1 SOLO / 2 VS 2 DUPLA / 3 VS 3 TEAM no ARCADE e no
 * VS: menu ARCADE/VS abre a escolha do formato; no VS as
 * setas laterais alternam VS CPU / VS JOGADOR e, sendo
 * jogador, aparecem Bluetooth local, Wireless/Wi-Fi Direct
 * sem internet e Wi-Fi com internet (IP). Eliminacao
 * sequencial estilo KOF generalizada pra N=1..3 (vencedor
 * fica com a vida restante +15%): Arcade com escada de
 * times da CPU + time do chefao Assombrado no final,
 * pontos e ending; VS CPU escolhendo os dois times/skins;
 * VS Jogador com protocolo PvP v2 trocando formato e times
 * dos dois (ver comentario do protocolo). 0.16.0 (nome novo do
 * jogo, logo/titulo/menu/app; pacote e repos mantidos. Sistema
 * de animacao frame a frame estilo MUGEN: clips com ticks
 * desiguais, hitbox vermelha/hurtbox azul por quadro usadas na
 * colisao e no treino, paleta quantizada 32 degraus/canal,
 * Usina viva com plateia diferenciada/neon/radiacao/parallax,
 * camera so frente/tras sem zoom, impacto com hitstop em ticks/
 * shake/faisca/anel/flash). 0.14.0 (sprites grandes refeitos fieis
 * ao video e aos amigos, das fotos reais: Mushi Daniel Sales
 * cabelo ondulado com grisalhos, bigode, camisa vermelha, sem
 * braco cibernetico/gigante; Alex careca de barba, bandana azul,
 * camiseta preta, poser do rock; Darkness magrinho cabelao roxo
 * sem musculo; Batuta grandao barbudo death metal; Nuscas serio
 * lerdo de computador; Piu rap de bone, instrumento so no golpe.
 * 14 poses x 5 skins, facing pra direita com espelho do motor,
 * sem raposa e sem generico; mecanicas/PvP/balanceamento sem
 * mudanca). 0.13.0 (todas as telas refeitas em
 * paridade com o 3DS, estilo video arcade: tela VS cheia
 * antes da luta, vitoria com vencedor grande, HUD arcade
 * maior, Usina viva com plateia/feixe/neon, pausa com
 * painel e textos pequenos maiores; mecanicas, PvP,
 * balanceamento e sprites sem mudanca). 0.12.0 (fluxo
 * arcade completo igual
 * fliperama dos anos 90: SPLASH da DarknessMetal7, INTRO/
 * abertura animada com os 6 amigos entrando em cena e o
 * Assombrado espreitando, titulo que entra em ATTRACT
 * (demonstracao CPU x CPU com lutas aleatorias em loop,
 * depois tabela de pontuacoes e volta pro titulo),
 * PONTUACOES com recorde salvo no aparelho e entrada de
 * iniciais estilo arcade, pontos no Arcade e ENDING/final
 * proprio de cada personagem depois de vencer o chefao;
 * tela cheia imersiva adaptavel a cada smartphone: barras
 * laterais preenchidas com o fundo do jogo (sem faixa
 * preta), recorte da camera aproveitado e area de jogo
 * 960x540 sempre inteira, sem cortar HUD nem controles.
 * Mecanicas, balanceamento, PvP, 3 contra 3 e sprites da
 * 0.11.0 sem mudanca). 0.11.0 (passagem visual completa:
 * folhas de poses NOVAS desenhadas em estilo arcade 2D - guarda,
 * andar, correr, pular, soco, chute, especial, apanhar, bloquear,
 * agachar, cair, levantar, taunt e vitoria pros 6 lutadores;
 * cenario desfocado/dessaturado pra separar do fundo, sprite
 * ilustrado suave sem posterizar, HUD/controles mais limpos.
 * Caracteristicas novas: Mushi inteligente e talentoso mas desiste
 * por preocupacoes/dramas, tambem de computacao/programacao; Alex
 * dramatico que inventa historia e os amigos concordam pra ele
 * ficar de boa (humor leve, sem humilhar nem glorificar agressao);
 * Piu preguiçoso de mordomia; Nuscas inteligente se quiser, de
 * computacao/programacao, faz o que pode no momento sem se prender.
 * Mecanicas, PvP, 3 contra 3 e Assombrado mantidos). 0.10.2
 * (caracteristicas de todos,
 * ensinadas pelo Guigo em 2026-12-17: Mushi fala muito, bom
 * amigo, faz birra e demora a entender; Alex impulsivo de
 * pavio curto comico, estressa do nada com coisa boba, sem
 * glorificar agressao real; Nuscas serio, lerdo, de
 * computador hardware/software, carregando; Batuta death
 * metal/punk e Piu rap/rimas/produtor bobo do quack mantidos
 * da 0.10.1. So textos e sons de assinatura sintetizados por
 * codigo, sem voz imitada; visual aprovado, sprites, skins,
 * mecanicas, balanceamento, PvP, 3 contra 3 e Assombrado
 * iguais aos da 0.10.1). 0.10.0 (edicao profissional: vsync +
 * timestep fixo de 60Hz, camera dinamica, mais quadros de animacao
 * com movimento secundario em faixas, cenario vivo em camadas,
 * som estereo com pan pela posicao e musica mais rica; mesmos
 * personagens aprovados, mecanicas KOF, PvP, 3 contra 3 e
 * Assombrado, sem asset/codigo copiado de terceiros).
 * Antes: 0.9.33 (antes Guigo Fighters) - Darkness Of The Moon (personagem do Guigo,
 * magia das trevas), Batuta, O Barbudo (personagem do Rodolpho, Tank lento
 * de golpes fortes, tipo Hugo do SFIII: 3rd Strike; death metal e
 * punk), Nuscas Samambaia
 * (atacante e meio Tank, serio de computador: janela de erro e lag),
 * Piu Poi Pangua (rap, rimas e produtor musical, bobo; NAO e
 * roqueiro; instrumentos/sample so aparecem nos golpes; no taunt
 * as vezes solta um quack de pato do nada) e
 * Mushi Sales Mushimba (meio Tank cibernetico: raio, escudo e overclock,
 * bem diferente do computador/lag/erro do Nuscas) e Alex Freire
 * (impulsivo do soco, estilo Balrog so no jeito de lutar - socos
 * rapidos, avanco e cabecada, sem luvas e sem parecer o Balrog;
 * sprites basicos/placeholder derivados da folha de variacoes).
 * Menu classico tipo KOF, selecao com troca de skin, luta no cenario de
 * pratica com grade, barras de vida/energia, timer, rounds, CPU simples,
 * Sprites em assets/sprites/<personagem>/skin<N>/<pose>.png, das
 * folhas de poses aprovadas por ele; cenario/HUD desenhados por codigo.
 * pt-BR. 0.9.30: modo 3 CONTRA 3 (times estilo KOF, eliminacao
 * sequencial com o vencedor ficando em campo) e ASSOMBRADO,
 * 7o lutador selecionavel e chefao final do Arcade: sombra de
 * olhos vermelhos que copia e troca o estilo dos lutadores.
 * 0.9.29: sons improvisados originais sintetizados por
 * codigo (PCM, sem asset de terceiros e sem voz imitada):
 * efeitos com timbre proprio por lutador, sons de menu e uma
 * musica em loop por cenario (+ tema de menu fora da luta),
 * temporarios ate as gravacoes reais. 0.9.28: PvP local via
 * Wi-Fi Direct ou Bluetooth (RFCOMM) e online via TCP na porta
 * 7777, host autoritativo
 * (quem cria a sala e o PLAYER 1 e simula a luta; o convidado,
 * PLAYER 2, manda os comandos e recebe o estado da luta).
 */
class MainActivity : Activity() {
    private lateinit var jogo: JogoView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        aplicarTelaCheia()
        jogo = JogoView(this)
        setContentView(jogo)
        // Botao voltar do Android (0.30.8): no Android 13+ o
        // gesto/botao passa pelo OnBackInvokedDispatcher; nos
        // antigos, pelo onBackPressed abaixo. Os dois chamam o
        // mesmo voltarAndroid do jogo (pausa/volta, nao fecha).
        if (Build.VERSION.SDK_INT >= 33) {
            onBackInvokedDispatcher.registerOnBackInvokedCallback(
                OnBackInvokedDispatcher.PRIORITY_DEFAULT,
                OnBackInvokedCallback {
                    if (!jogo.voltarAndroid()) finish()
                })
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        if (!jogo.voltarAndroid()) super.onBackPressed()
    }

    /** Tela cheia imersiva adaptavel (0.12.0): esconde barras
     *  de status/navegacao em qualquer smartphone (API nova
     *  com WindowInsetsController, antiga com as flags de
     *  sempre) e aproveita a area do recorte da camera
     *  (notch/furo), pra o jogo ocupar a tela inteira sem
     *  faixa preta. A area de jogo 960x540 continua inteira
     *  e centrada (ver onDraw), entao HUD/controles nunca
     *  sao cortados, seja 16:9, 20:9 ou tablet. */
    private fun aplicarTelaCheia() {
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        if (Build.VERSION.SDK_INT >= 28) {
            window.attributes = window.attributes.apply {
                layoutInDisplayCutoutMode =
                    WindowManager.LayoutParams
                        .LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES
            }
        }
        if (Build.VERSION.SDK_INT >= 30) {
            window.setDecorFitsSystemWindows(false)
            window.insetsController?.let { controlador ->
                controlador.hide(WindowInsets.Type.systemBars())
                controlador.systemBarsBehavior =
                    WindowInsetsController
                        .BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
            }
        } else {
            @Suppress("DEPRECATION")
            window.decorView.systemUiVisibility =
                View.SYSTEM_UI_FLAG_FULLSCREEN or
                    View.SYSTEM_UI_FLAG_HIDE_NAVIGATION or
                    View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY or
                    View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN or
                    View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION or
                    View.SYSTEM_UI_FLAG_LAYOUT_STABLE
        }
    }

    override fun onWindowFocusChanged(hasFocus: Boolean) {
        super.onWindowFocusChanged(hasFocus)
        if (hasFocus) aplicarTelaCheia()
    }

    override fun onPause() {
        super.onPause()
        jogo.pausarLoop()
    }

    override fun onResume() {
        super.onResume()
        aplicarTelaCheia()
        jogo.retomarLoop()
    }

    override fun onDestroy() {
        jogo.encerrarRede()
        super.onDestroy()
    }

    /** Permissao do Wi-Fi Direct (PvP local): Android 13+ usa
     *  NEARBY_WIFI_DEVICES; abaixo, localizacao precisa. */
    fun pedirPermissaoWifi() {
        val permissao = if (Build.VERSION.SDK_INT >= 33)
            Manifest.permission.NEARBY_WIFI_DEVICES
        else Manifest.permission.ACCESS_FINE_LOCATION
        if (checkSelfPermission(permissao) ==
                PackageManager.PERMISSION_GRANTED) {
            jogo.pvpPermissaoResultado(true)
        } else {
            requestPermissions(arrayOf(permissao), 777)
        }
    }

    /** Permissoes do Bluetooth (PvP local): Android 12+ usa
     *  BLUETOOTH_CONNECT/SCAN/ADVERTISE; abaixo, localizacao. */
    fun pedirPermissaoBluetooth() {
        val permissoes = if (Build.VERSION.SDK_INT >= 31) arrayOf(
            Manifest.permission.BLUETOOTH_CONNECT,
            Manifest.permission.BLUETOOTH_SCAN,
            Manifest.permission.BLUETOOTH_ADVERTISE)
        else arrayOf(Manifest.permission.ACCESS_FINE_LOCATION)
        if (permissoes.all { checkSelfPermission(it) ==
                PackageManager.PERMISSION_GRANTED }) {
            jogo.pvpPermissaoBluetoothResultado(true)
        } else requestPermissions(permissoes, 778)
    }

    /** Pede pra ligar o Bluetooth (se estiver desligado). */
    fun pedirLigarBluetooth() {
        try {
            @Suppress("DEPRECATION")
            startActivityForResult(
                Intent(BluetoothAdapter.ACTION_REQUEST_ENABLE), 779)
        } catch (e: Exception) {
            jogo.pvpBluetoothLigadoResultado(false)
        }
    }

    /** Quem cria a sala fica visivel pro amigo achar (3 min). */
    fun pedirBluetoothVisivel() {
        try {
            val intent = Intent(
                BluetoothAdapter.ACTION_REQUEST_DISCOVERABLE)
            intent.putExtra(
                BluetoothAdapter.EXTRA_DISCOVERABLE_DURATION, 180)
            @Suppress("DEPRECATION")
            startActivityForResult(intent, 780)
        } catch (e: Exception) {
            jogo.pvpBluetoothVisivelResultado(false)
        }
    }

    /** Lista de aparelhos Bluetooth pro convidado escolher. */
    fun mostrarAparelhosBluetooth(nomes: List<String>,
            aoEscolher: (Int) -> Unit) {
        AlertDialog.Builder(this)
            .setTitle("Escolha o celular do amigo")
            .setItems(nomes.toTypedArray()) { _, indice ->
                aoEscolher(indice)
            }
            .setNegativeButton("CANCELAR") { _, _ ->
                aoEscolher(-1)
            }
            .show()
    }

    @Deprecated("Deprecated in Java")
    override fun onActivityResult(requestCode: Int,
            resultCode: Int, data: Intent?) {
        super.onActivityResult(requestCode, resultCode, data)
        when (requestCode) {
            779 -> jogo.pvpBluetoothLigadoResultado(
                resultCode == RESULT_OK)
            // Visivel: resultado e a duracao (>0) ou cancelado
            780 -> jogo.pvpBluetoothVisivelResultado(resultCode > 0)
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int,
            permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions,
            grantResults)
        if (requestCode == 777) {
            jogo.pvpPermissaoResultado(grantResults.isNotEmpty() &&
                grantResults[0] == PackageManager.PERMISSION_GRANTED)
        } else if (requestCode == 778) {
            jogo.pvpPermissaoBluetoothResultado(
                grantResults.isNotEmpty() &&
                    grantResults.all {
                        it == PackageManager.PERMISSION_GRANTED
                    })
        }
    }

    /** Dialogo pra digitar o IP do amigo (PvP online, entrar). */
    fun pedirIpAmigo(aoConfirmar: (String) -> Unit) {
        val campo = EditText(this)
        campo.hint = "Ex.: 192.168.0.10"
        campo.inputType = InputType.TYPE_CLASS_TEXT
        campo.setSingleLine(true)
        AlertDialog.Builder(this)
            .setTitle("Entrar na sala do amigo")
            .setMessage("Digite o IP que aparece na tela de quem " +
                "criou a sala:")
            .setView(campo)
            .setPositiveButton("ENTRAR") { _, _ ->
                aoConfirmar(campo.text.toString().trim())
            }
            .setNegativeButton("CANCELAR", null)
            .show()
    }
}

enum class Tela { SPLASH, INTRO, TITULO, MENU, FORMATO, SELECAO,
    LUTA, OPCOES, CREDITOS, PVP, ATTRACT, PONTUACOES, ENDING }
// TIMES virou formato (0.17.0): ARCADE/VERSUS/PVP lutam em
// eliminacao sequencial com formatoN lutadores por lado
// (1 SOLO, 2 DUPLA, 3 TEAM); TREINO segue 1 contra 1 parado.
enum class Modo { ARCADE, VERSUS, TREINO, PVP }

/** Tempo do round INFINITO (0.30.5): sentinela segura 999 --
 *  viaja no START/snapshot do PvP sem overflow e o HUD mostra
 *  o simbolo de infinito em vez de contagem. */
const val TEMPO_INFINITO = 999

data class LutadorDef(
    val nome: String,
    val titulo: String,
    val apelido: String = "",
    val nomeCompleto: String = nome,
    val pele: Int,
    val cabelo: Int,
    val roupa: Int,
    val calca: Int,
    val aura: Int,
    // Pasta dos sprites e nomes das skins
    val pasta: String = "guigo",
    val skins: List<String> = emptyList(),
    // Atributos do arquetipo (padrao = Guigo rapido/magia; Rodolpho Tank
    // tem mais vida/dano e e mais lento, com recuperacao maior)
    val vidaMax: Float = 100f,
    val velocidade: Float = 420f,      // andar (px/s)
    val puloVy: Float = 900f,          // impulso do pulo
    val gravidade: Float = 2750f,
    val danoSoco: Float = 5f,
    val danoChute: Float = 8f,
    val danoEspecial: Float = 12f,
    val velEspecial: Float = 760f,     // velocidade do projetil
    val durSoco: Float = 0.2500f, // 15f tabela unica 60Hz (0.22.0)
    val durChute: Float = 0.4000f, // 24f
    val durEspecial: Float = 0.4833f, // 29f
    // Proporcao UNICA do Darkness pra turma toda (0.30.3,
    // pedido do Guigo): alturaEscala 1.02 pra TODOS (355px de
    // idle na luta) e larguraEscala que iguala a largura do
    // idle a do Darkness (sprite-fonte 201x440): o fator e
    // 201 / largura do idle de cada um. Sprite aprovado sem
    // alteracao de rosto/roupa, so a escala na tela aperta.
    val alturaEscala: Float = 1.02f,
    val larguraEscala: Float = 1f,
    // Rotulo do botao de especial (Alex: SOCAO, ele nao solta magia)
    val botaoEspecial: String = "ESPECIAL"
)

val LUTADORES = listOf(
    LutadorDef("DARKNESS", "Garras das Trevas", apelido = "Of The Moon",
        nomeCompleto = "DARKNESS OF THE MOON", Color.rgb(232, 190, 160), Color.rgb(88, 28, 135),
        Color.rgb(18, 18, 24), Color.rgb(38, 44, 66), Color.rgb(168, 85, 247),
        pasta = "guigo",
        skins = listOf("Trevas Profundas"), alturaEscala = 1.02f,
        larguraEscala = 1.0f, // referencia: ele mesmo
        botaoEspecial = "GARRAS"),
    // Golpes potentes (mecanica tipo Maxima, sem asset SNK):
    // vida 130, soco pesado que empurra, ombrada avancando com
    // armadura leve, agarrão forte e o Punho Sismico, unico
    // projetil do jogo (0.30.1). Death metal/punk e a
    // identidade dele, nao o nome do golpe
    LutadorDef("BATUTA", "Força Bruta · Death Metal Punk", apelido = "O Barbudo",
        nomeCompleto = "BATUTA, O BARBUDO", Color.rgb(226, 172, 138), Color.rgb(36, 28, 26),
        Color.rgb(22, 22, 26), Color.rgb(30, 30, 36), Color.rgb(239, 68, 68),
        pasta = "rodolpho",
        skins = listOf("Clássico"),
        vidaMax = 130f, velocidade = 285f, puloVy = 720f, gravidade = 3150f,
        danoSoco = 9f, danoChute = 13f, danoEspecial = 18f, velEspecial = 780f,
        durSoco = 0.3667f, durChute = 0.5333f, durEspecial = 0.5800f, alturaEscala = 1.02f,
        larguraEscala = 0.7336f, // 201/274: proporcao do Darkness
        botaoEspecial = "SÍSMICO"),
    // Rapido giratorio (mecanica tipo Ramon, sem asset SNK):
    // chute rodado, giro avancando que troca de lado, recuo
    // girando. Samambaia segue no apelido; tema de computador,
    // janela de erro, lag e projetil SAIRAM (0.30.0)
    LutadorDef("NUSCAS", "Giro Rápido · Samambaia", apelido = "Samambaia",
        nomeCompleto = "NUSCAS SAMAMBAIA", Color.rgb(214, 164, 128), Color.rgb(28, 24, 22),
        Color.rgb(52, 84, 44), Color.rgb(36, 40, 48), Color.rgb(74, 222, 128),
        pasta = "nuscas",
        skins = listOf("Camiseta Verde"),
        vidaMax = 102f, velocidade = 472f, puloVy = 880f, gravidade = 2850f,
        danoSoco = 6f, danoChute = 9f, danoEspecial = 11f, velEspecial = 1050f,
        durSoco = 0.2333f, durChute = 0.3667f, durEspecial = 0.3400f, alturaEscala = 1.02f,
        larguraEscala = 0.8204f, // 201/245
        botaoEspecial = "GIRO"),
    // Esforcado atrapalhado (mecanica tipo Shingo, sem asset
    // SNK): chute rodado avancando, critico atrapalhado de vez
    // em quando, tropeco na recuperacao; rap/rimas/mordomia e
    // o quack de pato seguem na personalidade/taunt (0.30.0)
    LutadorDef("PIU", "Esforçado · Rap Bobo", apelido = "Pói Pangua",
        nomeCompleto = "PIU PÓI PANGUA", Color.rgb(214, 164, 128), Color.rgb(28, 24, 22),
        Color.rgb(29, 78, 216), Color.rgb(24, 24, 32), Color.rgb(56, 189, 248),
        pasta = "piu",
        skins = listOf("Azul Detalhado"),
        vidaMax = 90f, velocidade = 480f, puloVy = 960f, gravidade = 2700f,
        danoSoco = 5f, danoChute = 7f, danoEspecial = 11f, velEspecial = 920f,
        durSoco = 0.2333f, durChute = 0.3667f, durEspecial = 0.4000f, alturaEscala = 1.02f,
        larguraEscala = 0.8204f, // 201/245
        botaoEspecial = "RODADO"),
    // Judo (mecanica tipo Daimon, sem asset SNK): agarrões,
    // projecoes, queda pesada e contra-ataque de agarrão; fala
    // muito, drama e bom amigo seguem na personalidade. Sem
    // raio, sem escudo, sem overclock, sem braco gigante
    // (camisa vermelha fiel, proporcao normal) (0.30.0)
    LutadorDef("MUSHI", "Judô · Talento e Drama", apelido = "Sales Mushimba",
        nomeCompleto = "MUSHI SALES MUSHIMBA", Color.rgb(198, 138, 96), Color.rgb(24, 20, 20),
        Color.rgb(20, 20, 26), Color.rgb(26, 26, 32), Color.rgb(34, 211, 238),
        pasta = "mushi",
        skins = listOf("Camisa Vermelha"),
        vidaMax = 122f, velocidade = 322f, puloVy = 790f, gravidade = 3050f,
        danoSoco = 6f, danoChute = 9f, danoEspecial = 16f, velEspecial = 760f,
        durSoco = 0.2833f, durChute = 0.4333f, durEspecial = 0.5000f, alturaEscala = 1.02f,
        larguraEscala = 0.7102f, // 201/283
        botaoEspecial = "AGARRÃO"),
    // Rapido preciso (mecanica tipo Lin, sem asset SNK):
    // avanco baixo, sumico curto e ataque pelas costas com
    // bonus; dramatico/pavio curto segue na personalidade
    // (sem glorificar agressao real) (0.30.0)
    LutadorDef("ALEX", "Preciso · Dramático", apelido = "Freire",
        nomeCompleto = "ALEX FREIRE", Color.rgb(226, 164, 120), Color.rgb(30, 24, 22),
        Color.rgb(18, 18, 22), Color.rgb(30, 34, 44), Color.rgb(249, 115, 22),
        pasta = "alex",
        skins = listOf("Bandana Azul"),
        vidaMax = 104f, velocidade = 488f, puloVy = 900f, gravidade = 2850f,
        danoSoco = 6f, danoChute = 7f, danoEspecial = 12f, velEspecial = 1080f,
        durSoco = 0.2167f, durChute = 0.3333f, durEspecial = 0.3800f, alturaEscala = 1.02f,
        larguraEscala = 0.6931f, // 201/290: normal, nao musculoso
        botaoEspecial = "AVANÇO"),
    // Assombrado: sombra que copia o estilo dos outros. Na luta o
    // def dele vira o do estilo copiado (golpes/comandos/poderes);
    // este def e a identidade na lista/selecao. Olhos/aura
    // vermelhos fixos (0.30.6), sem sprite novo (so tint).
    // Jogavel com balanceamento normal (vida 110, dano do estilo
    // sem bonus); a versao forte e so o chefao final do Arcade.
    LutadorDef("ASSOMBRADO", "Sombra que Copia", apelido = "O Chefão",
        nomeCompleto = "ASSOMBRADO, O CHEFÃO",
        Color.rgb(10, 6, 18), Color.rgb(5, 2, 10),
        Color.rgb(8, 4, 16), Color.rgb(8, 4, 16), Color.rgb(239, 68, 68),
        pasta = "guigo",
        skins = listOf("Olhos Vermelhos"),
        vidaMax = 110f, alturaEscala = 1.02f, larguraEscala = 1.0f)
)

/** Indice do Assombrado na lista (7o lutador, selecionavel). */
val ASSOMBRADO_IDX = LUTADORES.indexOfFirst { it.nome == "ASSOMBRADO" }

/** Olhos/aura do Assombrado: vermelhos fixos (0.30.6, uma
 *  roupa so; o parametro fica so pros chamadores antigos e
 *  qualquer valor vindo de PvP antigo cai no vermelho). */
fun corOlhosAssombrado(skin: Int): Int = Color.rgb(255, 60, 60)

/**
 * Personalidade de movimentacao estilo SNK/KOF (0.9.24): cada
 * lutador se mexe do seu jeito em idle/andar/correr/pular/
 * apanhar/cair, sem mudar dano, vida, hitbox nem velocidade.
 * So ritmo, inclinacao, squash/stretch, poeira e reacao visual.
 */
data class MovimentoPers(
    val idleFreq: Float,   // ritmo da guarda/idle
    val idleAmp: Float,    // quanto balanca no idle
    val andarFreq: Float,  // ritmo do passo andando
    val correrFreq: Float, // ritmo das pernas correndo
    val correrAmp: Float,  // sobe-e-desce correndo
    val inclinacaoCorrida: Float, // tronco pra frente correndo
    val squash: Float,     // forca do agachamento/pouso
    val reacao: Float,     // exagero ao apanhar (tank aguenta)
    val poeira: Float,     // poeira nos pes/pouso
    val prePulo: Float,    // duracao do agachamento do pulo
    val rastroAlfa: Float  // forca do fantasma da corrida
)

fun movimentoPers(def: LutadorDef): MovimentoPers = when (def.nome) {
    // Elegante e sombrio: guarda calma, corrida fluida e baixa
    "DARKNESS" -> MovimentoPers(3.2f, 2.2f, 20f, 30f, 7f, 7f, 0.9f, 0.85f, 0.9f, 0.055f, 0.30f)
    // Pesado tank: passo lento e forte, pouso com muita poeira,
    // apanha sem dobrar tanto
    "BATUTA" -> MovimentoPers(2.6f, 1.5f, 16f, 26f, 10f, 10f, 1.35f, 0.65f, 1.55f, 0.070f, 0.20f)
    // Giratorio rapido: guarda viva, passo leve e inclinado
    "NUSCAS" -> MovimentoPers(6.5f, 3.5f, 26f, 37f, 9f, 10f, 0.95f, 0.95f, 0.9f, 0.045f, 0.32f)
    // Rap bobo saltitante: vive pulando no lugar no ritmo do
    // beat, reage exagerado, pernas rapidinhas
    "PIU" -> MovimentoPers(9f, 6f, 28f, 38f, 11f, 9f, 1.2f, 1.25f, 1.0f, 0.045f, 0.28f)
    // Judo: base firme e baixa, pouso pesado, pouco rastro
    "MUSHI" -> MovimentoPers(3.4f, 2f, 17f, 27f, 7f, 6f, 1.15f, 0.75f, 1.25f, 0.060f, 0.20f)
    // Preciso e baixo: ginga curta, tronco pra frente, rastro forte
    else -> MovimentoPers(7.5f, 3f, 27f, 38f, 8f, 12f, 0.95f, 0.9f, 0.95f, 0.040f, 0.36f)
}

/**
 * Animacao frame a frame estilo MUGEN (0.15.0): cada estado e um
 * CLIP de quadros discretos com duracao DESIGUAL em ticks de
 * 60Hz (igual ao [Begin Action] do MUGEN: quadro segurado mais
 * tempo na antecipacao/impacto, menos na transicao). Cada quadro
 * tem pose desenhada existente + offset/escala/rotacao proprios,
 * smear (arco de movimento) e ghost (fantasma translucido), e as
 * CAIXAS do quadro: hurtbox (azul, corpo que apanha) e hitbox
 * (vermelha, so nos quadros de golpe) - as MESMAS caixas usadas
 * na colisao e no treino, nao desenho decorativo.
 * Eixo consistente: origem no meio dos pes (dx positivo = pra
 * frente, dy negativo = pra cima); escala e rotacao giram em
 * torno dos pes, entao o pe de apoio nao desliza entre quadros.
 * CaixaAnim: x = esquerda em relacao ao eixo (frente positiva),
 * y = base acima dos pes, w/h = largura/altura, tudo em px da
 * resolucao virtual antes da escala de altura do lutador.
 * 0.20.0: cada clip usa QUADROS DESENHADOS novos (folhas
 * tools/folhas-v20, 16 por lutador das poses fieis aprovadas)
 * em sequencia; offset/escala/rotacao/smear/ghost do motor
 * viraram so tempero por cima do desenho, nao o movimento.
 */
data class CaixaAnim(val x: Float, val y: Float,
    val w: Float, val h: Float)

data class QuadroAnim(val pose: String, val ticks: Int,
    val dx: Float = 0f, val dy: Float = 0f,
    val escX: Float = 1f, val escY: Float = 1f,
    val rot: Float = 0f, val smear: Float = 0f,
    val ghost: Float = 0f,
    val hurt: CaixaAnim = CaixaAnim(-44f, 4f, 88f, 322f),
    val hit: CaixaAnim? = null)

data class ClipAnim(val nome: String,
    val quadros: List<QuadroAnim>, val loop: Boolean = true) {
    val ticksTotal: Int get() = quadros.sumOf { it.ticks }
}

// Hurtboxes-base por postura (0.25.0: cobrem o CORPO DESENHADO
// de 348px -- tronco/cabeca/pernas; cabelo e ponta de roupa
// ficam fora, como no KOF. Antes eram 64x205 genericas, bem
// menores que o sprite: soco no rosto visual nao encostava na
// caixa e a faisca nascia longe do contato real.)
private val HURT_PE = CaixaAnim(-44f, 4f, 88f, 322f)
private val HURT_AGACHADO = CaixaAnim(-50f, 2f, 100f, 205f)
private val HURT_AR = CaixaAnim(-42f, 16f, 84f, 286f)
private val HURT_CAIDO = CaixaAnim(-98f, 0f, 196f, 54f)
private val HURT_GUARDA = CaixaAnim(-43f, 4f, 86f, 316f)
// Pushbox (0.25.0): corpo que empurra o outro, mais estreita
// que a hurtbox e so ate o tronco -- e ela que impede um
// lutador atravessar o outro no chao (verde no treino).
private val PUSH_CORPO = CaixaAnim(-40f, 0f, 80f, 252f)
// Hitboxes SO no membro ativo, na altura/largura do desenho
// (0.25.0): punho do soco na altura do ombro/rosto, pe do chute
// alto, mao/energia do especial. A frente da caixa fica na
// ponta do punho/pe desenhado (conferido pose a pose), entao
// contato visual = contato de caixa = ponto da faisca.
private val HIT_SOCO = CaixaAnim(34f, 222f, 80f, 66f)
private val HIT_SOCO2 = CaixaAnim(34f, 226f, 68f, 58f)
private val HIT_CHUTE = CaixaAnim(32f, 196f, 84f, 78f)
private val HIT_CHUTE2 = CaixaAnim(32f, 202f, 72f, 68f)
private val HIT_ESP = CaixaAnim(34f, 178f, 86f, 94f)
private val HIT_ESP2 = CaixaAnim(34f, 186f, 74f, 84f)

// Idle/guarda: 6 quadros, respiracao segurada nas pontas
val CLIP_IDLE = ClipAnim("idle", listOf(
    QuadroAnim("idle", 8, dy = 0f, hurt = HURT_PE),
    QuadroAnim("idle2", 5, dy = -3f, escY = 1.01f, rot = 1f,
        hurt = HURT_PE.copy(h = 316f)),
    QuadroAnim("idle3", 7, dy = -5f, escY = 1.015f, rot = 1f,
        hurt = HURT_PE.copy(h = 302f)),
    QuadroAnim("idle2", 5, dy = -3f, escY = 1.01f,
        hurt = HURT_PE.copy(h = 316f)),
    QuadroAnim("idle", 9, dy = 0f, escY = 0.99f, rot = -1f,
        hurt = HURT_PE.copy(h = 308f)),
    QuadroAnim("idle3", 6, dy = -2f, hurt = HURT_PE)))
// Andar: 8 quadros (passo completo; recuar toca o clip ao contrario).
// 0.23.0 anti-deslize: dx=0 em todos (o eixo e o pe de apoio; dx
// variando empurrava o pe plantado) e timing SEGURADO no contato
// (6t) e na passagem (5t), transicao curta (2t): a fase vem da
// distancia (fasePasso), os ticks so pesam cada quadro no ciclo.
val CLIP_ANDAR = ClipAnim("andar", listOf(
    QuadroAnim("andar", 6, dx = 0f, dy = 0f, rot = 2f),
    QuadroAnim("andar3", 2, dx = 0f, dy = -3f, rot = 3f,
        hurt = HURT_PE.copy(h = 316f)),
    QuadroAnim("andar2", 5, dx = 0f, dy = -5f, rot = 2f,
        hurt = HURT_PE.copy(h = 302f)),
    QuadroAnim("andar3", 2, dx = 0f, dy = -2f, rot = 1f),
    QuadroAnim("andar", 6, dx = 0f, dy = 0f, rot = 2f),
    QuadroAnim("andar3", 2, dx = 0f, dy = -3f, rot = 3f,
        hurt = HURT_PE.copy(h = 316f)),
    QuadroAnim("andar2", 5, dx = 0f, dy = -5f, rot = 2f,
        hurt = HURT_PE.copy(h = 302f)),
    QuadroAnim("andar3", 2, dx = 0f, dy = -2f, rot = 1f)))
// Correr: 8 quadros, timing DISTINTO do andar (0.23.0): contato
// curto (3t), voo segurado (4t na passada alta), transicao 1t --
// corrida le como impulsao+voo, nao como andar acelerado. dx=0
// igual ao andar (pe de apoio ancorado; avanco e so o x real).
val CLIP_CORRER = ClipAnim("correr", listOf(
    QuadroAnim("correr", 3, dx = 0f, dy = 0f, rot = 4f,
        hurt = HURT_PE.copy(x = -46f, h = 302f)),
    QuadroAnim("correr3", 1, dx = 0f, dy = -6f, rot = 5f,
        smear = 0.3f, ghost = 0.20f,
        hurt = HURT_PE.copy(x = -32f, h = 306f)),
    QuadroAnim("correr2", 4, dx = 0f, dy = -9f, rot = 4f,
        ghost = 0.14f, hurt = HURT_PE.copy(x = -45f, h = 308f)),
    QuadroAnim("correr3", 1, dx = 0f, dy = -4f, rot = 5f,
        smear = 0.2f, hurt = HURT_PE.copy(x = -46f, h = 304f)),
    QuadroAnim("correr", 3, dx = 0f, dy = 0f, rot = 4f,
        hurt = HURT_PE.copy(x = -46f, h = 302f)),
    QuadroAnim("correr3", 1, dx = 0f, dy = -6f, rot = 5f,
        smear = 0.3f, ghost = 0.20f,
        hurt = HURT_PE.copy(x = -32f, h = 306f)),
    QuadroAnim("correr2", 4, dx = 0f, dy = -9f, rot = 4f,
        ghost = 0.14f, hurt = HURT_PE.copy(x = -45f, h = 308f)),
    QuadroAnim("correr3", 1, dx = 0f, dy = -4f, rot = 5f,
        smear = 0.2f, hurt = HURT_PE.copy(x = -46f, h = 304f))))
// Pular: 5 quadros pela velocidade vertical (subida/apice/queda)
val CLIP_PULAR = ClipAnim("pular", listOf(
    QuadroAnim("agachar2", 3, escX = 0.95f, escY = 1.06f, rot = -4f,
        hurt = HURT_AR.copy(y = 30f, h = 282f)),
    QuadroAnim("pular2", 4, escX = 0.98f, escY = 1.02f, rot = -1f,
        hurt = HURT_AR.copy(y = 25f)),
    QuadroAnim("pular", 6, rot = 1f, hurt = HURT_AR.copy(y = 19f)),
    QuadroAnim("pular2", 4, escX = 1.01f, escY = 0.99f, rot = 4f,
        hurt = HURT_AR.copy(y = 14f)),
    QuadroAnim("pular", 3, escX = 1.03f, escY = 0.97f, rot = 6f,
        smear = 0.15f, hurt = HURT_AR.copy(y = 10f))), loop = false)
// Soco: 5 quadros = 2 antecipacao + 2 golpe (hitbox) + 1 recuperacao
val CLIP_SOCO = ClipAnim("soco", listOf(
    QuadroAnim("soco2", 4, dx = -6f, dy = 1f, escY = 0.98f, rot = -3f),
    QuadroAnim("soco2", 2, dx = -10f, dy = 2f, escX = 1.02f,
        escY = 0.96f, rot = -5f, smear = 0.15f),
    QuadroAnim("soco", 3, dx = 16f, escX = 1.05f, escY = 0.99f,
        rot = 5f, smear = 1f, ghost = 0.35f,
        hurt = HURT_PE.copy(x = -46f, h = 306f), hit = HIT_SOCO),
    QuadroAnim("soco", 2, dx = 11f, escX = 1.02f, rot = 3f,
        smear = 0.55f, ghost = 0.18f,
        hurt = HURT_PE.copy(x = -48f, h = 308f), hit = HIT_SOCO2),
    QuadroAnim("idle2", 5, dx = 2f, rot = 0f)), loop = false)
// Chute: 5 quadros, antecipacao mais longa e recuperacao pesada
val CLIP_CHUTE = ClipAnim("chute", listOf(
    QuadroAnim("chute2", 5, dx = -5f, dy = 1f, escY = 0.98f, rot = -2f),
    QuadroAnim("chute2", 2, dx = -9f, dy = 2f, escX = 1.02f,
        escY = 0.95f, rot = -4f, smear = 0.15f),
    QuadroAnim("chute", 3, dx = 13f, escX = 1.04f, rot = 7f,
        smear = 1f, ghost = 0.35f,
        hurt = HURT_PE.copy(x = -46f, h = 304f), hit = HIT_CHUTE),
    QuadroAnim("chute", 3, dx = 9f, escX = 1.02f, rot = 4f,
        smear = 0.55f, ghost = 0.18f,
        hurt = HURT_PE.copy(x = -48f, h = 306f), hit = HIT_CHUTE2),
    QuadroAnim("idle2", 6, dx = 1f, rot = 0f)), loop = false)
// Especial: 5 quadros, carrega na pose do poder antes de soltar
val CLIP_ESPECIAL = ClipAnim("especial", listOf(
    QuadroAnim("especial2", 6, dx = -6f, dy = 1f, escY = 0.97f, rot = -3f),
    QuadroAnim("especial2", 3, dx = -8f, dy = 2f, escX = 1.03f,
        escY = 0.95f, rot = -5f, smear = 0.2f, ghost = 0.12f),
    QuadroAnim("especial", 4, dx = 18f, escX = 1.06f, rot = 6f,
        smear = 1f, ghost = 0.38f,
        hurt = HURT_PE.copy(x = -45f, h = 308f), hit = HIT_ESP),
    QuadroAnim("especial", 3, dx = 12f, escX = 1.03f, rot = 3f,
        smear = 0.55f, ghost = 0.20f,
        hurt = HURT_PE.copy(x = -47f, h = 310f), hit = HIT_ESP2),
    QuadroAnim("idle2", 7, dx = 2f, rot = 0f)), loop = false)
// Apanhar (0.25.0): pes PLANTADOS no chao, so o tronco recua
// (rotacao pequena em torno dos pes; antes -9 graus do clip +
// ate -15 da reacao inclinava o corpo inteiro e os pes saiam
// do chao, parecendo flutuar). So golpe pesado/K.O. lanca.
val CLIP_APANHAR = ClipAnim("apanhar", listOf(
    QuadroAnim("hit2", 3, dx = -7f, escX = 1.02f, escY = 0.97f,
        rot = -3.5f, ghost = 0.16f,
        hurt = HURT_PE.copy(x = -52f, w = 92f, h = 302f)),
    QuadroAnim("hit", 5, dx = -6f, escY = 0.98f, rot = -2.5f,
        ghost = 0.10f, hurt = HURT_PE.copy(x = -50f, w = 92f, h = 304f)),
    QuadroAnim("hit2", 5, dx = -4f, escY = 0.99f, rot = -1.5f,
        hurt = HURT_PE.copy(x = -48f, w = 90f, h = 306f)),
    QuadroAnim("idle2", 4, dx = -1f, rot = -0.5f,
        hurt = HURT_PE.copy(x = -47f))), loop = false)
// Bloquear: 3 quadros (recebe, segura a guarda, solta)
val CLIP_BLOQUEAR = ClipAnim("bloquear", listOf(
    QuadroAnim("bloquear2", 3, dx = -6f, escY = 0.97f, rot = -4f,
        ghost = 0.15f, hurt = HURT_GUARDA.copy(x = -50f)),
    QuadroAnim("bloquear", 6, dx = -3f, escY = 0.98f, rot = -2f,
        hurt = HURT_GUARDA),
    QuadroAnim("bloquear2", 4, dx = 0f, rot = 0f,
        hurt = HURT_GUARDA.copy(h = 308f))))
// Agachar: 3 quadros (desce, segura embaixo, sobe)
val CLIP_AGACHAR = ClipAnim("agachar", listOf(
    QuadroAnim("agachar2", 4, dy = 0f, escY = 1f, hurt = HURT_AGACHADO),
    QuadroAnim("agachar", 7, dy = -2f, escY = 0.98f, rot = 1f,
        hurt = HURT_AGACHADO.copy(h = 198f)),
    QuadroAnim("agachar2", 4, dy = 0f, escY = 1f, hurt = HURT_AGACHADO)))
// Cair (K.O.): 6 quadros, do impacto ate o corpo assentado no chao
val CLIP_CAIR = ClipAnim("cair", listOf(
    QuadroAnim("hit2", 3, dx = -10f, dy = 0f, escY = 0.97f,
        rot = -6f, ghost = 0.18f,
        hurt = HURT_PE.copy(x = -54f, w = 94f, h = 190f)),
    QuadroAnim("cair2", 3, dx = -20f, dy = 0f, escY = 0.95f,
        rot = -13f, ghost = 0.12f,
        hurt = CaixaAnim(-78f, 8f, 150f, 128f)),
    QuadroAnim("cair2", 4, dx = -30f, dy = 0f, rot = -8f,
        hurt = HURT_CAIDO.copy(h = 66f)),
    QuadroAnim("cair", 5, dx = -32f, dy = 0f, rot = -2f,
        hurt = HURT_CAIDO.copy(h = 58f)),
    QuadroAnim("cair", 9, dx = -32f, dy = 1f, rot = 1f,
        hurt = HURT_CAIDO),
    QuadroAnim("cair", 12, dx = -32f, dy = 0f, rot = 0f,
        hurt = HURT_CAIDO)), loop = false)
// Levantar: 5 quadros do chao de volta pra guarda
val CLIP_LEVANTAR = ClipAnim("levantar", listOf(
    QuadroAnim("levantar", 5, dy = 0f, escY = 0.92f, rot = -3f,
        hurt = CaixaAnim(-58f, 2f, 116f, 74f)),
    QuadroAnim("levantar", 4, dy = -2f, escY = 0.95f, rot = -2f,
        hurt = CaixaAnim(-54f, 4f, 104f, 118f)),
    QuadroAnim("levantar", 4, dy = -4f, escY = 0.98f, rot = -1f,
        hurt = CaixaAnim(-50f, 6f, 96f, 158f)),
    QuadroAnim("agachar2", 3, dy = -2f, escY = 1f, rot = 0f,
        hurt = HURT_AGACHADO),
    QuadroAnim("idle2", 4, dy = 0f, rot = 0f, hurt = HURT_PE)),
    loop = false)
// Taunt: 4 quadros de provocacao
val CLIP_TAUNT = ClipAnim("taunt", listOf(
    QuadroAnim("taunt2", 6, dy = 0f, rot = 2f),
    QuadroAnim("taunt", 4, dy = -3f, escY = 1.02f, rot = 4f),
    QuadroAnim("taunt2", 7, dy = -1f, rot = 0f),
    QuadroAnim("idle2", 5, dy = 0f, rot = 2f)), loop = false)
// Vitoria: 4 quadros em loop
val CLIP_VITORIA = ClipAnim("vitoria", listOf(
    QuadroAnim("vitoria2", 7, dy = 0f),
    QuadroAnim("vitoria", 5, dy = -5f, escY = 1.02f, rot = -2f),
    QuadroAnim("vitoria2", 8, dy = -2f, rot = 0f),
    QuadroAnim("idle3", 6, dy = -3f, escY = 1.01f, rot = -1f)))

/** Todos os clips, pra conferir contagem/treino/documentacao. */
val CLIPS_ANIM = listOf(CLIP_IDLE, CLIP_ANDAR, CLIP_CORRER,
    CLIP_PULAR, CLIP_SOCO, CLIP_CHUTE, CLIP_ESPECIAL, CLIP_APANHAR,
    CLIP_BLOQUEAR, CLIP_AGACHAR, CLIP_CAIR, CLIP_LEVANTAR,
    CLIP_TAUNT, CLIP_VITORIA)


/**
 * Estilo mecanico de cada lutador (0.9.25), inspirado na logica
 * do KOF 2002 mas com numeros proprios nossos (sem asset nem
 * codigo da SNK): tempos de startup/ativo de soco, chute e
 * especial, corrida, dash, pulo baixo (hop), recuperacao de
 * pouso e empurrao. A recuperacao de cada golpe e o que sobra
 * da duracao total que ja existia (durSoco/durChute/
 * durEspecial), entao dano, vida e duracao total nao mudam:
 * muda como o tempo do golpe e dividido e sentido.
 */
data class EstiloMecanica(
    val startupSoco: Float, val ativoSoco: Float,
    val startupChute: Float, val ativoChute: Float,
    val startupEspecial: Float, val ativoEspecial: Float,
    val corridaMult: Float,      // velocidade da corrida x andar
    val dashFrenteT: Float,      // duracao do dash pra frente
    val dashTrasT: Float,        // duracao do dash pra tras
    val dashTrasInvuln: Float,   // invulnerabilidade do dash tras
    val hopFator: Float,         // impulso do pulo baixo x pulo alto
    val pousoHop: Float,         // recuperacao ao pousar do hop
    val pousoPulo: Float,        // recuperacao ao pousar do pulo alto
    val empurraoMult: Float      // forca do pushback dos golpes
)

fun estiloMecanica(def: LutadorDef): EstiloMecanica = when (def.nome) {
    // Elegante: startup curto, recuperacao enxuta, dash tras
    // bem evasivo, empurrao leve (fica colado pro combo)
    "DARKNESS" -> EstiloMecanica(0.0667f, 0.0500f, 0.1167f, 0.0667f,
        0.1667f, 0.0500f, 2.15f, 0.15f, 0.18f, 0.14f, 0.52f,
        0.045f, 0.080f, 0.95f)
    // Pesado: startup e recuperacao longos, ativo longo, corrida
    // e dash tras mais lentos com invulnerabilidade curta,
    // pouso pesado e empurrao forte
    "BATUTA" -> EstiloMecanica(0.1000f, 0.0667f, 0.1667f, 0.0667f,
        0.2167f, 0.0500f, 1.85f, 0.17f, 0.20f, 0.09f, 0.50f,
        0.060f, 0.110f, 1.38f) // soco pesado EMPURRA (0.30.0)
    // Giratorio rapido: startup curto, ativo varrendo, corrida
    // e dash ageis, empurrao leve (fica colado pro giro)
    "NUSCAS" -> EstiloMecanica(0.0600f, 0.0550f, 0.0950f, 0.0750f,
        0.0900f, 0.1000f, 2.35f, 0.14f, 0.16f, 0.13f, 0.56f,
        0.038f, 0.070f, 0.92f)
    // Esforcado atrapalhado: sai rapido, hop saltitante alto,
    // recuperacao um pouco maior (tropeco), empurrao fraquinho
    "PIU" -> EstiloMecanica(0.0600f, 0.0500f, 0.1050f, 0.0750f,
        0.1200f, 0.0900f, 2.25f, 0.14f, 0.16f, 0.13f, 0.58f,
        0.035f, 0.065f, 0.82f)
    // Judo: tempos firmes, agarrão prepara mais e projeta com
    // empurrao de queda pesada; corrida sem pressa
    "MUSHI" -> EstiloMecanica(0.0850f, 0.0500f, 0.1300f, 0.0600f,
        0.1700f, 0.0800f, 1.95f, 0.16f, 0.19f, 0.10f, 0.50f,
        0.052f, 0.095f, 1.22f)
    // Preciso: soco/chute quase na hora, avanco baixo com ativo
    // longo, corrida/dash dos mais rapidos
    else -> EstiloMecanica(0.0500f, 0.0500f, 0.0850f, 0.0550f,
        0.1000f, 0.0950f, 2.40f, 0.13f, 0.15f, 0.14f, 0.56f,
        0.036f, 0.065f, 1.00f)
}

/** Tempos de um golpe em segundos: startup (preparacao, ainda
 *  nao acerta), ativo (janela que acerta) e recuperacao (volta
 *  pra guarda; so cancela na janela de cancelamento). */
data class TemposGolpe(val startup: Float, val ativo: Float,
    val recuperacao: Float)

fun temposGolpe(def: LutadorDef, tipo: Int, durTotal: Float): TemposGolpe {
    val e = estiloMecanica(def)
    val (startup, ativo) = when (tipo) {
        1 -> e.startupSoco to e.ativoSoco
        2 -> e.startupChute to e.ativoChute
        3 -> e.startupEspecial to e.ativoEspecial
        // Forte (baixo+especial): prepara e fica ativo um pouco mais
        5 -> e.startupEspecial * 1.18f to e.ativoEspecial * 1.15f
        // Unico (cima+especial): efeito sai no fim do startup
        6 -> e.startupEspecial * 0.80f to 0.070f
        // Frente+especial: avanco rapido, ativo durante o avanco
        7 -> e.startupEspecial * 0.70f to min(0.11f, durTotal * 0.35f)
        // Tras+especial: recuo quase imediato
        8 -> 0.025f to 0.070f
        else -> 0.10f to 0.10f // taunt: so provocacao
    }
    return TemposGolpe(startup, ativo,
        max(0.03f, durTotal - startup - ativo))
}

// Oponente e o proximo da lista (Darkness -> Batuta -> Nuscas -> Piu -> Mushi -> Alex -> ...)
fun outroLutador(i: Int): Int = (i + 1) % LUTADORES.size

class Projetil(var x: Float, var y: Float, val vx: Float, val dono: Int, val dano: Float,
    val folhaTech: Boolean = false, val notaMusical: Boolean = false,
    val raioCibernetico: Boolean = false,
    // 0.24.0: magia do Darkness = chama/garra das trevas alongada
    // (preto-roxo, nucleo claro, rastro) -- nunca bola/orbe roxo
    val chamaTrevas: Boolean = false,
    // 0.30.1: Punho Sismico do Batuta (arcos laranja/vermelho,
    // nunca bola roxa); forte = versao de 50 que derruba
    val punhoSismico: Boolean = false,
    val forte: Boolean = false)

// Efeito visual (0.9.24): tipo 0 poeira, 1 anel de impacto,
// 2 linha de velocidade, 3 anel no chao (pouso), 4 faisca em linha
class Efeito(var x: Float, var y: Float, var vx: Float, var vy: Float,
    var vida: Float, val vidaMax: Float, val cor: Int,
    val tamanho: Float, val tipo: Int)

// Fantasma do rastro da corrida/dash estilo KOF (0.9.24)
class Rastro(val x: Float, val baseY: Float, val virado: Int,
    val pose: String, val def: LutadorDef, val skin: Int,
    var vida: Float, val vidaMax: Float)

class Lutador(var def: LutadorDef, var x: Float, val lado: Int, var skin: Int = 1) {
    var y = 0f                 // altura acima do chao (0 = no chao)
    var vx = 0f
    var vy = 0f
    var virado = if (lado == 0) 1 else -1
    var vida = def.vidaMax
    var vidaExibida = -1f // HUD 0.9.32: dano branco atrasado
    var energia = 30f
    var agachado = false
    var andando = 0            // -1, 0, 1
    var ataque = 0             // 0 nenhum, 1 soco, 2 chute, 3 especial, 4 taunt,
                               // 5 forte (baixo), 6 unico (cima), 7 frente+especial,
                               // 8 tras+especial
    var ataqueT = 0f           // tempo restante do ataque
    var ataqueDur = 0f         // duracao total do ataque atual
    var jaAcertou = false
    var hitstun = 0f
    var blockstun = 0f   // travado defendendo (0.9.25): nao age,
                         // mas segue defendendo a sequencia
    // Frame data do golpe atual (0.9.25): startup/ativo/
    // recuperacao em segundos, somando ataqueDur
    var ataqueStartup = 0f
    var ataqueAtivoT = 0f
    var ataqueRecuperacao = 0f
    var ataqueConectou = false // acertou ou foi defendido: abre cancel
    // Efeitos que so saem no fim do startup (0.9.25)
    var projetilPendente = false
    var projetilForte = false
    var impulsoPendente = false
    var impulsoGolpeVx = 0f
    var impulsoGolpeVy = 0f
    var unicoPendente = false
    var pousoRecuperacao = 0f // recuperacao curta ao pousar
    var defendendo = false
    var vitorias = 0
    var caido = false
    var piscar = 0f
    // lagT/escudoT/overclockT: temas removidos na 0.30.0 (sem
    // lag do Nuscas, sem escudo/overclock do Mushi); os campos
    // ficam so pra compatibilidade do snapshot PvP antigo e
    // ninguem mais os liga nem eles tem efeito na fisica
    var lagT = 0f
    var invulnT = 0f     // teleporte/sumico/dash tras
    var dancaT = 0f      // Piu: esforco/taunt (unico)
    var patoT = 12f + Random.nextFloat() * 16f
                         // Piu: quack no idle, tipo espirro (raro)
    var escudoT = 0f     // removido na 0.30.0 (so protocolo)
    var overclockT = 0f  // removido na 0.30.0 (so protocolo)
    // Estilos KOF da turma (0.30.0): rotulo do golpe atual
    // (treino), agarrão que ignora defesa e projeta, derruba,
    // lanca pro juggle, troca de lado no acerto (Nuscas),
    // janela de contra-ataque de agarrão (Mushi), bonus pelas
    // costas (Alex) e contador do critico atrapalhado (Piu)
    var golpeRotulo = ""
    var golpeAgarrao = false
    var golpeDerruba = false
    var golpeLanca = false
    var golpeTrocaLado = false
    var contraT = 0f
    var costasT = 0f
    var contadorEspecial = 0
    // Movimentacao estilo KOF (0.9.15)
    var dashT = 0f       // tempo restante do dash (toque duplo)
    var dashDir = 0      // direcao do dash (-1 tras, 1 frente em tela)
    var correndo = false // corrida segurando pra frente
    var puloCortado = false // soltou cima cedo = pulo baixo
    var puloCorrida = false // pulou correndo/dash: pousar segurando frente retoma a corrida
    // Golpe direcional atual (tipo 7 frente / 8 tras, 0.9.18)
    var golpeDano = 0f
    var golpeAlcance = 0f
    var golpeEmpurrao = 0f
    // 0.27.0: baixo+soco/chute = golpe baixo (rasteira derruba);
    // no ar so um soco/chute por pulo (sem spam aereo)
    var golpeBaixo = false
    var ataqueAereoFeito = false
    // 0.29.0 Garras das Trevas (so Darkness, e o Assombrado
    // copiando o estilo dele): etapa da sequencia de rasgos
    // (1 descendente/largo, 2 cruzado, 3 gancho), dano proprio
    // do rasgo atual e o efeito do fechamento (lancar pro
    // juggle ou derrubar), conforme o comando. Zera quando o
    // golpe termina, erra a janela, e defendido ou apanha:
    // sequencia so continua cancelando no HIT, igual KOF.
    var garraEtapa = 0
    var garraDano = 0f
    var garraLanca = false
    var garraDerruba = false
    var garraRotulo = "" 
    // Animacao fluida estilo KOF (0.9.24), so visual/tempo de pulo:
    // pre-pulo agachado (squash) antes do impulso, pouso com
    // compressao, reacao por tipo de golpe, bloqueio, cair/levantar
    var puloPreT = 0f      // tempo restante do agachamento do pulo
    var puloPreVy = 0f     // impulso guardado pro fim do pre-pulo
    var puloPreVx = 0f     // momento horizontal guardado
    var impulsoT = 0f      // esticada logo depois de sair do chao
    var pousoT = 0f        // compressao do pouso
    var pousoForca = 0f    // forca do pouso (velocidade da queda)
    var agachamento = 0f   // 0 em pe, 1 agachado (transicao suave)
    var passoT = 0f        // ritmo dos passos da corrida (poeira)
    // 0.23.0 anti-deslize: fase do ciclo de andar/correr em
    // CICLOS completos, avancada pela distancia real percorrida
    // (sinal = sentido em relacao ao virado: recuar anda pra tras
    // no ciclo). ultimoMeioPasso detecta o contato (poeira/som).
    var fasePasso = 0f
    var ultimoMeioPasso = 0
    var rastroT = 0f       // ritmo do fantasma da corrida/dash
    var flashImpactoT = 0f // silhueta branca de 1 tick no defensor (0.25.0)
    var corridaVel = 0f    // velocidade atual da corrida c/ aceleracao (0.25.0)
    var reacaoT = 0f       // tempo da reacao ao golpe recebido
    var reacaoDur = 0f
    var reacaoTipo = 0     // tipo do golpe recebido (1 soco, 2 chute...)
    var reacaoForca = 0f
    var bloqueioT = 0f     // reacao de defesa (escudo + recuo curto)
    var recuoT = 0f        // recuo visual de quem acertou o golpe
    var caidoT = 0f        // tempo caido (animacao da queda no K.O.)
    var levantarT = 0f     // levantando no comeco do round
    var somDashAnterior = 0f // dash do frame anterior (som 0.9.29)
    // Assombrado (0.9.30): forma padrao = silhueta de pessoa em guarda de
    // olhos brilhantes (cor da skin); durante um golpe, vira a
    // silhueta do personagem dono do golpe. def e o estilo
    // copiado no momento e troca durante a luta; skin e a cor
    // dos olhos/aura. chefeForte = so o chefao final do Arcade
    // (vida 170, dano +25%); jogavel e normal (vida 110).
    var assombrado = false
    var chefeForte = false
    var silhuetaVisual = false // so desenho (time da CPU na selecao)
    var vidaMaxPropria = 0f // 0 = vida normal do estilo copiado
    var estiloIdx = -1 // indice do estilo copiado (Assombrado)
    var trocaEstiloT = 8f // tempo ate trocar de estilo
    var limiaresEstilo = 0 // tercos de vida ja perdidos
    fun vidaMaxAtual(): Float =
        if (vidaMaxPropria > 0f) vidaMaxPropria else def.vidaMax

    fun ocupado(): Boolean = ataque > 0 || hitstun > 0f ||
        blockstun > 0f || pousoRecuperacao > 0f || caido || puloPreT > 0f
    /** Tempo ja decorrido do golpe atual (0 = acabou de apertar). */
    fun decorridoAtaque(): Float = ataqueDur - ataqueT
    fun noChao(): Boolean = y <= 0.5f
}

/** Estado do toque duplo (dash), segurar pra frente (corrida) e
 *  pulo baixo/alto de UM jogador. Cada lutador controlado por
 *  gente tem o seu: o jogador local e, no PvP, o amigo remoto
 *  (cujos comandos chegam pela rede e sao aplicados no host). */
class EstadoEntrada {
    var prevEsq = false
    var prevDir = false
    var prevCima = false
    var ultimoToqueDir = 0
    var ultimoToqueT = -1f
    var segurandoFrenteT = 0f
    fun reiniciar() {
        prevEsq = false; prevDir = false; prevCima = false
        ultimoToqueDir = 0; ultimoToqueT = -1f; segurandoFrenteT = 0f
    }
}

class JogoView(context: Context) : View(context) {

    // Resolucao virtual: tudo e desenhado em 960x540 e escalado pra tela.
    private val VW = 960f
    private val VH = 540f
    // 0.9.33: lutador GRANDE tipo video de luta 2D - 330px de base
    // (61% da altura da tela, antes 252px/47%) e chao mais baixo
    // (468) pra cabeca nao colar no HUD. So visual: mecanicas,
    // alcances, hitboxes, PvP e sons nao mudam.
    private val CHAO = 474f
    private val ALTURA_LUTADOR = 348f
    // Fator 330/252: escala os offsets em px do desenho (smear,
    // escudo, aura, deslocamentos) junto com o sprite maior
    private val FATOR_TAMANHO = 1.38f

    private val p = Paint(Paint.ANTI_ALIAS_FLAG)
    // Desenho dos menus 0.18.0: caminho/retangulo reutilizados
    // e lutadores de vitrine em cache (nada de alocacao por
    // frame nas telas de menu)
    private val caminhoPainel = Path()
    private val caminhoTemp = Path() // barras/feixes (0.27.0)
    private val retTemp = RectF()
    // Gradientes fixos do cenario em cache (0.27.0: antes eram
    // recriados a cada frame, pressao de GC no meio da luta)
    private var gradVeuPalco: android.graphics.RadialGradient? = null
    private var gradVinheta: android.graphics.RadialGradient? = null
    private var gradFaixaHud: android.graphics.LinearGradient? = null
    private var gradBrilhoPiso: android.graphics.LinearGradient? = null
    private var gradFeixeCenario: android.graphics.RadialGradient? = null
    private var gradFeixeChave = Int.MIN_VALUE
    private var gradVidaCache: android.graphics.LinearGradient? = null
    private var gradVidaChave = 0
    private var gradEnergiaCache: android.graphics.LinearGradient? = null
    private var gradEnergiaChave = -1
    // Listas da Usina viva fora do desenho (0.27.0)
    private val letrasUsina = listOf(
        listOf("101", "101", "101", "101", "111"),
        listOf("111", "100", "111", "001", "111"),
        listOf("111", "010", "010", "010", "111"),
        listOf("101", "111", "111", "101", "101"),
        listOf("010", "101", "111", "101", "101"))
    private val coresNeonUsina = listOf(Color.rgb(255, 45, 149),
        Color.rgb(34, 211, 238), Color.rgb(250, 204, 21))
    private val coresFeixeUsina = listOf(
        Color.argb(9, 255, 220, 160), Color.argb(7, 216, 80, 255))
    private val lutadoresMenu = mutableListOf<Lutador>()
    // Plateia da Usina reutilizada (2 fileiras x 11, 0.23.0)
    private val plateiaLutadores = mutableListOf<Lutador>()
    private var telaDesenhadaAnterior: Tela? = null
    private val posicoesTitulo = floatArrayOf(
        90f, 205f, 320f, 640f, 755f, 870f)
    private val nomesOpcoes = arrayOf("Tempo do round",
        "Dificuldade da CPU", "Som", "Música", "Cenário",
        "Hitbox no treino", "Boneco no treino")
    private val descricoesMenu = arrayOf(
        "1v1 · 2v2 · 3v3 + chefão", "CPU ou jogador",
        "aprenda os golpes", "recordes",
        "tempo, som e cenário", "quem fez o jogo")
    private var tela = Tela.SPLASH
    private var modo = Modo.ARCADE
    private var tempoGlobal = 0f
    private var ultimoMs = 0L
    private var rodando = false

    // Opcoes
    private var tempoRound = 60
    private var dificuldade = 1   // 0 facil, 1 normal, 2 dificil
    private var somLigado = true
    private var musicaLigada = true
    private var cenarioOpcao = 0 // 0 aleatorio 1 grade 2 bar 3 terror
    private var hitboxTreino = false // quadros de hitbox so no TREINO (0.9.23)
    private var bonecoTreino = 0 // 0 parado 1 defende 2 CPU (0.30.8)
    private var cenario = 1
    private val cenariosBmp = mutableMapOf<Int, Bitmap?>()
    private var musicaTrack: AudioTrack? = null
    // Sons sintetizados (0.9.29): cache de PCM por efeito/tema,
    // trilhas curtas ativas e freio anti-spam por chave
    private val cacheEfeitos = mutableMapOf<String, ShortArray>()
    private val cacheMusicas = mutableMapOf<Int, ShortArray>()
    private val trilhasEfeito = mutableListOf<AudioTrack>()
    private val ultimoSomMs = mutableMapOf<String, Long>()
    private var musicaTema = -1 // -1 nenhuma; 0 menu; 1..3 cenario
    private var musicaGeracao = 0 // invalida geracao antiga
    private var arcadeEtapa = 0
    private var arcadeOponentes = listOf<Int>()
    // Escada do Arcade 0.17.0: times da CPU por etapa (sem o
    // chefao, que e a etapa final); arcadeEtapa indexa aqui e
    // a etapa == size e o time do chefao.
    private var arcadeTimesCpu = listOf<List<Int>>()
    private var campeao = false
    // ---- fluxo arcade 0.12.0 (splash/intro/attract/pontos/final) ----
    private var tempoTela = 0f      // tempo na tela atual do fluxo
    private var tempoSemToque = 0f  // ocioso no titulo/menu
    private var attractAtivo = false
    private var attractT = 0f       // tempo da demonstracao atual
    private var attractFimT = 0f    // tempo apos o fim da demo
    private var attractDemos = 0    // demos seguidas neste loop
    private var attractCpuT = 0f    // relogio da CPU do lado esquerdo
    private var attractCpuAcao = 1
    // Estado do jogador guardado durante a demonstracao, pra
    // demo nao baguncar modo/selecao/skin/dificuldade dele
    private var salvoModo = Modo.ARCADE
    private var salvoSelJogador = 0
    private var salvoSelCpu = 1
    private var salvoChefe = false
    private var salvoDificuldade = 1
    private var salvoSkinIdx = 0
    private var salvoSkin = 1
    // Pontos do Arcade (0.12.0) e tabela de recordes salva
    private var pontuacaoArcade = 0
    private var pontuacaoRegistrada = false
    private data class Recorde(val iniciais: String,
        val pontos: Int, val lutador: String)
    private val recordes = mutableListOf<Recorde>()
    private var recordeNovoIdx = -1
    private var entradaRecordePendente = false
    private var pontuacoesAutomatica = false // veio do loop attract
    private var pontuacoesDestino = Tela.MENU
    private val letrasIniciais =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    private val iniciaisIdx = intArrayOf(3, 0, 17) // "DAR"
    private var inicialSlot = 0
    private var endingIdx = 0 // personagem do final (pos-chefao)
    // Chefao final do Arcade (0.9.30): depois dos oponentes da
    // escada entra o ASSOMBRADO forte, que copia o estilo de um
    // lutador e troca de estilo a cada ~8s ou ao perder 1/3 da
    // vida. Jogando com ele (selecionavel), a troca e igual.
    private var chefeAtivo = false
    private var avisoAssombradoT = 0f // aviso "ASSOMBRADO COPIA: ..."
    private var avisoAssombradoTexto = ""
    // Formatos 0.17.0 (generaliza o 3 CONTRA 3 da 0.9.30):
    // formatoN lutadores por lado em eliminacao sequencial
    // estilo KOF. O vencedor fica com a vida restante (+15% de
    // recuperacao) e o proximo do time perdedor entra; com
    // N=1 e uma luta so por etapa/partida (sem rounds).
    // equipeJogador = meu time na selecao e time da ESQUERDA
    // na luta; equipeCpu = time da DIREITA na luta (no VS CPU
    // e o time que voce monta pra CPU; no Arcade, o time da
    // etapa; no PvP, o time do amigo/P2 depois do START).
    private var formatoN = 1
    private var formatoParaArcade = true // tela FORMATO veio do ARCADE?
    private var vsContraJogador = false // VS: false CPU, true JOGADOR
    private var selFase = 0 // VS CPU: 0 meu time, 1 time da CPU
    private var salvoFormatoN = 1 // attract nao bagunca o formato
    private val equipeJogador = mutableListOf<Int>()
    private val equipeSkinsJogador = mutableListOf<Int>()
    private val equipeCpu = mutableListOf<Int>()
    private val equipeSkinsCpu = mutableListOf<Int>()
    private var idxEquipeJogador = 0
    private var idxEquipeCpu = 0
    private var equipeVencedora = -1 // -1 lutando, 0 voce, 1 CPU, 2 empate
    // Vida inicial da proxima luta/round (-1 = cheia): o vencedor
    // do 3 contra 3 entra na luta seguinte com o que restou +15%
    private var vidaInicialJ1 = -1f
    private var vidaInicialJ2 = -1f
    private var anuncioProximaLuta: String? = null
    // Tela VS cheia antes da luta (paridade com o 3DS): fase 4
    private var vsPendente = false
    private var anuncioGuardadoVs = ""
    private var comboHits = 0
    private var comboLado = 0 // 0 = j1 batendo, 1 = j2 (0.27.0)
    private var comboT = 0f
    private var comboSeq = mutableListOf<Int>()
    private var comboTextoT = 0f
    // 0.10.0: camera dinamica (zoom suave quando os lutadores
    // se aproximam, seguindo o ponto medio), aviso de
    // contra-ataque, pop do contador de combo e duck da musica
    // 0.15.0: camera so frente/tras (segue o ponto medio na
    // horizontal, sem zoom); plateia da Usina vibra com hit/K.O.;
    // flash de impacto cobre a tela por instantes
    private var cameraMeio = 480f
    private var plateiaAgitacao = 0f
    private var impactoFlashT = 0f
    private var impactoFlashDur = 0.07f // duracao cheia (alfa proporcional)
    private var impactoFlashForca = 0.6f // 0..1 pelo dano (0.23.0)
    private var impactoFlashCor = Color.WHITE
    // 0.23.0: ultimo ponto EXATO de contato (centro hitbox x
    // hurtbox) e direcao do golpe: o K.O. explode ali, nao num
    // ponto generico do corpo.
    private var ultimoContatoX = 480f
    private var ultimoContatoY = 300f
    private var ultimoContatoDir = 1
    private var contraT = 0f
    private var comboPopT = 0f
    private var musicaDuckT = 0f
    private var opcoesDeLuta = false
    private var tom: ToneGenerator? = null

    // Menu / selecao
    private val opcoesMenu = listOf("ARCADE", "VS",
        "TREINO", "PONTUAÇÕES", "OPÇÕES", "CRÉDITOS")
    private var selJogador = 0
    private var selCpu = 1
    // Roleta do "?" flamejante no centro da grade: cicla os lutadores
    // por um instante e para num sorteado (modo aleatorio)
    private var roletaAtiva = false
    private var roletaT = 0f
    private var roletaPassoT = 0f
    // Skin escolhida por lutador (1 = primeira); CPU sorteia a dela
    private val skinEscolhida = IntArray(LUTADORES.size) { 1 }

    // Luta
    private lateinit var j1: Lutador
    private lateinit var j2: Lutador
    private var round = 1
    private var timer = 60f
    // Round atual sem fim por tempo (0.30.5): decidido no
    // comecarRound; trocar a opcao no meio da luta so vale
    // pro proximo round (HUD/timer nunca desencontram)
    private var roundTempoInfinito = false
    private var fase = 0          // 0 anuncio, 1 lutando, 2 fim round, 3 fim partida, 4 VS
    private var faseT = 0f
    private var anuncio = ""
    private var pausado = false
    private var mostrandoComandos = false
    private var vencedorRound: Lutador? = null
    private var tremor = 0f // amplitude do shake (px, pelo dano)
    private var tremorT = 0f // tempo restante do shake (0.23.0)
    private var tremorDir = 1 // sentido do golpe que tremeu
    private var tremorDur = 0.2f // duracao cheia do shake
    private var hitstopT = 0f  // congelamento curtinho do impacto (0.9.20)
    private val projeteis = mutableListOf<Projetil>()
    private val particulas = mutableListOf<FloatArray>() // x,y,vx,vy,vida,cor
    private val efeitos = mutableListOf<Efeito>() // poeira/aneis/linhas (0.9.24)
    private val rastros = mutableListOf<Rastro>() // fantasmas da corrida (0.9.24)
    private var cpuT = 0f
    private var cpuAcao = 0
    private var cpuReacaoT = 0f // intervalo entre checagens taticas da CPU
    // Toque duplo (dash) e segurar (corrida/pulo alto): um estado
    // pro jogador local e outro pro amigo remoto no PvP
    private val entradaLocal = EstadoEntrada()
    private val entradaRemota = EstadoEntrada()
    // Buffer de comando: toque durante golpe/hitstun nao se perde,
    // executa assim que libera (e cancela soco em soco/chute)
    private var bufferNome: String? = null
    private var bufferTipo = 0 // tipo ja resolvido (frente/tras etc)
    private var bufferT = 0f

    // Entrada (botoes virtuais): nome -> apertado
    private val botoes = mutableMapOf<String, RectF>()
    private val apertados = mutableSetOf<String>()
    private val ponteiros = mutableMapOf<Int, String>()
    // Direcional arcade: direcoes ativas por dedo (permite diagonal e
    // segurar direcao com um dedo enquanto aperta acao com outro)
    private val direcoesPorPonteiro = mutableMapOf<Int, MutableSet<String>>()
    private var toqueMenu: Pair<Float, Float>? = null

    // ---- PvP 2 jogadores (0.9.28) ----
    // Local sem internet: Wi-Fi Direct (WifiP2pManager); o dono do
    // grupo hospeda o TCP e o outro conecta nele. Online: TCP
    // direto na porta 7777. Quem cria a sala e o PLAYER 1 (host,
    // esquerda, simula a luta); quem entra e o PLAYER 2 (direita,
    // manda comandos e recebe o estado). Mesma tela nos dois.
    private val PVP_PORTA = 7777
    private var pvpEtapa = 0 // 0 tipo, 1 criar/entrar, 2 aguardando
    private var pvpLocal = true
    private var pvpBluetooth = false // local via Bluetooth (0.9.28)
    private var pvpHost = true
    @Volatile private var pvpConectado = false
    @Volatile private var pvpStatus = ""
    @Volatile private var pvpDetalhe = ""
    @Volatile private var pvpGeracao = 0 // invalida threads velhas
    // Socket TCP ou BluetoothSocket: os dois sao Closeable e
    // falam o mesmo protocolo em linhas de texto
    @Volatile private var pvpSocket: Closeable? = null
    @Volatile private var pvpServidor: Closeable? = null
    @Volatile private var pvpSaida: PrintWriter? = null
    @Volatile private var pvpTcpIniciado = false
    private val pvpMensagens = ConcurrentLinkedQueue<String>()
    private val pvpAcoesRemotas = ConcurrentLinkedQueue<Int>()
    @Volatile private var pvpSnapshotPendente: String? = null
    @Volatile private var pvpDirsRemotas = 0 // bits esq/dir/cima/baixo
    private var pvpProntoEu = false
    private var pvpProntoAmigo = false
    private var pvpSelAmigo = 1
    private var pvpSkinAmigo = 1
    // PvP v2 (0.17.0): time do amigo na selecao (ordem/skins
    // que ele ja confirmou) e times finais P1/P2 da partida
    private val pvpTimeAmigo = mutableListOf<Int>()
    private val pvpSkinsAmigo = mutableListOf<Int>()
    private val pvpTimeP1 = mutableListOf<Int>()
    private val pvpSkinsP1 = mutableListOf<Int>()
    private val pvpTimeP2 = mutableListOf<Int>()
    private val pvpSkinsP2 = mutableListOf<Int>()
    private var pvpDenovoEu = false
    private var pvpDenovoAmigo = false
    private var pvpPausaAmigo = false
    @Volatile private var pvpConexaoPerdida = false
    @Volatile private var pvpMotivoPerda = ""
    // Escolhas finais da partida PvP (P1 = host, P2 = convidado)
    private var pvpSelP1 = 0; private var pvpSkinP1 = 1
    private var pvpSelP2 = 1; private var pvpSkinP2 = 1
    private var pvpCenario = 1
    private var pvpTempoRound = 60
    private var pvpSnapshotT = 0f
    private var pvpSelT = 0f
    private var pvpInputT = 0f
    private var pvpUltimoInput = -1
    private var pvpBufferRemotoTipo = 0
    private var pvpBufferRemotoT = 0f
    private var pvpVidaAnterior1 = -1f
    private var pvpVidaAnterior2 = -1f
    // Estado anterior do snapshot p/ inferir sons no convidado
    // PvP (0.9.29), sem mudar o protocolo: -1 = sem snapshot
    private var pvpSomAtaque1 = -1; private var pvpSomAtaque2 = -1
    private var pvpSomY1 = -1f; private var pvpSomY2 = -1f
    private var pvpSomDash1 = 0f; private var pvpSomDash2 = 0f
    private var pvpSomFase = -1; private var pvpSomAnuncio = ""
    private var pvpSomPasso1 = 0f; private var pvpSomPasso2 = 0f
    private val pvpHandler = Handler(Looper.getMainLooper())
    // Wi-Fi Direct
    private var wifiManager: WifiP2pManager? = null
    private var wifiCanal: WifiP2pManager.Channel? = null
    private var wifiReceiver: BroadcastReceiver? = null
    @Volatile private var wifiConectando = false
    @Volatile private var wifiGrupoFormado = false
    // Bluetooth classico (RFCOMM/SPP), mesmo protocolo do TCP
    private val PVP_BT_UUID: UUID = UUID.fromString(
        "8f3a2c10-7b4d-4e6a-9c1f-2d5e8a0b6c47")
    private var btAdapter: BluetoothAdapter? = null
    private var btReceiver: BroadcastReceiver? = null
    @Volatile private var btConectando = false
    private val btEncontrados =
        linkedMapOf<String, BluetoothDevice>()
    private var btListaEscolha = listOf<BluetoothDevice>()

    private fun ehPvp(): Boolean = modo == Modo.PVP
    private fun ehConvidadoPvp(): Boolean = ehPvp() && !pvpHost
    /** Eliminacao sequencial (formatos): tudo menos TREINO. */
    private fun ehEliminacao(): Boolean = modo != Modo.TREINO
    /** Tempo infinito neste round: TREINO sempre (automatico,
     *  sem opcao la dentro) ou opcao Infinito (999) no resto. */
    private fun tempoInfinito(): Boolean =
        modo == Modo.TREINO || roundTempoInfinito
    private fun nomeFormato(n: Int = formatoN): String = when (n) {
        2 -> "DUPLA"; 3 -> "TEAM"; else -> "SOLO" }
    private fun rotuloFormato(n: Int = formatoN): String =
        "$n VS $n · ${nomeFormato(n)}"
    /** VS CPU, segunda fase da selecao: montando o time da CPU. */
    private fun escolhendoCpu(): Boolean =
        modo == Modo.VERSUS && selFase == 1
    /** Time sendo montado agora na selecao (meu ou o da CPU). */
    private fun timeEmMontagem(): MutableList<Int> =
        if (escolhendoCpu()) equipeCpu else equipeJogador
    private fun skinsEmMontagem(): MutableList<Int> =
        if (escolhendoCpu()) equipeSkinsCpu else equipeSkinsJogador

    // Sprites por personagem/skin/pose, carregados sob demanda e em cache
    // (10 skins x 10 poses nao precisam ficar todas na memoria)
    private var logoBmp: Bitmap? = null
    private var logoTentou = false
    // 0.28.1 (crash Redmi): cache com TETO LRU. Antes era sem
    // limite: 900 sprites tratados (~0,5MB cada) passariam de
    // 300MB e o Android matava o app (fecha sozinho). Mesma
    // correcao ja feita no R36S 1.3.0. Na tela sao poucos
    // sprites por vez, entao nada visivel sai do cache.
    private val sprites = object : LinkedHashMap<String, Bitmap>(
            64, 0.75f, true) {
        override fun removeEldestEntry(
                eldest: MutableMap.MutableEntry<String, Bitmap>):
                Boolean = size > 96
    }
    private val spritesFaltando = mutableSetOf<String>()

    init {
        isFocusable = true
        carregarOpcoes()
        carregarRecordes()
        try {
            tom = ToneGenerator(AudioManager.STREAM_MUSIC, 55)
        } catch (e: Throwable) { // 0.28.1
            tom = null
        }
    }

    /** Opcoes salvas no aparelho (0.30.8): tempo, dificuldade,
     *  som, musica, cenario, hitbox e boneco do treino voltam
     *  como ficaram. Valor fora da lista cai no padrao, sem
     *  quebrar se um save antigo/estranho aparecer. */
    private fun carregarOpcoes() {
        try {
            val prefs = context.getSharedPreferences(
                "real_fighters", Context.MODE_PRIVATE)
            val tempo = prefs.getInt("op_tempo", 60)
            tempoRound = if (tempo in listOf(30, 60, 99,
                TEMPO_INFINITO)) tempo else 60
            dificuldade = prefs.getInt("op_dificuldade", 1)
                .coerceIn(0, 2)
            somLigado = prefs.getBoolean("op_som", true)
            musicaLigada = prefs.getBoolean("op_musica", true)
            cenarioOpcao = prefs.getInt("op_cenario", 0)
                .coerceIn(0, 3)
            hitboxTreino = prefs.getBoolean("op_hitbox", false)
            bonecoTreino = prefs.getInt("op_boneco", 0)
                .coerceIn(0, 2)
        } catch (e: Exception) { }
    }

    private fun salvarOpcoes() {
        try {
            context.getSharedPreferences("real_fighters",
                Context.MODE_PRIVATE).edit()
                .putInt("op_tempo", tempoRound)
                .putInt("op_dificuldade", dificuldade)
                .putBoolean("op_som", somLigado)
                .putBoolean("op_musica", musicaLigada)
                .putInt("op_cenario", cenarioOpcao)
                .putBoolean("op_hitbox", hitboxTreino)
                .putInt("op_boneco", bonecoTreino)
                .apply()
        } catch (e: Exception) { }
    }

    /** Botao voltar do Android (0.30.8): true = o jogo tratou
     *  (pausou/voltou); false = pode fechar (so no titulo).
     *  Reaproveita os mesmos botoes da tela, sem logica nova. */
    fun voltarAndroid(): Boolean {
        when (tela) {
            Tela.TITULO -> return false
            Tela.SPLASH, Tela.INTRO -> irPara(Tela.TITULO)
            Tela.ATTRACT -> apertar("attractToque")
            Tela.MENU -> irPara(Tela.TITULO)
            Tela.PVP -> apertar(if (pvpEtapa <= 1) "pvpVoltar"
                else "pvpCancelar")
            Tela.PONTUACOES -> apertar(
                if (entradaRecordePendente) "pularRecorde"
                else "voltar")
            Tela.LUTA -> when {
                mostrandoComandos -> apertar("voltarComandos")
                pausado -> apertar("continuar")
                fase == 3 -> apertar("menu")
                else -> apertar("pausa")
            }
            else -> apertar("voltar")
        }
        return true
    }

    fun pausarLoop() {
        rodando = false
        Choreographer.getInstance().removeFrameCallback(loop)
        pararMusica()
    }
    fun retomarLoop() {
        if (!rodando) {
            rodando = true
            ultimoMs = 0L
            acumulador = 0f
            Choreographer.getInstance().postFrameCallback(loop)
            iniciarMusica()
        }
    }

    // 0.10.0: loop no vsync (Choreographer) + simulacao em
    // timestep FIXO de 60Hz com acumulador: a luta roda igual
    // em tela de 60/90/120Hz, sem acelerar nem engasgar, e o
    // host do PvP simula sempre no mesmo ritmo. No maximo 4
    // passos por frame; atraso maior e descartado (sem espiral).
    private var acumulador = 0f
    private val loop = object : Choreographer.FrameCallback {
        override fun doFrame(frameTimeNanos: Long) {
            if (!rodando) return
            Choreographer.getInstance().postFrameCallback(this)
            val agoraMs = frameTimeNanos / 1_000_000L
            if (ultimoMs == 0L) ultimoMs = agoraMs
            var dt = (agoraMs - ultimoMs) / 1000f
            ultimoMs = agoraMs
            if (dt > 0.10f) dt = 0.10f
            acumulador += dt
            val passo = 1f / 60f
            var passos = 0
            while (acumulador >= passo && passos < 4) {
                // 0.28.1: um quadro com erro nao fecha o jogo;
                // registra e segue (rede de seguranca pos-crash).
                try { atualizar(passo) }
                catch (e: Throwable) { registrarErroQuadro(e) }
                acumulador -= passo
                passos++
            }
            if (passos == 4) acumulador = 0f
            invalidate()
        }
    }

    // 0.28.1: contador de erros de quadro; se algo quebrar sem
    // parar, volta pra tela de titulo em vez de fechar o app.
    private var errosQuadro = 0
    private fun registrarErroQuadro(e: Throwable) {
        errosQuadro++
        if (errosQuadro > 1) {
            if (errosQuadro >= 30) {
                errosQuadro = 0
                sprites.clear()
                irPara(Tela.TITULO)
            }
            return
        }
        try {
            context.getSharedPreferences("real_fighters",
                Context.MODE_PRIVATE).edit()
                .putString("ultimo_erro",
                    e.javaClass.simpleName + ": " + e.message)
                .apply()
        } catch (t: Throwable) { }
    }

    /** Bip de reserva (ToneGenerator): so se a sintese PCM
     *  falhar no aparelho. Respeita o som ligado/desligado. */
    private fun bip(tipo: Int, ms: Int) {
        if (!somLigado) return
        try { tom?.startTone(tipo, ms) } catch (e: Exception) { }
    }

    // ---------------- sons sintetizados (0.9.29) ----------------
    // Tudo original e gerado por codigo (PCM 22050 Hz mono), sem
    // asset de terceiros e sem imitar voz: sao efeitos/musicas
    // improvisados temporarios ate as gravacoes reais. Cada
    // lutador tem altura/timbre proprios; o oponente (CPU ou
    // amigo no PvP) soa mais baixo que o lutador do jogador.

    /** Timbre de um lutador: altura base, forma de onda
     *  (0 seno sombrio, 1 quadrada pesada, 2 quadrada glitch,
     *  3 triangular musical, 4 serra cibernetica, 5 pulso de
     *  pancada), brilho (harmonicos) e quantidade de ruido. */
    private data class TimbreSom(val base: Double, val forma: Int,
        val brilho: Double, val ruido: Double)

    private fun timbreDe(nome: String): TimbreSom = when (nome) {
        // Grave e sombrio, seno com sub e pouco ruido
        "DARKNESS" -> TimbreSom(110.0, 0, 0.35, 0.35)
        // Death metal/punk: mais grave e pesado de todos,
        // quadrada encorpada (riff/gutural na assinatura abaixo)
        "BATUTA" -> TimbreSom(73.4, 1, 0.55, 0.55)
        // Giratorio: pulso medio-agudo e seco, som de giro
        "NUSCAS" -> TimbreSom(261.6, 5, 0.60, 0.65)
        // Rap bobo/produtor: agudo saltitante, triangular
        // limpinha (beat/rimas/quack na assinatura abaixo)
        "PIU" -> TimbreSom(659.3, 3, 0.45, 0.20)
        // Judo: quadrada grave de pancada/queda no tatame
        "MUSHI" -> TimbreSom(196.0, 1, 0.65, 0.60)
        // Medio de pancada: pulso seco + ruido de impacto
        else -> TimbreSom(174.6, 5, 0.65, 0.85) // ALEX
    }

    /** Onda basica na fase 0..1 conforme o timbre. */
    private fun ondaSom(forma: Int, fase: Double): Double {
        val f = fase - kotlin.math.floor(fase)
        return when (forma) {
            1 -> if (f < 0.5) 0.75 else -0.75
            2 -> { // glitch: altura quantizada em degraus
                val degrau = kotlin.math.floor(f * 8.0) / 8.0
                if (degrau < 0.5) 0.65 else -0.65
            }
            3 -> if (f < 0.5) f * 4.0 - 1.0 else 3.0 - f * 4.0
            4 -> f * 2.0 - 1.0
            5 -> if (f < 0.28) 0.9 else -0.35
            else -> sin(2.0 * Math.PI * f)
        }
    }

    /** Gera o PCM de um efeito. [nome] e o lutador (timbre) ou
     *  "" pros sons de menu; [forca] 0..1 varia acerto/pouso.
     *  Ruido deterministico (LCG) pra cache estavel. */
    private fun gerarEfeito(nome: String, tipo: String,
            forca: Float): ShortArray {
        val sr = 22050
        val timbre = if (nome.isEmpty())
            TimbreSom(440.0, 3, 0.4, 0.25) else timbreDe(nome)
        val base = timbre.base
        // duracao, altura inicial/final (x base), ruido, tom
        var dur = 0.15; var f0 = 1.0; var f1 = 1.0
        var amtRuido = 0.3; var amtTom = 0.7
        when (tipo) {
            "passo" -> { dur = 0.09; f0 = 0.55; f1 = 0.38
                amtRuido = 0.55; amtTom = 0.65 }
            "pulo" -> { dur = 0.22; f0 = 0.9; f1 = 2.1
                amtRuido = 0.35; amtTom = 0.55 }
            "pouso" -> { dur = 0.14 + 0.10 * forca; f0 = 0.7
                f1 = 0.32; amtRuido = 0.65; amtTom = 0.85 }
            "dash" -> { dur = 0.20; f0 = 1.6; f1 = 0.7
                amtRuido = 0.95; amtTom = 0.30 }
            "soco" -> { dur = 0.14; f0 = 2.4; f1 = 0.9
                amtRuido = 1.0; amtTom = 0.25 }
            "chute" -> { dur = 0.21; f0 = 1.8; f1 = 0.6
                amtRuido = 1.0; amtTom = 0.35 }
            "acerto" -> { dur = 0.16 + 0.14 * forca
                f0 = 0.85 + 0.5 * forca; f1 = 0.35
                amtRuido = 0.75; amtTom = 1.0 }
            "defesa" -> { dur = 0.13; f0 = 2.6; f1 = 2.2
                amtRuido = 0.35; amtTom = 0.75 }
            "especial" -> { dur = 0.48; f0 = 0.8; f1 = 2.6
                amtRuido = 0.45; amtTom = 0.80 }
            "unico" -> { dur = 0.55; f0 = 1.0; f1 = 1.0
                amtRuido = 0.35; amtTom = 0.90 }
            "taunt" -> { dur = 0.48; f0 = 1.0; f1 = 1.0
                amtRuido = 0.15; amtTom = 0.90 }
            // Piu bobo: quack-quack de pato sintetizado (so no
            // taunt, ocasional; sem voz imitada de pessoa)
            "pato" -> { dur = 0.36; f0 = 1.0; f1 = 1.0
                amtRuido = 0.03; amtTom = 0.0 }
            "mover" -> { dur = 0.07; f0 = 1.9; f1 = 1.9
                amtRuido = 0.05; amtTom = 0.70 }
            "confirmar" -> { dur = 0.20; f0 = 1.0; f1 = 1.0
                amtRuido = 0.05; amtTom = 0.85 }
            "voltar" -> { dur = 0.20; f0 = 1.0; f1 = 1.0
                amtRuido = 0.05; amtTom = 0.80 }
            "erro" -> { dur = 0.22; f0 = 0.36; f1 = 0.30
                amtRuido = 0.20; amtTom = 0.95 }
            "roleta" -> { dur = 0.045; f0 = 2.7; f1 = 2.7
                amtRuido = 0.25; amtTom = 0.75 }
            "pronto" -> { dur = 0.42; f0 = 1.0; f1 = 1.0
                amtRuido = 0.10; amtTom = 0.90 }
            "lutem" -> { dur = 0.50; f0 = 0.9; f1 = 2.4
                amtRuido = 0.55; amtTom = 0.95 }
            "ko" -> { dur = 0.85; f0 = 0.55; f1 = 0.18
                amtRuido = 0.80; amtTom = 1.0 }
        }
        // 0.10.2: o SOM de assinatura pode durar mais que a
        // pose (fala do Mushi com pausa, carregando do Nuscas,
        // pavio do Alex); duracao da mecanica nao muda nada
        if (nome == "MUSHI" && tipo == "taunt") dur = 0.90
        if (nome == "MUSHI" && tipo == "unico") dur = 0.72
        if (nome == "NUSCAS" && tipo == "taunt") dur = 0.85
        if (nome == "NUSCAS" && tipo == "unico") dur = 0.80
        if (nome == "ALEX" && (tipo == "taunt" ||
                tipo == "unico")) dur = 0.78
        if (nome == "PIU" && tipo == "taunt") dur = 0.66 // bocejo de mordomia
        // Motivos de notas (x base) de unico/taunt/menu: cada
        // lutador tem o seu desenho, sem imitar voz nenhuma
        val notas: DoubleArray = when (tipo) {
            "unico" -> when (nome) {
                "DARKNESS" -> doubleArrayOf(1.0, 1.189, 0.75, 1.5)
                "BATUTA" -> doubleArrayOf(1.0, 1.0, 0.89, 1.0, 1.189, 1.0) // riff
                "NUSCAS" -> doubleArrayOf(1.0, 1.335, 1.782, 1.335, 2.0, 1.5) // giro subindo e trocando de lado
                "PIU" -> doubleArrayOf(1.0, 1.26, 1.5, 1.26, 1.782, 1.5) // esforco rimado
                "MUSHI" -> doubleArrayOf(1.0, 1.189, 1.059, 1.26, 1.122, 1.335, 1.189, 1.0) // bla-bla
                else -> doubleArrayOf(1.0, 1.335, 1.782, 2.0, 1.0, 0.75) // ALEX pavio subindo
            }
            "taunt" -> when (nome) {
                "DARKNESS" -> doubleArrayOf(1.5, 1.189, 1.0)
                "BATUTA" -> doubleArrayOf(1.0, 0.89, 0.75) // gutural descendo
                "NUSCAS" -> doubleArrayOf(1.335, 1.782, 1.335, 1.0, 1.5) // giro de provocacao
                "PIU" -> doubleArrayOf(0.75, 0.67, 0.75, 1.0, 1.26, 1.5, 1.26, 1.0) // bocejo preguiçoso, depois a rima
                "MUSHI" -> doubleArrayOf(1.0, 1.189, 1.059, 1.26, 1.122, 1.335, 1.0, 0.84, 0.75, 0.84, 1.0, 1.26, 1.5, 1.335, 1.189, 1.26) // bla-bla, suspiro do drama, volta talentoso
                else -> doubleArrayOf(1.0, 1.26, 1.5, 1.782, 2.378, 1.782, 1.5, 2.0) // ALEX teatro dramático subindo
            }
            "confirmar" -> doubleArrayOf(1.26, 1.89)
            "voltar" -> doubleArrayOf(1.5, 1.0)
            "pronto" -> doubleArrayOf(1.0, 1.5)
            "erro" -> doubleArrayOf(1.0, 0.94)
            else -> doubleArrayOf()
        }
        // Assinaturas 0.10.1/0.10.2 (so som, sem mudar a
        // mecanica): Batuta death metal/punk, Piu rap/beat e
        // quack, Mushi falante (bla-bla/birra/pausa/amigo),
        // Alex pavio curto comico e Nuscas girando (whoosh).
        // Tudo original, sem asset de terceiros e sem imitar
        // voz de pessoa real.
        val batutaAssinatura = nome == "BATUTA" &&
            (tipo == "especial" || tipo == "unico" ||
                tipo == "taunt" || tipo == "dash")
        val piuAssinatura = nome == "PIU" &&
            (tipo == "especial" || tipo == "unico" ||
                tipo == "taunt" || tipo == "dash")
        val quackPato = nome == "PIU" && tipo == "pato"
        val mushiAssinatura = nome == "MUSHI" &&
            (tipo == "especial" || tipo == "unico" ||
                tipo == "taunt" || tipo == "dash")
        val alexAssinatura = nome == "ALEX" &&
            (tipo == "especial" || tipo == "unico" ||
                tipo == "taunt" || tipo == "dash")
        val nuscasAssinatura = nome == "NUSCAS" &&
            (tipo == "especial" || tipo == "unico" ||
                tipo == "taunt" || tipo == "dash")
        val riffBatuta = doubleArrayOf(1.0, 1.0, 1.189, 1.0,
            0.89, 1.0, 1.335, 1.189) // riff grave em semitons
        val rimaPiu = doubleArrayOf(523.3, 587.3, 659.3, 587.3,
            784.0, 659.3, 587.3, 523.3) // silabas ritmadas (sem voz)
        val total = max(1, (sr * dur).toInt())
        val dados = ShortArray(total)
        var fase = 0.0
        var faseAssinatura = 0.0
        var faseGutural = 0.0
        var semente = 22222L + tipo.hashCode().toLong()
        var ruidoSuave = 0.0
        for (i in 0 until total) {
            val t = i.toDouble() / sr
            val u = i.toDouble() / total // 0..1 no efeito
            // Altura: varredura f0->f1 ou nota do motivo
            val mult = if (notas.isNotEmpty()) {
                val idx = min(notas.size - 1,
                    (u * notas.size).toInt())
                notas[idx]
            } else f0 * Math.pow(f1 / f0, u)
            var freq = base * mult
            // Glitch do Nuscas: altura pula em degraus curtos
            if (timbre.forma == 2)
                freq *= 1.0 + 0.12 * sin(2.0 * Math.PI * 47.0 * t)
            // Cibernetico do Mushi: tremolo eletrico rapido
            val tremolo = if (timbre.forma == 4)
                0.75 + 0.25 * sin(2.0 * Math.PI * 31.0 * t) else 1.0
            fase += freq / sr
            semente = (semente * 1103515245L + 12345L) and
                0x7fffffffL
            val ruidoCru = semente.toDouble() / 1073741824.0 - 1.0
            // Ruido suavizado = whoosh/poeira; cru = estalo
            ruidoSuave += (ruidoCru - ruidoSuave) * 0.22
            val tom = ondaSom(timbre.forma, fase) +
                timbre.brilho * 0.45 *
                    sin(2.0 * Math.PI * fase * 2.0) +
                timbre.brilho * 0.18 *
                    sin(2.0 * Math.PI * fase * 3.01)
            // Envelope: ataque curtinho, queda suave, sem clique
            val ataque = min(1.0, t / 0.006)
            val queda = Math.pow(1.0 - u, when (tipo) {
                "passo", "roleta", "mover" -> 1.6
                "acerto", "pouso", "ko" -> 1.25
                else -> 0.85
            })
            // Whoosh tem barriga no meio, nao no comeco
            val barriga = if (tipo == "soco" || tipo == "chute" ||
                tipo == "dash") sin(Math.PI * u) else 1.0
            // Com assinatura, o tom generico vira so fundo
            val fatorTom = if (batutaAssinatura ||
                piuAssinatura || mushiAssinatura ||
                alexAssinatura || nuscasAssinatura) 0.30 else 1.0
            var v = (tom * amtTom * tremolo * fatorTom +
                (ruidoSuave * 0.8 + ruidoCru * 0.35) *
                    amtRuido * timbre.ruido * 1.6) *
                ataque * queda * barriga
            if (batutaAssinatura || piuAssinatura || quackPato ||
                    mushiAssinatura || alexAssinatura ||
                    nuscasAssinatura) {
                var extra = 0.0
                if (quackPato) {
                    // Quack-quack bobo: dois grasnados curtos,
                    // altura caindo e harmonicos nasais (formantes
                    // sintetizados, nao e voz nem gravacao)
                    val tq = if (t < 0.18) t else t - 0.18
                    val envQ = Math.pow(
                        sin(Math.PI * min(1.0, tq / 0.15)), 0.7)
                    val freqQ = 540.0 - 280.0 *
                        min(1.0, tq / 0.15) +
                        26.0 * sin(2.0 * Math.PI * 43.0 * tq)
                    faseAssinatura += freqQ / sr
                    val nasal = Math.tanh(
                        1.9 * sin(2.0 * Math.PI * faseAssinatura) +
                        0.95 * sin(2.0 * Math.PI *
                            faseAssinatura * 2.76) +
                        0.5 * sin(2.0 * Math.PI *
                            faseAssinatura * 4.13))
                    extra = nasal * envQ * 0.78 *
                        (0.78 + 0.22 *
                            sin(2.0 * Math.PI * 55.0 * tq))
                } else {
                    // Grade de passos da assinatura (dash =
                    // metade; taunt falante do Mushi = 16)
                    val passos = if (tipo == "dash") 4
                        else if (mushiAssinatura &&
                            tipo == "taunt") 16 else 8
                    val passoDur = dur / passos
                    val passo = min(passos - 1,
                        (u * passos).toInt())
                    val tPasso = t - passo * passoDur
                    val chimbal = (ruidoCru - ruidoSuave) *
                        Math.exp(-tPasso * 95.0)
                    if (batutaAssinatura) {
                        // Riff grave distorcido com palm mute:
                        // nota curta que morre rapido a cada passo
                        val freqRiff = base * 2.0 *
                            riffBatuta[passo % riffBatuta.size]
                        faseAssinatura += freqRiff / sr
                        val riff = Math.tanh(3.0 *
                            sin(2.0 * Math.PI * faseAssinatura) +
                            1.5 * sin(2.0 * Math.PI *
                                faseAssinatura * 2.0))
                        val palmMute = Math.exp(-tPasso * 42.0)
                        // Bateria punk rapida: bumbo nos passos
                        // pares, caixa seca no contratempo
                        val bumbo = if (passo % 2 == 0)
                            sin(2.0 * Math.PI *
                                (52.0 + 68.0 *
                                    Math.exp(-tPasso * 42.0)) *
                                tPasso) *
                                Math.exp(-tPasso * 30.0) else 0.0
                        val caixa = if (passo % 4 == 2)
                            ruidoCru * Math.exp(-tPasso * 48.0)
                            else 0.0
                        // Gutural sintetizado (taunt/unico/recuo):
                        // grave rouco descendo, sem voz imitada
                        var gutural = 0.0
                        if (tipo != "especial") {
                            val freqG = base *
                                (1.18 - 0.48 * u)
                            faseGutural += freqG / sr
                            gutural = Math.tanh(2.4 *
                                sin(2.0 * Math.PI * faseGutural) +
                                1.1 * sin(2.0 * Math.PI *
                                    faseGutural * 3.02)) *
                                (0.62 + 0.38 * sin(2.0 * Math.PI *
                                    27.0 * t)) *
                                sin(Math.PI * u) * 0.52
                        }
                        extra = riff * palmMute * 0.58 +
                            bumbo * 0.46 + caixa * 0.34 +
                            chimbal * 0.16 + gutural
                    } else if (piuAssinatura) {
                        // Beat de rap/produtor: bumbo pesado,
                        // caixa/clap no contratempo, chimbal em
                        // todo passo e baixo curto de sample
                        val bumbo = if (passo == 0 ||
                            passo == 3 || passo == 6)
                            sin(2.0 * Math.PI *
                                (48.0 + 104.0 *
                                    Math.exp(-tPasso * 38.0)) *
                                tPasso) *
                                Math.exp(-tPasso * 22.0) else 0.0
                        val caixa = if (passo == 2 || passo == 6)
                            (ruidoCru * 0.8 + ruidoSuave * 0.5) *
                                Math.exp(-tPasso * 40.0) else 0.0
                        val baixo = if (passo == 0 || passo == 3)
                            sin(2.0 * Math.PI * 55.0 * t) *
                                Math.exp(-tPasso * 14.0) * 0.42
                            else 0.0
                        // Rima ritmada sem voz: silabas percussivas
                        // com contorno de altura (nao no dash/recuo)
                        var rima = 0.0
                        if (tipo != "dash") {
                            val freqRima =
                                rimaPiu[passo % rimaPiu.size]
                            faseAssinatura += freqRima / sr
                            rima = (sin(2.0 * Math.PI *
                                faseAssinatura) +
                                0.42 * sin(2.0 * Math.PI *
                                    faseAssinatura * 2.0)) *
                                Math.exp(-tPasso * 30.0) * 0.34
                        }
                        extra = bumbo * 0.58 + caixa * 0.36 +
                            chimbal * (if (passo % 2 == 1)
                                0.22 else 0.12) + baixo + rima
                    } else if (mushiAssinatura) {
                        // Mushi falante, sem voz imitada:
                        // silabas sintetizadas com formantes.
                        // Taunt: bla-bla rapido (0-6), PAUSA de
                        // quem demora a entender (7-9), birra
                        // manhosa descendo (10-12) e tom quente
                        // de bom amigo subindo (13-15). Unico:
                        // bla-bla, pausa curta e amigo. Especial/
                        // dash: so bla-bla rapidinho.
                        val silabas = when {
                            tipo == "taunt" -> doubleArrayOf(
                                392.0, 466.0, 415.0, 494.0, 440.0,
                                523.0, 466.0, 0.0, 0.0, 0.0, 587.0,
                                523.0, 466.0, 330.0, 392.0, 440.0)
                            tipo == "unico" -> doubleArrayOf(
                                392.0, 466.0, 440.0, 523.0, 0.0,
                                330.0, 392.0, 440.0)
                            tipo == "dash" -> doubleArrayOf(
                                440.0, 523.0, 466.0, 392.0)
                            else -> doubleArrayOf(392.0, 466.0,
                                440.0, 523.0, 466.0, 440.0,
                                392.0, 440.0)
                        }
                        val freqSilaba = silabas[
                            passo % silabas.size]
                        val birra = tipo == "taunt" &&
                            passo in 10..12
                        val amigo = (tipo == "taunt" &&
                            passo >= 13) || (tipo == "unico" &&
                            passo >= 5)
                        val deslize = when {
                            birra -> 1.0 - 0.22 *
                                (tPasso / passoDur)
                            amigo -> 1.0 + 0.14 *
                                (tPasso / passoDur)
                            else -> 1.0 - 0.10 *
                                (tPasso / passoDur)
                        }
                        val vibrato = if (birra) 1.0 + 0.05 *
                            sin(2.0 * Math.PI * 17.0 * t) else 1.0
                        faseAssinatura += freqSilaba * deslize *
                            vibrato / sr
                        extra = if (freqSilaba <= 0.0) 0.0 else
                            Math.tanh(1.7 * sin(2.0 * Math.PI *
                                faseAssinatura) + 0.8 * sin(2.0 *
                                Math.PI * faseAssinatura * 2.76) +
                                0.4 * sin(2.0 * Math.PI *
                                faseAssinatura * 4.13)) *
                                Math.exp(-tPasso * (if (amigo)
                                    26.0 else 44.0)) *
                                (if (birra) 0.36 else 0.32)
                    } else if (alexAssinatura) {
                        // Alex pavio curto comico: chiado e
                        // apitinho subindo, estalo de "puf" e
                        // resmungo curto descendo. E o estresse
                        // com coisa boba em desenho animado, sem
                        // celebrar agressao de verdade.
                        val freqApito = 480.0 + 980.0 * u
                        faseAssinatura += freqApito / sr
                        val chiado = if (passo < passos - 2)
                            ruidoCru * 0.16 * u *
                                Math.exp(-tPasso * 16.0) else 0.0
                        val apito = if (u < 0.68)
                            sin(2.0 * Math.PI *
                                faseAssinatura) * 0.10 * u else 0.0
                        val puf = if (passo == passos - 2)
                            ruidoCru *
                                Math.exp(-tPasso * 52.0) * 0.38 +
                                sin(2.0 * Math.PI * 138.0 *
                                    tPasso) *
                                    Math.exp(-tPasso * 34.0) * 0.28
                            else 0.0
                        val resmungo = if (passo == passos - 1)
                            Math.tanh(1.8 * sin(2.0 * Math.PI *
                                (225.0 - 65.0 *
                                    (tPasso / passoDur)) * t) +
                                0.7 * sin(2.0 * Math.PI * 2.9 *
                                    (225.0 - 65.0 *
                                        (tPasso / passoDur)) * t)) *
                                Math.exp(-tPasso * 24.0) * 0.30
                            else 0.0
                        extra = chiado + apito + puf + resmungo
                    } else {
                        // Nuscas giratorio (0.30.0): whoosh de
                        // giro varrendo (ruido filtrado pela
                        // queda) com um assobio curto subindo e
                        // descendo -- sem bipe de computador
                        val giroU = if (passos > 0)
                            passo.toDouble() / passos else 0.0
                        val freqGiro = 620.0 + 780.0 *
                            sin(3.14159 * giroU)
                        faseAssinatura += freqGiro / sr
                        val assobio = sin(2.0 * Math.PI *
                            faseAssinatura) * 0.10 *
                            sin(3.14159 * giroU)
                        val whoosh = ruidoSuave * 0.42 *
                            sin(3.14159 * giroU)
                        extra = whoosh + assobio
                    }
                }
                v += extra * ataque *
                    (0.40 + 0.60 * queda)
            }
            if (tipo == "erro") // zumbido de negado
                v += (if (sin(2.0 * Math.PI * 23.0 * t) > 0)
                    0.16 else -0.16) * ataque * queda
            // Teto seguro: nunca clipa, mesmo somando harmonicos
            dados[i] = (v.coerceIn(-0.82, 0.82) * 32767.0)
                .toInt().toShort()
        }
        return dados
    }

    /** Toca um PCM curto numa AudioTrack estatica e libera no
     *  fim. Limite de trilhas simultaneas pra nao estourar. */
    // 0.10.0: saida ESTEREO com pan (posicao do lutador na tela
    // vira posicao no fone). O PCM gerado continua mono; o pan
    // e aplicado ao intercalar L/R, com lei de potencia igual.
    private fun tocarPcm(dados: ShortArray, volume: Float,
            pan: Float = 0f): Boolean {
        val itTrilhas = trilhasEfeito.iterator()
        while (itTrilhas.hasNext()) {
            val velha = itTrilhas.next()
            if (velha.playState != AudioTrack.PLAYSTATE_PLAYING) {
                try { velha.release() } catch (e: Exception) { }
                itTrilhas.remove()
            }
        }
        if (trilhasEfeito.size >= 14) return false
        return try {
            val sr = 22050
            val track = AudioTrack.Builder()
                .setAudioAttributes(AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_GAME)
                    .setContentType(
                        AudioAttributes.CONTENT_TYPE_SONIFICATION)
                    .build())
                .setAudioFormat(AudioFormat.Builder()
                    .setSampleRate(sr)
                    .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                    .setChannelMask(AudioFormat.CHANNEL_OUT_STEREO)
                    .build())
                .setBufferSizeInBytes(dados.size * 4)
                .setTransferMode(AudioTrack.MODE_STATIC).build()
            val panOk = pan.coerceIn(-1f, 1f)
            val ganhoL = kotlin.math.sqrt((1f - panOk) / 2f) * 1.414f
            val ganhoR = kotlin.math.sqrt((1f + panOk) / 2f) * 1.414f
            val estereo = ShortArray(dados.size * 2)
            for (i in dados.indices) {
                estereo[i * 2] = (dados[i] * ganhoL)
                    .toInt().coerceIn(-32767, 32767).toShort()
                estereo[i * 2 + 1] = (dados[i] * ganhoR)
                    .toInt().coerceIn(-32767, 32767).toShort()
            }
            track.write(estereo, 0, estereo.size)
            track.setVolume(volume.coerceIn(0f, 1f))
            trilhasEfeito.add(track)
            track.setNotificationMarkerPosition(dados.size)
            track.setPlaybackPositionUpdateListener(
                object : AudioTrack.OnPlaybackPositionUpdateListener {
                    override fun onMarkerReached(t: AudioTrack?) {
                        try { t?.stop(); t?.release() }
                        catch (e: Exception) { }
                        if (t != null) trilhasEfeito.remove(t)
                    }
                    override fun onPeriodicNotification(
                        t: AudioTrack?) { }
                }, pvpHandler)
            track.play()
            true
        } catch (e: Exception) { false }
    }

    /** Som de efeito com cache + freio anti-spam por chave.
     *  Se a sintese falhar, cai pro bip de reserva. */
    private fun somEfeito(nome: String, tipo: String,
            volume: Float, forca: Float = 0.5f,
            pan: Float = 0f) {
        if (!somLigado) return
        val chave = "$nome|$tipo|" +
            (forca * 3f).toInt().coerceIn(0, 3)
        val agora = System.currentTimeMillis()
        val minimoMs = when (tipo) {
            "passo" -> 85L; "roleta", "mover" -> 35L
            "acerto", "defesa" -> 45L; else -> 30L
        }
        if (agora - (ultimoSomMs[chave] ?: 0L) < minimoMs) return
        ultimoSomMs[chave] = agora
        try {
            val dados = cacheEfeitos.getOrPut(chave) {
                gerarEfeito(nome, tipo, forca)
            }
            if (!tocarPcm(dados, volume, pan))
                bip(ToneGenerator.TONE_PROP_BEEP, 50)
        } catch (e: Exception) {
            bip(ToneGenerator.TONE_PROP_BEEP, 50)
        }
    }

    /** Volume do lutador: o meu soa cheio, o oponente (CPU ou
     *  amigo) mais baixo. No PvP convidado o meu e o j2. */
    private fun volumeDe(l: Lutador): Float {
        val meu = if (ehConvidadoPvp()) {
            if (::j2.isInitialized) j2 else null
        } else if (::j1.isInitialized) j1 else null
        return if (l === meu) 0.92f else 0.52f
    }

    private fun somLutador(l: Lutador, tipo: String,
            forca: Float = 0.5f, volumeMult: Float = 1f) {
        // Piu: o taunt dele E o quack de pato (0.30.0, pedido
        // do Guigo), sempre -- esforçado atrapalhado provocando.
        // So o som muda: taunt continua so provocando/energia.
        val tipoFinal = if (l.def.nome == "PIU" &&
            tipo == "taunt") "pato" else tipo
        // Pan pela posicao na tela: esquerda soa na esquerda
        somEfeito(l.def.nome, tipoFinal,
            volumeDe(l) * volumeMult, forca,
            ((l.x / VW) * 1.5f - 0.75f).coerceIn(-0.8f, 0.8f))
    }

    /** Piu bobo, tipo espirro (0.10.1): raramente, mesmo sem
     *  ninguem conversando, ele solta um quack de pato do nada
     *  no idle da luta. So quando esta livre/idle (sem golpe,
     *  defesa, andar, pulo ou reacao), cooldown longo, volume
     *  discreto e nenhum efeito mecanico. Vale jogador e CPU;
     *  no PvP o convidado infere localmente do snapshot (o
     *  protocolo nao muda, entao o quack pode sair so num dos
     *  aparelhos, como os outros sons locais dele). */
    private fun atualizarPatoIdle(dt: Float) {
        if (fase != 1 || hitstopT > 0f) return
        if (!this::j1.isInitialized ||
            !this::j2.isInitialized) return
        for (l in listOf(j1, j2)) {
            if (l.def.nome != "PIU") continue
            val livreIdle = l.noChao() && !l.ocupado() &&
                l.andando == 0 && !l.correndo && l.dashT <= 0f &&
                !l.agachado && !l.defendendo && l.vida > 0f &&
                l.dancaT <= 0f && l.levantarT <= 0f
            if (!livreIdle) continue
            l.patoT -= dt
            if (l.patoT > 0f) continue
            // Cooldown longo e chance baixa: espirro raro
            l.patoT = 18f + Random.nextFloat() * 22f
            if (Random.nextFloat() < 0.55f)
                somLutador(l, "pato", volumeMult = 0.45f)
        }
    }

    /** Som de menu/anuncio (mover, confirmar, voltar, erro,
     *  roleta, pronto, lutem, ko), sem timbre de lutador. */
    private fun somMenu(tipo: String) =
        somEfeito("", tipo, 0.85f)

    /** Meu lutador nesta tela (pra som de erro so meu). */
    private fun ehMeuLutador(l: Lutador): Boolean =
        volumeDe(l) > 0.8f

    // ---- musicas: tema de menu + um loop por cenario ----
    // 0 menu (riff de sempre), 1 Treino/grade (arpejo synth),
    // 2 Usina do Metal (riff pesado), 3 Corredor do Terror
    // (drone menor lento e tenso). Tudo original, por codigo.

    private fun temaMusicaDesejado(): Int = when {
        tela == Tela.SPLASH -> -1 // splash em silencio, igual arcade
        tela == Tela.LUTA || tela == Tela.ATTRACT ->
            cenario.coerceIn(1, 3)
        tela == Tela.OPCOES && opcoesDeLuta ->
            cenario.coerceIn(1, 3)
        else -> 0
    }

    /** Gera o loop PCM de um tema (deterministico, com teto
     *  de volume pra nao clipar nem cobrir os efeitos). */
    private fun gerarMusica(tema: Int): ShortArray {
        val sr = 22050
        val segundos = 16 // 0.10.0: loop de 16s (4 compassos)
        val total = sr * segundos
        val dados = ShortArray(total)
        var semente = 987654L + tema * 131L
        var ruidoSuave = 0.0
        fun ruido(): Double {
            semente = (semente * 1103515245L + 12345L) and
                0x7fffffffL
            return semente.toDouble() / 1073741824.0 - 1.0
        }
        // Menu: riff metal/arcade original de sempre
        val notasMenu = doubleArrayOf(82.4, 82.4, 98.0, 82.4,
            110.0, 82.4, 123.5, 146.8, 82.4, 82.4, 98.0, 82.4,
            164.8, 146.8, 123.5, 98.0)
        // Treino: arpejo synth em la menor (A C E A G E C E...)
        val notasTreino = doubleArrayOf(220.0, 261.6, 329.6,
            440.0, 392.0, 329.6, 261.6, 329.6, 196.0, 246.9,
            293.7, 392.0, 349.2, 293.7, 246.9, 293.7)
        // Usina: riff pesado em mi, palm mute + subida
        val notasUsina = doubleArrayOf(82.4, 82.4, 82.4, 98.0,
            82.4, 82.4, 110.0, 82.4, 82.4, 82.4, 82.4, 123.5,
            110.0, 98.0, 73.4, 82.4)
        for (i in 0 until total) {
            val t = i.toDouble() / sr
            var v = 0.0
            when (tema) {
                1 -> { // arpejo synth + baixo macio + chimbal
                    val passo = (t * 4).toInt() % 16
                    val f = notasTreino[passo]
                    val noPasso = (t * 4) % 1.0
                    val env = Math.pow(1.0 - noPasso, 1.4)
                    v += (sin(2.0 * Math.PI * f * t) * 0.30 +
                        sin(2.0 * Math.PI * f * 2.0 * t) * 0.10) *
                        env
                    val baixo = if (passo < 8) 110.0 else 98.0
                    v += sin(2.0 * Math.PI * baixo * t) * 0.20
                    if (passo % 4 == 0 && noPasso < 0.10)
                        v += sin(2.0 * Math.PI * 55.0 * t) * 0.30 *
                            (1.0 - noPasso * 8.0)
                    if (passo % 2 == 1 && noPasso < 0.04)
                        v += ruido() * 0.10
                }
                2 -> { // riff metal pesado, bumbo dobrado
                    val passo = (t * 4).toInt() % 16
                    val f = notasUsina[passo]
                    val noPasso = (t * 4) % 1.0
                    val faseNota = (t * f) % 1.0
                    val palm = Math.pow(1.0 - noPasso, 1.8)
                    var guitarra =
                        (if (faseNota < 0.5) 0.30 else -0.30) +
                        (faseNota * 2.0 - 1.0) * 0.16 +
                        sin(2.0 * Math.PI * f * 0.5 * t) * 0.22
                    guitarra = guitarra.coerceIn(-0.55, 0.55)
                    v += guitarra * (0.35 + 0.65 * palm)
                    if ((passo % 2 == 0 || passo == 7 ||
                            passo == 15) && noPasso < 0.09)
                        v += sin(2.0 * Math.PI * 49.0 * t) * 0.42 *
                            (1.0 - noPasso * 9.0)
                    if ((passo == 4 || passo == 12) &&
                        noPasso < 0.07)
                        v += ruido() * 0.22 * (1.0 - noPasso * 10.0)
                    if (noPasso < 0.03) v += ruido() * 0.06
                }
                3 -> { // drone menor lento, tenso, com vento
                    val respiro = 0.72 + 0.28 *
                        sin(2.0 * Math.PI * t / 12.0)
                    v += sin(2.0 * Math.PI * 55.0 * t) * 0.34 *
                        respiro
                    v += sin(2.0 * Math.PI * 82.5 * t) * 0.20 *
                        respiro
                    v += sin(2.0 * Math.PI * 110.0 * t) * 0.13
                    // Segunda menor dissonante, bem baixinha
                    v += sin(2.0 * Math.PI * 116.5 * t) * 0.05 *
                        (0.5 + 0.5 * sin(2.0 * Math.PI * t / 6.0))
                    ruidoSuave += (ruido() - ruidoSuave) * 0.012
                    v += ruidoSuave * 0.30 *
                        (0.5 + 0.5 * sin(2.0 * Math.PI * t / 8.0 +
                            1.3))
                    // Sino grave esparso a cada 4s (mi menor)
                    val sinoT = t % 4.0
                    if (sinoT < 1.6)
                        v += sin(2.0 * Math.PI * 164.8 * t) *
                            0.12 * Math.pow(1.0 - sinoT / 1.6, 2.0)
                    // Pulso lento tipo coracao distante
                    val pulsoT = t % 2.0
                    if (pulsoT < 0.22)
                        v += sin(2.0 * Math.PI * 41.2 * t) * 0.30 *
                            Math.pow(1.0 - pulsoT / 0.22, 1.6)
                }
                else -> { // tema de menu de sempre
                    val passo = (t * 4).toInt() % 16
                    val f = notasMenu[passo]
                    val faseNota = (t * f) % 1.0
                    v = if (faseNota < 0.5) 0.20 else -0.20
                    v += sin(2.0 * Math.PI * f * 2.0 * t) * 0.07
                    val noPasso = (t * 4) % 1.0
                    if (passo % 4 == 0 && noPasso < 0.10)
                        v += sin(2.0 * Math.PI * 55.0 * t) * 0.35 *
                            (1.0 - noPasso * 8.0)
                    if (passo % 2 == 1 && noPasso < 0.05)
                        v += ruido() * 0.18
                }
            }
            // 0.10.0: cama de acordes (pad) seguindo a harmonia
            // do tema + frase de lead na segunda metade do loop,
            // pra musica nao repetir igual a cada 8 segundos.
            // Terror fica so no drone (sem pad/lead).
            if (tema != 3) {
                val compasso = (t / 4.0).toInt() % 4
                val raiz = when (tema) {
                    1 -> doubleArrayOf(110.0, 87.3, 130.8, 98.0)
                    2 -> doubleArrayOf(82.4, 82.4, 73.4, 98.0)
                    else -> doubleArrayOf(82.4, 65.4, 98.0, 73.4)
                }[compasso]
                val respiroPad = 0.55 + 0.45 *
                    sin(2.0 * Math.PI * (t % 4.0) / 4.0)
                v += (sin(2.0 * Math.PI * raiz * 2.0 * t) * 0.055 +
                    sin(2.0 * Math.PI * raiz * 2.52 * t) * 0.040 +
                    sin(2.0 * Math.PI * raiz * 3.0 * t) * 0.045) *
                    respiroPad
                if (t >= 8.0) { // lead: frase curta por compasso
                    val passoLead = ((t - 8.0) * 2).toInt() % 16
                    val escalaLead = doubleArrayOf(4.0, 4.76, 6.0,
                        4.76, 4.0, 3.0, 3.56, 4.0, 4.0, 4.76, 6.0,
                        7.13, 6.0, 4.76, 4.0, 3.0)
                    val fLead = raiz * escalaLead[passoLead]
                    val noLead = ((t - 8.0) * 2) % 1.0
                    val envLead = Math.pow(1.0 - noLead, 1.2)
                    v += (sin(2.0 * Math.PI * fLead * t) * 0.085 +
                        sin(2.0 * Math.PI * fLead * 2.0 * t) *
                            0.030) * envLead
                }
                // Virada de bateria no fim de cada 8s
                val virada = t % 8.0
                if (virada > 7.5 && (t * 16).toInt() % 2 == 0)
                    v += ruido() * 0.10 * (virada - 7.5) * 2.0
            }
            dados[i] = (v.coerceIn(-0.80, 0.80) * 32767.0)
                .toInt().toShort()
        }
        // 0.10.0: abre em estereo com atraso curto no canal
        // direito (12ms) - largura de palco sem eco exagerado.
        // O retorno ja vem intercalado L/R.
        val atraso = sr * 12 / 1000
        val estereo = ShortArray(total * 2)
        for (i in 0 until total) {
            estereo[i * 2] = dados[i]
            val j = if (i >= atraso) i - atraso else i - atraso + total
            estereo[i * 2 + 1] = (dados[j] * 0.92f).toInt().toShort()
        }
        return estereo
    }

    private fun tocarMusica(tema: Int, dados: ShortArray) {
        try {
            val sr = 22050
            val track = AudioTrack.Builder()
                .setAudioAttributes(AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_GAME)
                    .setContentType(
                        AudioAttributes.CONTENT_TYPE_MUSIC).build())
                .setAudioFormat(AudioFormat.Builder()
                    .setSampleRate(sr)
                    .setEncoding(AudioFormat.ENCODING_PCM_16BIT)
                    .setChannelMask(AudioFormat.CHANNEL_OUT_STEREO)
                    .build())
                .setBufferSizeInBytes(dados.size * 2)
                .setTransferMode(AudioTrack.MODE_STATIC).build()
            track.write(dados, 0, dados.size)
            // dados ja intercalados L/R: loop em frames
            track.setLoopPoints(0, dados.size / 2, -1)
            // Terror mais baixo (ambiente), resto equilibrado
            track.setVolume(if (tema == 3) 0.42f else 0.50f)
            track.play()
            musicaTrack = track
            musicaTema = tema
        } catch (e: Exception) {
            musicaTrack = null; musicaTema = tema
        }
    }

    /** Troca a musica se o tema desejado mudou (entrar/sair da
     *  luta, mudar de cenario, voltar ao menu). Geracao fora da
     *  thread da tela + cache: nao trava a UI. */
    private fun atualizarMusica() {
        if (!musicaLigada || !rodando) return
        val tema = temaMusicaDesejado()
        if (tema < 0) { // splash: silencio (sem parar em loop)
            if (musicaTema != -1) pararMusica()
            return
        }
        // Tema ja tocando ou gerando em segundo plano: nao mexe
        if (tema == musicaTema) return
        pararMusica()
        musicaTema = tema // reserva o tema ja (evita repetir)
        val pronto = cacheMusicas[tema]
        if (pronto != null) { tocarMusica(tema, pronto); return }
        val geracao = ++musicaGeracao
        Thread {
            val dados = try { gerarMusica(tema) }
                catch (e: Exception) { null }
            post {
                if (dados != null) cacheMusicas[tema] = dados
                if (geracao == musicaGeracao && musicaLigada &&
                    rodando && temaMusicaDesejado() == tema &&
                    dados != null) tocarMusica(tema, dados)
                // Falhou: mantem o tema reservado em silencio
                // ate a tela/cenario mudar (sem loop de retry)
            }
        }.apply { isDaemon = true }.start()
    }

    private fun iniciarMusica() = atualizarMusica()

    private fun pararMusica() {
        musicaGeracao++
        try { musicaTrack?.stop(); musicaTrack?.release() }
        catch (e: Exception) { }
        musicaTrack = null
        musicaTema = -1
    }

    /** Sprite da pose na skin do lutador; carrega dos assets na 1a vez
     *  ja com tratamento pixel-art estilo SNK/KOF (ver tratarPixelArt). */
    private fun obterSprite(def: LutadorDef, skin: Int, pose: String): Bitmap? {
        val skinOk = 1 // roupa unica (0.30.6)
        val chave = "${def.pasta}/skin$skinOk/$pose"
        sprites[chave]?.let { return it }
        if (chave in spritesFaltando) return null
        return try {
            context.assets.open("sprites/$chave.png").use { entrada ->
                // 0.24.0: arte anterior (v22, ~440px) de volta nos
                // personagens; inScaled=false mantido da 0.23.0
                BitmapFactory.decodeStream(entrada, null,
                    BitmapFactory.Options().apply { inScaled = false })
            }?.let { tratarPixelArt(it) }?.also { sprites[chave] = it }
                ?: run { spritesFaltando.add(chave); null }
        } catch (e: Throwable) {
            // 0.28.1: Throwable, nao so Exception -- falta de
            // memoria (OutOfMemoryError) tambem cai pro desenho
            // por codigo em vez de fechar o app.
            spritesFaltando.add(chave)
            null
        }
    }

    /**
     * Tratamento pixel-art estilo SNK/KOF/MUGEN: resolucao nativa
     * da fonte, saturacao/contraste leves de arcade, rim light da
     * cena e PALETA QUANTIZADA (0.15.0: 32 degraus por canal +
     * alfa duro, igual sprite indexado; skins ja sao variacoes de
     * paleta). Uma vez no carregamento, em cache.
     */
    private fun tratarPixelArt(original: Bitmap): Bitmap {
        // Resolucao NATIVA da fonte, sem reduzir: o lutador
        // grande mostra todo o detalhe desenhado
        val alturaAlvo = original.height
        val larguraAlvo = max(1, original.width * alturaAlvo / original.height)
        val reduzido = Bitmap.createScaledBitmap(original, larguraAlvo, alturaAlvo, false)
        val pixels = IntArray(larguraAlvo * alturaAlvo)
        reduzido.getPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        // 0.28.1: libera os bitmaps temporarios na hora (pressao
        // de memoria no Redmi); o tratado e o que fica em cache.
        if (reduzido !== original) reduzido.recycle()
        original.recycle()
        fun canal(v: Float): Int {
            val contraste = ((v - 128f) * 1.08f + 128f)
            return contraste.toInt().coerceIn(0, 255)
        }
        // Paleta estilo MUGEN/arcade (0.15.0): quantizacao de
        // 32 degraus por canal (5 bits, igual paleta indexada de
        // sprite SNK) + alfa duro. Degrau fino o bastante pra nao
        // achatar rosto/sombreado aprovado, mas as cores param de
        // ser gradiente fotografico e viram paleta de sprite.
        fun quantizar(v: Int): Int =
            ((v * 19 + 127) / 255) * 255 / 19
        for (i in pixels.indices) {
            val px = pixels[i]
            val alfa = Color.alpha(px)
            if (alfa < 96) { pixels[i] = 0; continue }
            val r = Color.red(px).toFloat()
            val g = Color.green(px).toFloat()
            val b = Color.blue(px).toFloat()
            val media = (r + g + b) / 3f
            // 0.22.0: quantizar() de verdade (antes era funcao
            // morta: paleta prometida nao era aplicada)
            pixels[i] = Color.argb(alfa,
                quantizar(canal(media + (r - media) * 1.15f)),
                quantizar(canal(media + (g - media) * 1.15f)),
                quantizar(canal(media + (b - media) * 1.15f)))
        }
        // Luz de contorno (rim light): pixel da borda de cima/
        // esquerda ganha brilho sutil da luz da cena, separando
        // o lutador do fundo sem mudar a arte aprovada
        // 0.28.1: so o mapa de alfa (1 byte/px) em vez de copiar
        // o array inteiro de pixels (4 bytes/px).
        val alfaMapa = ByteArray(pixels.size) {
            if (pixels[it] == 0) 0 else 1 }
        for (y in 0 until alturaAlvo) for (x in 0 until larguraAlvo) {
            val i = y * larguraAlvo + x
            if (alfaMapa[i].toInt() == 0) continue
            val bordaCima = y == 0 || alfaMapa[i - larguraAlvo].toInt() == 0
            val bordaEsq = x == 0 || alfaMapa[i - 1].toInt() == 0
            if (bordaCima || bordaEsq) {
                val px = pixels[i]
                pixels[i] = Color.argb(255,
                    min(255, Color.red(px) + 22),
                    min(255, Color.green(px) + 18),
                    min(255, Color.blue(px) + 26))
            }
        }
        for (i in pixels.indices) {
            val px = pixels[i]
            if (px == 0) continue
            pixels[i] = Color.argb(255, quantizar(Color.red(px)),
                quantizar(Color.green(px)), quantizar(Color.blue(px)))
        }
        val tratado = Bitmap.createBitmap(larguraAlvo, alturaAlvo, Bitmap.Config.ARGB_8888)
        tratado.setPixels(pixels, 0, larguraAlvo, 0, 0, larguraAlvo, alturaAlvo)
        return tratado
    }

    /** Fundo pixel-art dos assets (pasta cenarios, .png).
     * 0.23.0: cenario nativo 320x180 paleta limitada -- SEM o
     * desfoque antigo (reduzir /6 e ampliar apagava o pixel art).
     * So escurecimento LEVE + dessaturacao leve assados uma vez;
     * o veu atras dos lutadores e desenhado em desenharCenario.
     * Amplia so no desenho, com nearest (isFilterBitmap=false). */
    private fun obterCenario(): Bitmap? {
        if (cenariosBmp.containsKey(cenario)) return cenariosBmp[cenario]
        val nome = when (cenario) { 2 -> "bar"; 3 -> "terror"; else -> "treino" }
        val bruto = try {
            context.assets.open("cenarios/$nome.png").use {
                BitmapFactory.decodeStream(it, null,
                    BitmapFactory.Options().apply { inScaled = false })
            }
        } catch (e: Throwable) { null } // 0.28.1: incl. OOM
        val bmp = bruto?.let { original ->
            val saida = Bitmap.createBitmap(original.width,
                original.height, Bitmap.Config.ARGB_8888)
            val pincel = Paint()
            pincel.isFilterBitmap = false // nearest, sem borrar
            val matriz = android.graphics.ColorMatrix()
            matriz.setSaturation(0.85f)
            val escurece = android.graphics.ColorMatrix(floatArrayOf(
                0.84f, 0f, 0f, 0f, 0f, 0f, 0.84f, 0f, 0f, 0f,
                0f, 0f, 0.92f, 0f, 6f, 0f, 0f, 0f, 1f, 0f))
            matriz.postConcat(escurece)
            pincel.colorFilter = ColorMatrixColorFilter(matriz)
            Canvas(saida).drawBitmap(original, 0f, 0f, pincel)
            original.recycle() // 0.28.1
            saida
        }
        cenariosBmp[cenario] = bmp
        return bmp
    }

    // ---------------- logica ----------------

    /** Nome na tela: o Assombrado mantem a identidade mesmo
     *  copiando o estilo de outro lutador. */
    private fun nomeExibido(l: Lutador): String =
        if (l.assombrado) "ASSOMBRADO" else l.def.nome

    /**
     * Cria um lutador da luta pelo indice da lista. O Assombrado
     * comeca copiando o estilo de um dos 6 lutadores sorteado
     * (def = estilo copiado; olhos vermelhos fixos), com
     * vida propria fixa: 110 jogavel (normal) ou 170 na versao
     * forte do chefao final do Arcade (dano +25% em aplicarDano
     * e CPU mais agressiva em entradaCpu, so nela).
     */
    private fun criarLutador(indice: Int, x: Float, lado: Int,
            skin: Int, forte: Boolean = false): Lutador {
        // Uma roupa so (0.30.6): skin sempre 1, venha de onde vier
        if (indice != ASSOMBRADO_IDX)
            return Lutador(LUTADORES[indice], x, lado, 1)
        val estilo = Random.nextInt(ASSOMBRADO_IDX)
        val l = Lutador(LUTADORES[estilo], x, lado, 1)
        l.assombrado = true
        l.chefeForte = forte
        l.estiloIdx = estilo
        l.vidaMaxPropria = if (forte) 170f else 110f
        l.vida = l.vidaMaxAtual()
        l.energia = if (forte) 50f else 30f
        l.trocaEstiloT = 8f; l.limiaresEstilo = 0
        return l
    }

    /** Aviso de qual estilo o Assombrado esta copiando. */
    private fun avisarEstiloAssombrado(l: Lutador) {
        if (!l.assombrado) return
        avisoAssombradoTexto = "ASSOMBRADO COPIA: ${l.def.nome}!"
        avisoAssombradoT = 1.6f
    }

    /** Completa um time ate formatoN com quem nao esta nele
     *  (reserva de seguranca; a selecao ja monta o time cheio). */
    private fun completarTime(time: MutableList<Int>,
            skins: MutableList<Int>) {
        for (i in LUTADORES.indices) {
            if (time.size >= formatoN) break
            if (i !in time) {
                time.add(i); skins.add(skinEscolhida[i])
            }
        }
        while (skins.size < time.size)
            skins.add(skinEscolhida[time[skins.size]])
    }

    /** Monta a escada do Arcade pro formato atual (0.17.0):
     *  times da CPU de N amigos (sem repetir dentro do time e
     *  sem ninguem do seu time), depois o chefao. N=1: um por
     *  amigo que sobrou (5 ou 6 etapas); N=2: 3 duplas rodando
     *  o elenco que sobrou; N=3: 2 times rodando o elenco. */
    private fun montarEscadaArcade() {
        val pool = (0 until ASSOMBRADO_IDX)
            .filter { it !in equipeJogador }.shuffled()
        arcadeOponentes = pool
        arcadeTimesCpu = when (formatoN) {
            1 -> pool.map { listOf(it) }
            2 -> (0 until 3).map { etapa ->
                listOf(pool[(etapa * 2) % pool.size],
                    pool[(etapa * 2 + 1) % pool.size]) }
            else -> (0 until 2).map { etapa ->
                (0 until 3).map { k ->
                    pool[(etapa + k) % pool.size] } }
        }
        arcadeEtapa = 0
        chefeAtivo = false
    }

    /** Time do chefao (etapa final do Arcade): N Assombrados
     *  em sequencia - os primeiros sao sombras normais (vida
     *  110, dano normal) e o ULTIMO e o Assombrado forte de
     *  sempre (vida 170, dano +25%, CPU agressiva). Com N=1 e
     *  so o forte, igual ao Arcade classico. */
    private fun timeChefao(): List<Int> =
        List(formatoN) { ASSOMBRADO_IDX }

    /** O lutador da direita atual e o chefao forte? (ultimo do
     *  time do chefao na etapa final do Arcade) */
    private fun cpuEhChefaoForte(): Boolean =
        modo == Modo.ARCADE && chefeAtivo &&
            idxEquipeCpu >= equipeCpu.size - 1

    private fun comecarPartida(comVs: Boolean = false) {
        vsPendente = comVs
        if (modo == Modo.TREINO) {
            chefeAtivo = false
            j1 = criarLutador(selJogador, 280f, 0,
                skinEscolhida[selJogador])
            val defCpu = LUTADORES[selCpu]
            j2 = criarLutador(selCpu, 680f, 1,
                1)
            avisarEstiloAssombrado(j1); avisarEstiloAssombrado(j2)
            round = 1
            cenario = if (cenarioOpcao == 0) Random.nextInt(1, 4)
                else cenarioOpcao
            comboHits = 0; comboSeq.clear(); comboT = 0f
            campeao = false
            vidaInicialJ1 = -1f; vidaInicialJ2 = -1f
            projeteis.clear(); particulas.clear()
            efeitos.clear(); rastros.clear()
            comecarRound()
            tela = Tela.LUTA
            pausado = false
            return
        }
        // Eliminacao N contra N (Arcade / VS CPU / VS Jogador):
        // esquerda = equipeJogador, direita = equipeCpu, na
        // ordem escolhida, com a skin de cada escolha.
        when {
            ehPvp() -> {
                // Times finais decididos no START do host:
                // esquerda P1 (host), direita P2 (convidado),
                // igual nos dois aparelhos.
                equipeJogador.clear()
                equipeJogador.addAll(pvpTimeP1)
                equipeSkinsJogador.clear()
                equipeSkinsJogador.addAll(pvpSkinsP1)
                equipeCpu.clear(); equipeCpu.addAll(pvpTimeP2)
                equipeSkinsCpu.clear()
                equipeSkinsCpu.addAll(pvpSkinsP2)
                chefeAtivo = false
                cenario = pvpCenario
                pvpDenovoEu = false; pvpDenovoAmigo = false
                pvpPausaAmigo = false
                pvpVidaAnterior1 = -1f; pvpVidaAnterior2 = -1f
                pvpSomAtaque1 = -1; pvpSomAtaque2 = -1
                pvpSomY1 = -1f; pvpSomY2 = -1f; pvpSomFase = -1
                pvpSomAnuncio = ""; pvpSomDash1 = 0f
                pvpSomDash2 = 0f
                anuncioProximaLuta = rotuloFormato() + "!"
            }
            modo == Modo.ARCADE -> {
                // Etapa da escada (ou chefao na etapa final):
                // time da CPU da etapa, skins sorteadas. Seu
                // time continua o mesmo a escada inteira.
                chefeAtivo = arcadeEtapa >= arcadeTimesCpu.size
                val timeEtapa = if (chefeAtivo) timeChefao()
                    else arcadeTimesCpu[arcadeEtapa]
                equipeCpu.clear(); equipeCpu.addAll(timeEtapa)
                equipeSkinsCpu.clear()
                for (i in equipeCpu) equipeSkinsCpu.add(1)
                cenario = if (cenarioOpcao == 0)
                    Random.nextInt(1, 4) else cenarioOpcao
                anuncioProximaLuta = if (chefeAtivo)
                    "⚠ ASSOMBRADO ⚠" else rotuloFormato() + "!"
            }
            else -> { // VS CPU (e attract N=1): times montados
                chefeAtivo = false
                cenario = if (cenarioOpcao == 0)
                    Random.nextInt(1, 4) else cenarioOpcao
                anuncioProximaLuta = rotuloFormato() + "!"
            }
        }
        completarTime(equipeJogador, equipeSkinsJogador)
        completarTime(equipeCpu, equipeSkinsCpu)
        idxEquipeJogador = 0; idxEquipeCpu = 0
        equipeVencedora = -1
        selJogador = equipeJogador[0]; selCpu = equipeCpu[0]
        j1 = criarLutador(selJogador, 280f, 0,
            equipeSkinsJogador[0])
        j2 = criarLutador(selCpu, 680f, 1, equipeSkinsCpu[0],
            forte = cpuEhChefaoForte())
        avisarEstiloAssombrado(j1); avisarEstiloAssombrado(j2)
        round = 1
        comboHits = 0; comboSeq.clear(); comboT = 0f
        campeao = false
        vidaInicialJ1 = -1f; vidaInicialJ2 = -1f
        projeteis.clear(); particulas.clear()
        efeitos.clear(); rastros.clear()
        comecarRound()
        tela = Tela.LUTA
        pausado = false
    }

    /**
     * Fim de uma luta da eliminacao: quem perdeu sai e o
     * proximo do time dele entra; quem venceu fica em campo
     * com a vida restante +15% de recuperacao (ate o maximo),
     * estilo KOF. Empate (tempo esgotado com a mesma fracao de
     * vida): os dois saem. Vence o time que eliminar todos os
     * N do outro. No Arcade, vencer a etapa da bonus de
     * pontos e vencer o chefao marca campeao (ending).
     */
    private fun avancarEquipes() {
        val vencedor = vencedorRound
        if (vencedor !== j1) idxEquipeJogador++
        if (vencedor !== j2) idxEquipeCpu++
        if (idxEquipeJogador >= equipeJogador.size ||
            idxEquipeCpu >= equipeCpu.size) {
            fase = 3; faseT = 999f
            equipeVencedora = when {
                idxEquipeJogador >= equipeJogador.size &&
                    idxEquipeCpu >= equipeCpu.size -> 2
                idxEquipeCpu >= equipeCpu.size -> 0
                else -> 1
            }
            campeao = modo == Modo.ARCADE && chefeAtivo &&
                equipeVencedora == 0 && !attractAtivo
            if (modo == Modo.ARCADE && !attractAtivo &&
                equipeVencedora == 0) {
                // Bonus de etapa: fechar o time + quem sobrou
                // do seu time em pe vale pontos extras
                val restantes = equipeJogador.size -
                    idxEquipeJogador
                pontuacaoArcade += 2000 + restantes * 500 +
                    if (chefeAtivo) 5000 else 0
            }
            anuncio = when {
                campeao -> "CAMPEÃO!"
                equipeVencedora == 2 -> "EMPATE!"
                ehPvp() && equipeVencedora == 0 ->
                    "JOGADOR 1 VENCEU!"
                ehPvp() -> "JOGADOR 2 VENCEU!"
                equipeVencedora == 0 -> "SEU TIME VENCEU!"
                else -> "TIME DA CPU VENCEU"
            }
            return
        }
        // Vida/energia de quem ficou em campo (vencedor da luta)
        val vidaFicaJ1 = if (vencedor === j1)
            min(j1.vidaMaxAtual(), j1.vida + j1.vidaMaxAtual() * 0.15f)
            else -1f
        val vidaFicaJ2 = if (vencedor === j2)
            min(j2.vidaMaxAtual(), j2.vida + j2.vidaMaxAtual() * 0.15f)
            else -1f
        val energiaJ1 = if (vencedor === j1) j1.energia else 30f
        val energiaJ2 = if (vencedor === j2) j2.energia else 30f
        val vencedorEhJ1 = vencedor === j1
        val vencedorEhJ2 = vencedor === j2
        // Quem ficou em campo mantem o estilo que estava copiando
        val estiloFicaJ1 = if (vencedorEhJ1) j1.estiloIdx else -1
        val estiloFicaJ2 = if (vencedorEhJ2) j2.estiloIdx else -1
        selJogador = equipeJogador[idxEquipeJogador]
        selCpu = equipeCpu[idxEquipeCpu]
        j1 = criarLutador(selJogador, 280f, 0,
            equipeSkinsJogador[idxEquipeJogador])
        j2 = criarLutador(selCpu, 680f, 1,
            equipeSkinsCpu[idxEquipeCpu],
            forte = cpuEhChefaoForte())
        if (j1.assombrado && estiloFicaJ1 >= 0) {
            j1.estiloIdx = estiloFicaJ1
            j1.def = LUTADORES[estiloFicaJ1]
        }
        if (j2.assombrado && estiloFicaJ2 >= 0) {
            j2.estiloIdx = estiloFicaJ2
            j2.def = LUTADORES[estiloFicaJ2]
        }
        j1.energia = energiaJ1; j2.energia = energiaJ2
        avisarEstiloAssombrado(j1); avisarEstiloAssombrado(j2)
        vidaInicialJ1 = vidaFicaJ1; vidaInicialJ2 = vidaFicaJ2
        round++
        anuncioProximaLuta = when {
            vencedorEhJ1 -> "PRÓXIMO: ${nomeExibido(j2)}"
            vencedorEhJ2 -> "PRÓXIMO: ${nomeExibido(j1)}"
            else -> "LUTA $round"
        }
        comboHits = 0; comboSeq.clear(); comboT = 0f
        comecarRound()
    }

    /**
     * Troca de estilo do Assombrado durante a luta (jogavel, CPU
     * ou chefao): a cada ~8s ou ao perder 1/3 da vida (2/3 e 1/3
     * restantes), ele copia outro dos 6 lutadores sorteado
     * (nunca o estilo atual nem ele mesmo), com aviso na tela.
     * So troca livre (sem golpe/hitstun, no chao) pra nao quebrar
     * um golpe no meio; se estiver ocupado, espera liberar. A
     * skin (cor dos olhos/aura) nao muda na troca.
     */
    private fun atualizarAssombrado(dt: Float) {
        if (fase != 1) return
        for (l in listOf(j1, j2)) {
            if (!l.assombrado) continue
            l.trocaEstiloT -= dt
            val fracao = l.vida / l.vidaMaxAtual()
            val limiaresAgora = when {
                fracao <= 1f / 3f -> 2
                fracao <= 2f / 3f -> 1
                else -> 0
            }
            val perdeuTerco = limiaresAgora > l.limiaresEstilo
            if (l.trocaEstiloT > 0f && !perdeuTerco) continue
            if (l.ataque > 0 || l.hitstun > 0f || !l.noChao() ||
                l.caido) continue
            l.limiaresEstilo = limiaresAgora
            l.trocaEstiloT = 8f
            var novo = l.estiloIdx
            while (novo == l.estiloIdx)
                novo = Random.nextInt(ASSOMBRADO_IDX)
            l.estiloIdx = novo
            l.def = LUTADORES[novo]
            avisarEstiloAssombrado(l)
            faiscas(l.x, CHAO - 184f - l.y, corOlhosAssombrado(l.skin))
            faiscas(l.x, CHAO - 118f - l.y, Color.rgb(239, 68, 68))
            somMenu("pronto")
        }
    }

    private fun comecarRound() {
        j1.x = 280f; j2.x = 680f
        for (l in listOf(j1, j2)) {
            l.y = 0f; l.vx = 0f; l.vy = 0f
            // Vida cheia, exceto quem ficou em campo no 3 contra 3
            val vidaInicial = if (l === j1) vidaInicialJ1 else vidaInicialJ2
            l.vida = if (vidaInicial > 0f)
                min(l.vidaMaxAtual(), vidaInicial) else l.vidaMaxAtual()
            l.ataque = 0; l.hitstun = 0f; l.blockstun = 0f; l.caido = false; l.agachado = false; l.lagT = 0f; l.invulnT = 0f; l.dancaT = 0f; l.escudoT = 0f; l.overclockT = 0f
            l.golpeRotulo = ""; l.golpeAgarrao = false; l.golpeDerruba = false
            l.golpeLanca = false; l.golpeTrocaLado = false
            l.contraT = 0f; l.costasT = 0f; l.contadorEspecial = 0
            l.dashT = 0f; l.dashDir = 0; l.correndo = false; l.puloCortado = false; l.puloCorrida = false; l.andando = 0; l.defendendo = false
            l.golpeDano = 0f; l.golpeAlcance = 0f; l.golpeEmpurrao = 0f; l.vx = 0f
            l.puloPreT = 0f; l.puloPreVy = 0f; l.puloPreVx = 0f; l.impulsoT = 0f
            l.pousoT = 0f; l.pousoForca = 0f; l.agachamento = 0f; l.passoT = 0f
            l.fasePasso = 0f; l.ultimoMeioPasso = 0 // ciclo do passo recomeca no contato
            l.ataqueStartup = 0f; l.ataqueAtivoT = 0f; l.ataqueRecuperacao = 0f
            l.ataqueConectou = false; l.projetilPendente = false
            l.golpeBaixo = false; l.ataqueAereoFeito = false
            l.garraEtapa = 0; l.garraDano = 0f; l.garraLanca = false
            l.garraDerruba = false; l.garraRotulo = "" 
            l.flashImpactoT = 0f; l.corridaVel = 0f; l.piscar = 0f
            l.impulsoPendente = false; l.unicoPendente = false
            l.pousoRecuperacao = 0f
            l.rastroT = 0f; l.reacaoT = 0f; l.reacaoDur = 0f; l.reacaoTipo = 0
            l.reacaoForca = 0f; l.bloqueioT = 0f; l.recuoT = 0f; l.caidoT = 0f
            // Levanta agachado pro anuncio do round (cair/levantar)
            l.levantarT = 0.42f
            l.energia = max(l.energia, 30f)
        }
        j1.virado = 1; j2.virado = -1
        entradaLocal.reiniciar(); entradaRemota.reiniciar()
        pvpBufferRemotoTipo = 0; pvpBufferRemotoT = 0f
        roundTempoInfinito = modo == Modo.TREINO ||
            (if (modo == Modo.PVP) pvpTempoRound
             else tempoRound) >= TEMPO_INFINITO
        timer = if (roundTempoInfinito) TEMPO_INFINITO.toFloat()
            else if (modo == Modo.PVP) pvpTempoRound.toFloat()
            else tempoRound.toFloat()
        projeteis.clear(); efeitos.clear(); rastros.clear()
        vencedorRound = null; hitstopT = 0f; bufferNome = null; bufferTipo = 0; bufferT = 0f
        comboHits = 0; comboLado = 0; comboT = 0f; comboSeq.clear()
        vidaInicialJ1 = -1f; vidaInicialJ2 = -1f
        anuncio = anuncioProximaLuta
            ?: if (modo == Modo.TREINO) "TREINO" else "ROUND $round"
        anuncioProximaLuta = null
        if (vsPendente) { // VS cheio primeiro, anuncio depois
            vsPendente = false
            anuncioGuardadoVs = anuncio; anuncio = ""
            fase = 4; faseT = 1.9f
        } else { fase = 0; faseT = 0.9f }
        // Assombrado: relogio e tercos de vida recomecam a
        // cada round (o estilo copiado continua o mesmo)
        for (l in listOf(j1, j2)) if (l.assombrado) {
            l.trocaEstiloT = 8f; l.limiaresEstilo = 0
        }
        j1.somDashAnterior = 0f; j2.somDashAnterior = 0f
        somMenu("pronto")
    }

    /** Mantem os cursores coerentes com a selecao (0.17.0):
     *  selJogador = meu cursor; selCpu = cursor do outro lado
     *  (time da CPU no VS, amigo no PvP, silhueta no Arcade). */
    private fun sincronizarSelecao() {
        if (ehPvp()) return // outro lado vem da rede
        if (modo == Modo.ARCADE) {
            // Silhueta da direita: um amigo fora do seu time
            selCpu = (0 until ASSOMBRADO_IDX).firstOrNull {
                it != selJogador && it !in equipeJogador
            } ?: outroLutador(selJogador)
        } else if (modo == Modo.TREINO &&
            selCpu == selJogador) {
            selCpu = outroLutador(selJogador)
        }
        // VS CPU: selCpu e o cursor do time da CPU, livre
        // (pode repetir lutador do seu time: espelho vale)
    }

    private fun atualizar(dt: Float) {
        // Hitstop congela tambem o relogio VISUAL (0.23.0): clip,
        // plateia e neon param junto com a simulacao por aqueles
        // ticks (antes o tempoGlobal seguia e o corpo congelado
        // continuava animando por baixo). Particulas/flash/shake
        // seguem em tempo real, por cima do congelamento.
        val congelado = hitstopT > 0f &&
            (tela == Tela.LUTA || tela == Tela.ATTRACT)
        tempoGlobal += if (congelado) dt * 0.06f else dt
        // HUD estilo KOF (0.9.32): a parte branca/amarela do dano
        // desce atrasada atras da vida real (so visual, nao entra
        // no PvP nem no balanceamento). Vale tambem pro convidado.
        if (this::j1.isInitialized && this::j2.isInitialized) {
            for (l in listOf(j1, j2)) {
                if (l.vidaExibida < 0f || l.vida > l.vidaExibida)
                    l.vidaExibida = l.vida
                else if (l.vidaExibida > l.vida)
                    l.vidaExibida = max(l.vida,
                        l.vidaExibida - dt * l.vidaMaxAtual() * 0.22f)
            }
        }
        atualizarFluxoArcade(dt) // splash/intro/attract (0.12.0)
        atualizarMusica() // menu x cenario da luta (0.9.29)
        // Ducking: volume da musica cai no K.O. e volta suave
        if (musicaDuckT > 0f) musicaDuckT -= dt
        musicaTrack?.let { tr ->
            val base = if (musicaTema == 3) 0.42f else 0.50f
            val fator = if (musicaDuckT > 0f)
                0.35f + 0.65f * (1f - musicaDuckT / 1.4f)
                    .coerceIn(0f, 1f) else 1f
            try { tr.setVolume(base * fator) } catch (e: Exception) { }
        }
        if (tremorT > 0f) {
            tremorT -= dt
            if (tremorT <= 0f) { tremor = 0f; tremorDur = 0.2f }
        }
        // Camera SO frente/tras (0.23.0): suavizada no UPDATE
        // (antes era no desenho, dependente do fps), zona morta
        // no meio pra nao ficar perseguindo cada passinho, sem
        // zoom e sem subir/descer. Congela no hitstop junto.
        if ((tela == Tela.LUTA || tela == Tela.ATTRACT) &&
            this::j1.isInitialized && this::j2.isInitialized &&
            hitstopT <= 0f) {
            val meioAlvo = ((j1.x + j2.x) / 2f).coerceIn(340f, 620f)
            val erroCam = meioAlvo - cameraMeio
            if (abs(erroCam) > 16f)
                cameraMeio += erroCam * min(1f, dt * 6.5f)
        }
        // 0.25.0: no hitstop NADA anda -- lutadores, particulas,
        // lascas, anel, speedlines, flash e plateia congelam
        // juntos por aqueles ticks (o impacto "segura" na tela
        // igual KOF); depois tudo retoma de onde parou.
        if (!congelado) {
            if (impactoFlashT > 0f) impactoFlashT -= dt
            if (plateiaAgitacao > 0f)
                plateiaAgitacao = max(0f, plateiaAgitacao - dt * 0.55f)
            atualizarParticulas(dt)
        }
        if (ehPvp()) pvpAtualizarRede(dt)
        if (tela == Tela.SELECAO && roletaAtiva) {
            roletaT -= dt
            roletaPassoT -= dt
            if (roletaT <= 0f) {
                // Fim da roleta: para num lutador sorteado
                roletaAtiva = false
                // Sorteia fora do time sendo montado (meu ou
                // o da CPU no VS); no treino, qualquer um
                val sorteado = LUTADORES.indices
                    .filter { it !in timeEmMontagem() }.random()
                if (escolhendoCpu()) selCpu = sorteado
                else selJogador = sorteado
                sincronizarSelecao()
                if (ehPvp()) {
                    pvpProntoEu = false
                    pvpEnviarSelecao()
                }
                somMenu("confirmar")
            } else if (roletaPassoT <= 0f) {
                roletaPassoT = 0.06f
                selJogador = (selJogador + 1) % LUTADORES.size
                somMenu("roleta")
            }
        }
        if ((tela != Tela.LUTA && tela != Tela.ATTRACT) ||
            pausado || pvpPausaAmigo || pvpConexaoPerdida) return
        // Quack do Piu no idle (so som; convidado infere local)
        atualizarPatoIdle(dt)
        // Convidado PvP nao simula a luta: so renderiza o estado
        // que o host manda (snapshot) + particulas locais
        if (ehConvidadoPvp()) return
        // Hitstop curto estilo KOF: impacto congela so por instantes
        // (particulas/tremor acima seguem), sem travar o ritmo.
        if (hitstopT > 0f) { hitstopT -= dt; return }

        faseT -= dt
        if (comboT > 0f) { comboT -= dt; if (comboT <= 0f) { comboHits = 0; comboSeq.clear() } }
        if (comboTextoT > 0f) comboTextoT -= dt
        if (contraT > 0f) contraT -= dt
        if (comboPopT > 0f) comboPopT -= dt
        if (avisoAssombradoT > 0f) avisoAssombradoT -= dt
        when (fase) {
            4 -> if (faseT <= 0f) { fase = 0; faseT = 0.9f
                anuncio = anuncioGuardadoVs; somMenu("pronto") }
            0 -> if (faseT <= 0f) { fase = 1; anuncio = "LUTEM!"; faseT = 0.4f; somMenu("lutem") }
            2 -> if (faseT <= 0f) {
                if (ehEliminacao()) {
                    // Eliminacao: proxima luta ou vitoria do time
                    avancarEquipes()
                } else if (j1.vitorias >= 2 || j2.vitorias >= 2) {
                    // Treino: melhor de 3 rounds, como sempre
                    fase = 3; faseT = 999f
                    anuncio = when {
                        j1.vitorias >= 2 && j1.assombrado ->
                            "ASSOMBRADO VENCEU!"
                        j1.vitorias >= 2 ->
                            "${j1.def.nomeCompleto} VENCEU!"
                        j2.assombrado -> "ASSOMBRADO VENCEU"
                        else -> "${j2.def.nomeCompleto} VENCEU"
                    }
                } else {
                    round++; comecarRound()
                }
            }
        }
        if (fase == 2) {
            // 0.10.0: no K.O. a fisica continua em camera lenta
            // no comeco (queda animada de verdade, vencedor em
            // pose) - antes a fase 2 retornava e a queda
            // congelava no primeiro quadro. Sem entrada nem dano
            // novo (aplicarDano so vale na fase 1).
            val dtKo = dt * if (faseT > 1.05f) 0.35f else 1f
            fisica(j1, j2, dtKo)
            fisica(j2, j1, dtKo)
            atualizarProjeteis(dtKo)
            return
        }
        if (fase != 1 && fase != 0) return
        if (fase == 1 && !tempoInfinito()) { // PvP: host conta o tempo
            timer -= dt
            if (timer <= 0f) { timer = 0f; fimDoRound(tempoEsgotado = true); return }
        }
        if (anuncio == "LUTEM!" && faseT <= 0f) anuncio = ""

        // Buffer (0.9.25): executa o toque guardado assim que
        // libera (golpe, hitstun, blockstun ou pouso) ou direto
        // na janela de cancelamento, se o golpe conectou
        if (bufferT > 0f) bufferT -= dt else { bufferNome = null; bufferTipo = 0 }
        val nomeBuffer = bufferNome
        if (nomeBuffer != null && fase == 1 &&
            (!j1.ocupado() || podeCancelar(j1, bufferTipo))) {
            val tipoBuffer = bufferTipo
            bufferNome = null; bufferTipo = 0; bufferT = 0f
            executarAcao(nomeBuffer, forcado = true, tipoEspecial = tipoBuffer)
        }
        atualizarAssombrado(dt) // troca de estilo, se for a hora
        if (attractAtivo) {
            // Demonstracao: CPU dos dois lados (esquerda com a
            // CPU simples da demo, direita com a CPU de sempre)
            entradaCpuAttract(dt)
            entradaCpu(dt)
        } else entradaLutador(j1, j2, apertados, entradaLocal,
            dt, som = true)
        if (ehPvp()) {
            // Host aplica os comandos do amigo no j2 com a MESMA
            // movimentacao do jogador (dash/corrida/pulo baixo-alto)
            pvpAplicarAcoesRemotas(dt)
            entradaLutador(j2, j1, pvpDirsDoBits(pvpDirsRemotas),
                entradaRemota, dt, som = false)
        } else {
            entradaCpu(dt)
        }
        fisica(j1, j2, dt)
        fisica(j2, j1, dt)
        resolverPushbox()
        j1.x = j1.x.coerceIn(50f, VW - 50f)
        j2.x = j2.x.coerceIn(50f, VW - 50f)
        // Facing lock (0.25.0): vira SO no chao neutro -- durante
        // golpe, hitstun, blockstun, pulo e pre-pulo a frente
        // fica travada (cross-up de verdade, sem girar no meio
        // do golpe nem apanhando de costas virando sozinho).
        fun neutroNoChao(l: Lutador) = l.noChao() && l.ataque == 0 &&
            l.hitstun <= 0f && l.blockstun <= 0f && !l.caido &&
            l.puloPreT <= 0f
        if (neutroNoChao(j1)) j1.virado = if (j2.x >= j1.x) 1 else -1
        if (neutroNoChao(j2)) j2.virado = if (j1.x >= j2.x) 1 else -1

        atualizarProjeteis(dt)

        if (modo == Modo.TREINO) {
            // Oponente parado se recupera pra treinar sem parar
            if (j2.vida < j2.vidaMaxAtual()) j2.vida = min(j2.vidaMaxAtual(), j2.vida + dt * 4f)
            if (j1.vida < j1.vidaMaxAtual()) j1.vida = min(j1.vidaMaxAtual(), j1.vida + dt * 4f)
            // Energia recarrega sozinha no treino (0.30.8):
            // especial/forte sempre testaveis, sem esperar bater
            j1.energia = min(100f, j1.energia + dt * 25f)
            j2.energia = min(100f, j2.energia + dt * 25f)
        } else if (fase == 1 && (j1.vida <= 0f || j2.vida <= 0f)) {
            fimDoRound(tempoEsgotado = false)
        }
    }

    private fun fimDoRound(tempoEsgotado: Boolean) {
        if (fase != 1) return
        fase = 2; faseT = 1.6f
        val frac1 = j1.vida / j1.vidaMaxAtual()
        val frac2 = j2.vida / j2.vidaMaxAtual()
        // 0.26.1 K.O. duplo = empate (igual ao 3DS): os dois
        // caem, ninguem ganha o round por estar "menos morto"
        val koDuplo = !tempoEsgotado && j1.vida <= 0f && j2.vida <= 0f
        val vencedor = when {
            koDuplo -> null
            frac1 > frac2 -> j1
            frac2 > frac1 -> j2
            else -> null
        }
        vencedorRound = vencedor
        // Na eliminacao quem conta e o time, sem bolinha de round
        if (vencedor != null && !ehEliminacao()) vencedor.vitorias++
        val perdedor = if (vencedor === j1) j2 else if (vencedor === j2) j1 else null
        if (koDuplo) {
            for (l in listOf(j1, j2)) {
                l.caido = true; l.caidoT = 0f
                l.vida = max(0f, l.vida)
                poeiraChao(l.x, 10, 1.1f)
            }
            tremer(9f, ultimoContatoDir, 0.30f)
        }
        if (perdedor != null && !tempoEsgotado) {
            perdedor.caido = true; perdedor.caidoT = 0f
            perdedor.vida = max(0f, perdedor.vida)
            // Poeira e anel quando o corpo bate no chao (0.9.24)
            poeiraChao(perdedor.x, 10, 1.1f)
            efeitos.add(Efeito(perdedor.x, CHAO + 2f, 0f, 0f, 0.34f, 0.34f,
                Color.rgb(216, 180, 254), 26f, 3))
            tremer(9f, ultimoContatoDir, 0.30f)
        }
        anuncio = if (tempoEsgotado) "TEMPO ESGOTADO" else "K.O.!"
        // Bonus de round no Arcade (0.12.0): vencer vale pontos
        // pelo tempo que sobrou e pela vida restante; round
        // perfeito (sem apanhar) da bonus grande e aviso.
        if (modo == Modo.ARCADE && !attractAtivo &&
            vencedor === j1) {
            pontuacaoArcade += 1000 +
                (max(0f, min(timer, 99f)) * 20f).toInt() +
                (frac1 * 1000f).toInt()
            if (j1.vida >= j1.vidaMaxAtual() && !tempoEsgotado) {
                pontuacaoArcade += 3000
                anuncio = "PERFEITO!"
            }
        }
        musicaDuckT = 1.4f // 0.10.0: musica abaixa pro impacto
        // K.O. (0.25.0): hitstop maior (12 ticks) + explosao de
        // impacto NO ultimo contato exato, flash cheio, shake
        // grande no sentido do golpe e plateia explodindo. Tempo
        // esgotado nao explode (ninguem caiu).
        plateiaAgitacao = 1f
        if (perdedor != null && !tempoEsgotado) {
            hitstopT = max(hitstopT, 12f / 60f) // K.O. = 12f (0.25.0)
            impactoEfeitos(ultimoContatoX, ultimoContatoY,
                ultimoContatoDir, Color.rgb(250, 204, 21), 1.75f)
            faiscasImpacto(ultimoContatoX, ultimoContatoY,
                ultimoContatoDir, Color.WHITE)
            tremer(13f, ultimoContatoDir, 0.36f)
            impactoFlashDur = 0.16f; impactoFlashForca = 1f
        } else {
            impactoFlashDur = 0.10f; impactoFlashForca = 0.6f
        }
        impactoFlashT = impactoFlashDur; impactoFlashCor = Color.WHITE
        somMenu("ko")
    }

    /**
     * Movimentacao estilo KOF (0.9.15):
     * - toque duplo pra frente/tras (▶▶ / ◀◀) = dash rapido;
     *   dash pra tras e evasivo (invulneravel por instantes)
     * - continuar segurando pra frente depois do dash, ou segurar
     *   pra frente por um tempo estando longe, = corrida
     * - toque rapido em cima = pulo baixo; segurar cima = pulo alto
     *   (soltar cima no comeco da subida corta o impulso)
     * - corrida/dash + pulo (baixo ou alto) preserva e aumenta o
     *   momento horizontal; pousar segurando pra frente retoma a
     *   corrida na hora, sem esperar (0.9.23)
     */
    /** Entrada de um lutador controlado por gente: o jogador
     *  local (direcoes dos botoes virtuais) ou, no PvP, o amigo
     *  remoto (direcoes vindas da rede, aplicadas pelo host no
     *  j2). Mesmo dash/corrida/pulo baixo-alto pros dois. */
    private fun entradaLutador(l: Lutador, outro: Lutador,
            dirs: Set<String>, estado: EstadoEntrada, dt: Float,
            som: Boolean) {
        val esq = dirs.contains("esq")
        val dir = dirs.contains("dir")
        val cima = dirs.contains("cima")
        if (fase != 1) {
            l.andando = 0; l.correndo = false
            estado.prevEsq = esq; estado.prevDir = dir; estado.prevCima = cima
            return
        }
        if (estado.ultimoToqueT > 0f) estado.ultimoToqueT -= dt
        // Borda de subida: comecou a apertar a direcao agora
        val apertou = when {
            esq && !estado.prevEsq -> -1
            dir && !estado.prevDir -> 1
            else -> 0
        }
        if (apertou != 0 && l.noChao() && !l.ocupado() && !l.agachado) {
            if (estado.ultimoToqueDir == apertou && estado.ultimoToqueT > 0f) {
                // Toque duplo: dash na direcao apertada; pra tras
                // e evasivo, invulneravel por instantes (janela
                // conforme o estilo: Darkness foge melhor, Batuta
                // pesado tem janela curta)
                val paraFrente = apertou == l.virado
                val estilo = estiloMecanica(l.def)
                l.dashDir = apertou
                l.dashT = if (paraFrente) estilo.dashFrenteT
                    else estilo.dashTrasT
                l.correndo = false
                if (!paraFrente)
                    l.invulnT = max(l.invulnT, estilo.dashTrasInvuln)
                estado.ultimoToqueDir = 0; estado.ultimoToqueT = -1f
            } else {
                estado.ultimoToqueDir = apertou; estado.ultimoToqueT = 0.32f
            }
        }
        l.agachado = dirs.contains("baixo") && l.noChao()
        val segurandoDirFrente =
            (l.virado == 1 && dir) || (l.virado == -1 && esq)
        // Na recuperacao curta do pouso segurando pra frente, a
        // corrida fica armada e retoma assim que o pouso libera
        val pousoArmado = l.pousoRecuperacao > 0f && segurandoDirFrente &&
            l.ataque == 0 && l.hitstun <= 0f && l.blockstun <= 0f
        l.andando = when {
            (l.ocupado() && !pousoArmado) || l.agachado -> 0
            esq -> -1
            dir -> 1
            else -> 0
        }
        // Defender: segurar pra tras em relacao ao OPONENTE
        // (0.27.0: no cross-up o virado esta travado e a defesa
        // invertia -- segurar longe do oponente virava andar
        // pra cima dele); no blockstun segue defendendo
        val dirOponente = if (outro.x >= l.x) 1 else -1
        val paraTras = (dirOponente == 1 && esq) ||
            (dirOponente == -1 && dir)
        l.defendendo = l.noChao() && l.ataque == 0 &&
            l.dashT <= 0f && l.puloPreT <= 0f &&
            (paraTras || l.blockstun > 0f)
        // Corrida: segurar pra frente (depois do dash ou de longe)
        val segurandoFrente = l.andando == l.virado && l.noChao() &&
            (!l.ocupado() || pousoArmado)
        if (segurandoFrente) {
            estado.segurandoFrenteT += dt
            val longe = abs(outro.x - l.x) > 210f
            if ((l.dashT > 0f && l.dashDir == l.virado) ||
                (longe && estado.segurandoFrenteT > 0.25f)) {
                l.correndo = true
            }
        } else {
            estado.segurandoFrenteT = 0f
            if (l.andando != l.virado && !pousoArmado) l.correndo = false
        }
        if ((l.ocupado() && !pousoArmado) || l.agachado ||
            !l.noChao()) l.correndo = false
        // Pulo (0.9.24): apertar cima agacha rapidinho (pre-pulo
        // squash de 0,055s) e impulsiona; o momento horizontal
        // da corrida/dash vai guardado e sai junto no impulso.
        if (cima && !estado.prevCima && l.noChao() && !l.ocupado() && !l.agachado) {
            val vxPulo = when {
                l.dashT > 0f -> l.dashDir * l.def.velocidade * 2.45f
                l.correndo -> l.virado * l.def.velocidade * 2.2f
                else -> l.andando * l.def.velocidade * 1.05f
            }
            iniciarPulo(l, l.def.puloVy, vxPulo,
                corrida = l.correndo || (l.dashT > 0f && l.dashDir == l.virado),
                cortado = false)
        }
        // Soltou cima cedo: corta o impulso = pulo baixo (hop),
        // valendo ja no pre-pulo (toque rapido) e na subida.
        // Segurar cima mantem o pulo alto inteiro. Altura do hop
        // conforme o estilo (Piu saltitante pula mais alto).
        if (!cima && estado.prevCima && !l.puloCortado) {
            val vyHop = l.def.puloVy * estiloMecanica(l.def).hopFator
            if (l.puloPreT > 0f && l.puloPreVy > vyHop * 1.07f) {
                l.puloPreVy = vyHop * 1.07f
                l.puloCortado = true
            } else if (!l.noChao() && l.vy > vyHop) {
                l.vy = vyHop
                l.puloCortado = true
            }
        }
        estado.prevEsq = esq; estado.prevDir = dir; estado.prevCima = cima
    }

    /**
     * CPU tatica (0.9.23), sem mudar vida/dano: reage mais rapido
     * conforme a dificuldade (facil continua acessivel), anti-aereo
     * quando o jogador pula perto, defende ou da dash pra tras
     * contra ataque proximo, pune golpe que errou de perto e
     * aproxima correndo com pulo baixo/alto igual ao jogador.
     * Acoes: 1 andar, 2 soco, 3 chute, 4 especial, 5 defender,
     * 6 pulo, 7 golpe unico, 8 dash+corrida, 9 frente+especial,
     * 10 tras+especial, 11 corrida + pulo baixo de aproximacao.
     */
    private fun entradaCpu(dt: Float) {
        if (fase != 1) { j2.andando = 0; j2.correndo = false; return }
        if (modo == Modo.TREINO && bonecoTreino != 2) {
            // Boneco do treino (0.30.8): parado ou defendendo
            // (guarda de verdade: chip, blockstun e agarrão
            // furando a defesa dao pra treinar). No modo CPU
            // cai no comportamento normal da CPU abaixo.
            j2.andando = 0; j2.agachado = false
            j2.defendendo = bonecoTreino == 1 && j2.noChao() &&
                j2.ataque == 0 && j2.hitstun <= 0f
            j2.dashT = 0f; j2.correndo = false; j2.puloCorrida = false; j2.puloPreT = 0f
            return
        }
        cpuT -= dt
        if (cpuReacaoT > 0f) cpuReacaoT -= dt
        val dist = abs(j1.x - j2.x)
        val direcao = if (j1.x > j2.x) 1 else -1
        // Chefao: CPU um degrau mais dificil e mais agressiva
        val difCpu = if (chefeAtivo) min(2, dificuldade + 1)
            else dificuldade
        val reacao = when (difCpu) { 0 -> 0.30f; 2 -> 0.085f; else -> 0.16f } *
            if (chefeAtivo) 0.8f else 1f
        if (cpuT <= 0f) {
            cpuT = reacao * (0.65f + Random.nextFloat() * 0.55f)
            cpuAcao = when {
                // 0.27.0: nada de soco/chute no vazio de longe
                // (alcance real ~160px); longe e aproximar/especial
                dist > 320f -> if (difCpu == 0)
                    listOf(1, 1, 8, 4).random()
                else listOf(8, 8, 11, 11, 1, 4, 9).random()
                dist > 200f -> if (difCpu == 0)
                    listOf(1, 8, 9, 6).random()
                else listOf(8, 11, 11, 8, 9, 6).random()
                dist > 130f -> listOf(1, 8, 2, 3, 4, 9, 9, 6).random()
                else -> listOf(2, 2, 3, 5, 0, 6, 7, 10, 10, 9).random()
            }
            // Aproximacao correndo/pulando e compromisso: nao troca
            // de ideia no meio do caminho
            if (cpuAcao == 11) cpuT = max(cpuT, 0.5f)
            if (cpuAcao == 8) cpuT = max(cpuT, 0.35f)
            // Golpe direcional custa 20: sem energia, troca de plano
            if ((cpuAcao == 9 || cpuAcao == 10) && j2.energia < 20f)
                cpuAcao = if (cpuAcao == 9) 8 else 5
            // 0.27.0: especial custa energia de verdade; com 50
            // a CPU as vezes solta o FORTE (baixo+especial)
            if (cpuAcao == 4 && j2.energia < 30f) cpuAcao = 8
            if (j2.energia >= 50f && dist in 170f..430f &&
                Random.nextFloat() < 0.35f) cpuAcao = 12
            else if (j2.energia >= 30f && dist > 260f && Random.nextFloat() < 0.5f) cpuAcao = 4
            // 0.30.1: so o Batuta tem projetil (Punho Sismico);
            // os outros de longe aproximam/avancam em vez de
            // soltar especial corpo a corpo no vazio
            val batutaCpu = j2.def.nome == "BATUTA"
            if (cpuAcao == 4 && dist > 340f && !batutaCpu)
                cpuAcao = if (j2.energia >= 20f) 9 else 8
            if (cpuAcao == 12 && dist > 340f && !batutaCpu)
                cpuAcao = 8
            // Batuta CPU solta o Punho Sismico de longe/medio
            // (forte as vezes, com 50) em vez de so aproximar
            if (batutaCpu && j2.energia >= 30f && dist > 300f &&
                Random.nextFloat() < 0.45f)
                cpuAcao = if (j2.energia >= 50f &&
                    Random.nextFloat() < 0.35f) 12 else 4
            // Mushi CPU: contra-ataque quando o jogador ataca de
            // perto; Alex CPU: sumico pelas costas de vez em quando
            if (j2.def.nome == "MUSHI" && j1.ataque in 1..2 &&
                dist < 210f && j2.energia >= 25f &&
                Random.nextFloat() < 0.55f) cpuAcao = 7
            if (j2.def.nome == "ALEX" && dist in 150f..330f &&
                j2.energia >= 20f && Random.nextFloat() < 0.30f)
                cpuAcao = 7
        }
        j2.andando = 0
        j2.agachado = false
        j2.defendendo = false
        // Cancelamento da CPU (0.9.25): soco/chute que conectou
        // cancela pro proximo golpe da sequencia, com chance
        // conforme a dificuldade (facil quase nao cancela)
        if ((j2.ataque in 1..2 ||
                j2.ataque in listOf(3, 5, 7)) &&
            cpuReacaoT <= 0f) {
            var proximoCpu = when (cpuAcao) {
                2 -> 1; 3 -> 2; 4 -> 3; 7 -> 6; 9 -> 7; 10 -> 8
                else -> 0
            }
            // 0.27.0: sequencia de verdade mesmo se o plano era
            // andar/defender -- soco que pegou vira chute, depois
            // especial/direcional conforme a energia
            if (proximoCpu == 0) proximoCpu = when {
                j2.ataque == 1 && dist <= 175f -> 2
                j2.energia >= 30f -> 3
                j2.energia >= 20f -> 7
                else -> 0
            }
            // Garras da CPU (0.29.0): rasgo que pegou continua a
            // sequencia -- descendente vira cruzado, cruzado
            // fecha no gancho que lanca, rekka avanca etapa a
            // etapa; de vez em quando fecha derrubando
            // (baixo+chute) em vez de lancar
            if (j2.def.nome == "DARKNESS" &&
                j2.garraEtapa > 0 && j2.ataqueConectou) {
                proximoCpu = when {
                    j2.ataque in listOf(3, 5) &&
                        j2.garraEtapa in 1..2 -> j2.ataque
                    j2.ataque == 1 && j2.garraEtapa == 1 ->
                        if (Random.nextFloat() < 0.75f) 1 else 2
                    j2.garraEtapa == 2 -> 2
                    j2.ataque == 7 -> 1
                    else -> proximoCpu
                }
                if (proximoCpu == 2 && j2.garraEtapa == 2 &&
                    Random.nextFloat() < 0.30f)
                    j2.agachado = true // gancho rasteiro derruba
            }
            val chanceCancel = when (difCpu) {
                0 -> 0.20f; 2 -> 0.90f; else -> 0.60f
            }
            if (proximoCpu > 0 && podeCancelar(j2, proximoCpu)) {
                // Uma tentativa por janela de reacao, nao por frame
                cpuReacaoT = reacao
                if (Random.nextFloat() < chanceCancel) {
                    atacar(j2, proximoCpu, forcado = true)
                    cpuAcao = 0; cpuT = max(cpuT, 0.18f)
                    return
                }
            }
        }
        if (j2.ocupado()) return
        // No ar depois de pulo de corrida, CPU segura pra frente
        // igual ao jogador: pousa e retoma a corrida
        if (!j2.noChao() && j2.puloCorrida && cpuAcao != 5) j2.andando = direcao

        // Reacoes taticas: checadas num intervalo que encolhe com a
        // dificuldade (facil demora e acerta menos a leitura)
        if (j2.noChao() && cpuReacaoT <= 0f) {
            cpuReacaoT = when (difCpu) { 0 -> 0.24f; 2 -> 0.07f; else -> 0.13f }
            val chance = min(0.95f, when (difCpu) {
                0 -> 0.22f; 2 -> 0.88f; else -> 0.58f
            } + if (chefeAtivo) 0.08f else 0f)
            // Anti-aereo: jogador pulando perto, chute pra derrubar
            // (de um pouco mais longe, recua defendendo)
            if (!j1.noChao() && j1.y > 35f && dist < 195f &&
                Random.nextFloat() < chance) {
                if (dist <= 135f) {
                    atacar(j2, 2); cpuAcao = 0; cpuT = max(cpuT, 0.18f)
                } else {
                    cpuAcao = 5; cpuT = max(cpuT, 0.22f)
                    j2.defendendo = true; j2.andando = -direcao
                }
                return
            }
            // Defesa/dash pra tras contra ataque proximo no startup
            val alcanceJ1 = alcanceCorpoACorpo(j1)
            if (alcanceJ1 > 0f && !j1.jaAcertou && dist < alcanceJ1 + 55f &&
                j1.decorridoAtaque() <
                    j1.ataqueStartup + j1.ataqueAtivoT * 0.5f &&
                Random.nextFloat() < chance) {
                if (dist < 100f && difCpu > 0 && Random.nextFloat() < 0.45f) {
                    // Dash evasivo pra tras (invulneravel por instantes)
                    val estiloCpu = estiloMecanica(j2.def)
                    j2.dashDir = -direcao; j2.dashT = estiloCpu.dashTrasT
                    j2.correndo = false
                    j2.invulnT = max(j2.invulnT, estiloCpu.dashTrasInvuln)
                }
                cpuAcao = 5; cpuT = max(cpuT, 0.22f)
                j2.defendendo = true; j2.andando = -direcao
                return
            }
            // Punir golpe que errou de perto: jogador na recuperacao,
            // fora do alcance do proprio golpe e ao alcance da CPU
            if (j1.ataque > 0 && !j1.jaAcertou && j1.ataqueDur > 0f &&
                j1.decorridoAtaque() > j1.ataqueStartup + j1.ataqueAtivoT &&
                dist > alcanceJ1 + 8f && dist < 175f &&
                Random.nextFloat() < chance) {
                if (dist <= 120f) {
                    atacar(j2, if (Random.nextBoolean()) 1 else 2)
                    cpuAcao = 0; cpuT = max(cpuT, 0.18f)
                } else {
                    // Entra correndo pra punir na sequencia
                    j2.dashDir = direcao; j2.dashT = estiloMecanica(j2.def).dashFrenteT
                    j2.correndo = true; j2.andando = direcao
                    cpuAcao = 8; cpuT = max(cpuT, 0.3f)
                }
                return
            }
            // Defender de projetil (facil defende bem menos)
            for (pr in projeteis) {
                if (pr.dono == 0 && abs(pr.x - j2.x) < 190f &&
                    Random.nextFloat() < chance + 0.12f) {
                    cpuAcao = 5; cpuT = max(cpuT, 0.22f)
                    j2.defendendo = true; j2.andando = 0
                    return
                }
            }
        }

        when (cpuAcao) {
            1 -> j2.andando = direcao
            // 0.27.0: normal so dentro do alcance real; chute
            // de perto as vezes e RASTEIRA (baixo+chute)
            2 -> if (dist > 168f) j2.andando = direcao
                else atacar(j2, 1)
            3 -> if (dist > 168f) j2.andando = direcao else {
                if (dist < 140f && Random.nextFloat() < 0.35f)
                    j2.agachado = true
                atacar(j2, 2)
            }
            4 -> if (j2.energia >= 30f && j2.noChao())
                atacar(j2, 3) else j2.andando = direcao
            12 -> if (j2.energia >= 50f && j2.noChao()) {
                atacar(j2, 5); cpuAcao = 0
            } else j2.andando = direcao
            5 -> { j2.defendendo = true; j2.andando = -direcao
                // Defesa baixa contra rasteira (0.27.0)
                j2.agachado = j1.ataque == 2 && j1.golpeBaixo }
            7 -> if (j2.noChao()) atacar(j2, 6)
                else j2.andando = direcao
            // Frente+especial de longe/medio; tras+especial de perto.
            // Zera a acao pra nao repetir e drenar a energia.
            9 -> if (j2.noChao()) { atacar(j2, 7); cpuAcao = 0 }
                else j2.andando = direcao
            10 -> if (j2.noChao()) { atacar(j2, 8); cpuAcao = 0 }
                else j2.andando = direcao
            // Dash pra frente e, segurando, corrida ate perto (KOF)
            8 -> if (j2.noChao()) {
                if (j2.dashT <= 0f && !j2.correndo && dist > 170f) {
                    j2.dashDir = direcao; j2.dashT = estiloMecanica(j2.def).dashFrenteT
                }
                j2.andando = direcao
                if (dist > 170f) j2.correndo = true else j2.correndo = false
            }
            // Corrida + pulo baixo de aproximacao (0.9.23): corre
            // ate a distancia certa e pula baixo com o momento da
            // corrida, pousando ja correndo se seguir em frente
            11 -> if (j2.noChao()) {
                j2.andando = direcao
                if (dist > 215f) {
                    if (j2.dashT <= 0f && !j2.correndo) {
                        j2.dashDir = direcao; j2.dashT = estiloMecanica(j2.def).dashFrenteT
                    }
                    j2.correndo = true
                } else {
                    iniciarPulo(j2,
                        j2.def.puloVy * estiloMecanica(j2.def).hopFator,
                        direcao * j2.def.velocidade * 2.2f,
                        corrida = true, cortado = true)
                    cpuAcao = 8; cpuT = max(cpuT, 0.35f)
                }
            }
            // Pulo baixo de aproximacao de longe, alto de perto;
            // correndo/dash o momento vai junto, igual ao jogador
            6 -> if (j2.noChao() && j2.puloPreT <= 0f) {
                val alto = dist < 175f && Random.nextBoolean()
                val vxPulo = direcao * j2.def.velocidade * when {
                    j2.dashT > 0f -> 2.45f
                    j2.correndo -> 2.2f
                    else -> 0.95f
                }
                iniciarPulo(j2, j2.def.puloVy * if (alto) 1.0f
                    else estiloMecanica(j2.def).hopFator,
                    vxPulo, corrida = j2.correndo || j2.dashT > 0f,
                    cortado = !alto)
                j2.andando = direcao
            }
        }
        if (cpuAcao != 8 && cpuAcao != 11) j2.correndo = false
    }

    private fun atacar(l: Lutador, tipo: Int, forcado: Boolean = false) {
        if ((l.ocupado() && !forcado) || fase != 1) return
        // 0.27.0: no ar so SOCO/CHUTE (um por pulo; cancelar
        // soco aereo em chute aereo continua valendo). Especial,
        // taunt, unico e direcional sao do chao -- antes o unico
        // teleportava o lutador pro chao no meio do pulo.
        if (!l.noChao()) {
            if (tipo !in 1..2) {
                if (ehMeuLutador(l)) somMenu("erro")
                return
            }
            if (l.ataqueAereoFeito && !forcado) return
            l.ataqueAereoFeito = true
        }
        // Estado da sequencia de garras ANTES de trocar o golpe
        // (0.29.0): so continua se o rasgo anterior CONECTOU e
        // ainda estamos na janela de cancelamento dele.
        val prevAtaqueGarra = l.ataque
        val prevEtapaGarra = l.garraEtapa
        val prevConectouGarra = l.ataqueConectou
        val prevEhDarkness = l.def.nome == "DARKNESS"
        // 0.27.0: especial/forte sem energia NAO sai (antes saia
        // com forca total e so zerava a barra: spam infinito).
        // Checado ANTES da troca de estilo do Assombrado.
        // 0.29.0: o 2o/3o rasgo do ESPECIAL de garras nao cobra
        // de novo (so o 1o custa, igual rekka de KOF); o
        // Assombrado troca de estilo a cada especial, entao pra
        // ele nao ha continuacao gratis.
        val continuacaoGarra = prevEhDarkness && !l.assombrado &&
            prevConectouGarra && tipo in listOf(3, 5) &&
            prevAtaqueGarra in listOf(3, 5) &&
            prevEtapaGarra in 1..2 && l.golpeDano > 0f
        val custoEspecial = if (continuacaoGarra) 0f
            else when (tipo) { 3 -> 30f; 5 -> 50f; else -> 0f }
        if (custoEspecial > 0f && l.energia < custoEspecial) {
            if (ehMeuLutador(l)) somMenu("erro")
            return
        }
        if ((tipo == 7 || tipo == 8) && l.energia < 20f) {
            if (ehMeuLutador(l)) somMenu("erro")
            return
        }
        // Trava a frente no oponente no inicio de todo golpe: mesmo se
        // ele cruzou por tras no meio do golpe anterior, o golpe novo
        // (e a magia) nunca sai de costas.
        val oponente = if (l === j1) j2 else j1
        // Facing lock (0.25.0): so encara se estava neutro no
        // chao; cancelando no meio do golpe a frente nao vira.
        if (oponente.x != l.x && l.ataque == 0 && l.noChao() &&
            l.hitstun <= 0f && l.blockstun <= 0f)
            l.virado = if (oponente.x > l.x) 1 else -1
        // ASSOMBRADO (0.9.31): o ESPECIAL (normal, forte, unico
        // e direcional) ALTERNA a silhueta pro proximo lutador
        // da lista, em ordem, e ja sai com o poder dele - mesmos
        // poderes/comandos/tempos do personagem da silhueta.
        val proximoIdx = (l.estiloIdx + 1) % ASSOMBRADO_IDX
        val custoProximo = when (tipo) {
            7, 8 -> 20f
            6 -> when (LUTADORES[proximoIdx].nome) {
                "DARKNESS", "ALEX", "PIU", "NUSCAS" -> 20f
                "MUSHI" -> 25f
                else -> 0f
            }
            else -> 0f // especial normal/forte sempre sai
        }
        if (l.assombrado && tipo in listOf(3, 5, 6, 7, 8) &&
                l.energia >= custoProximo) {
            l.estiloIdx = proximoIdx
            l.def = LUTADORES[l.estiloIdx]
            l.trocaEstiloT = 8f // nao troca de novo logo em seguida
            avisarEstiloAssombrado(l)
            faiscas(l.x, CHAO - 184f - l.y, corOlhosAssombrado(l.skin))
            faiscas(l.x, CHAO - 118f - l.y, Color.rgb(239, 68, 68))
        }
        l.dashT = 0f; l.correndo = false
        l.golpeDano = 0f; l.golpeAlcance = 0f; l.golpeEmpurrao = 0f
        l.golpeBaixo = false
        l.golpeRotulo = ""; l.golpeAgarrao = false
        l.golpeDerruba = false; l.golpeLanca = false
        l.golpeTrocaLado = false
        l.ataqueConectou = false
        l.projetilPendente = false; l.impulsoPendente = false
        l.unicoPendente = false; l.impulsoGolpeVy = 0f
        // ---- GARRAS DAS TREVAS (0.29.0, so Darkness) ----
        // Sequencia na mecanica dos golpes de garra do Iori
        // (rekka/cancel no hit), arte e nomes nossos:
        //  SOCO          = 1o rasgo descendente (5)
        //  SOCO de novo  = 2o rasgo cruzado (6), so no acerto
        //  CHUTE na seq. = gancho de garra que LANCA (9, juggle)
        //  BAIXO+CHUTE   = gancho rasteiro que DERRUBA (9)
        //  CHUTE neutro  = rasgo largo (8), tambem abre a seq.
        //  BAIXO+SOCO    = garra baixa nas pernas (5)
        //  ESPECIAL      = avanca rasgando 7/7/10 (3o lanca),
        //                  apertar de novo no acerto continua,
        //                  so o 1o custa 30
        //  BAIXO+ESP.    = forte 10/10/14 (3o derruba), custo 50
        //  FRENTE+ESP.   = avanco rasgando (11); fechando a
        //                  sequencia vira gancho que lanca (12)
        //  TRAS+ESP.     = rasgo cruzado recuando, derruba (7)
        // Defendido ou no vazio NAO continua: a recuperacao
        // inteira e punivel, igual ao cancelamento do resto.
        val ehDarkness = l.def.nome == "DARKNESS"
        val seqGarra = ehDarkness && prevEhDarkness &&
            prevConectouGarra && prevAtaqueGarra > 0 &&
            prevEtapaGarra > 0
        val baixoGarra = (tipo == 1 || tipo == 2) &&
            l.agachado && l.noChao()
        l.garraEtapa = 0; l.garraDano = 0f
        l.garraLanca = false; l.garraDerruba = false
        l.garraRotulo = ""
        if (ehDarkness) when (tipo) {
            1 -> {
                l.garraEtapa = if (seqGarra &&
                    prevEtapaGarra == 1) 2 else 1
                l.garraDano = if (l.garraEtapa == 2) 6f else 5f
                l.garraRotulo = when {
                    baixoGarra -> "Garra Baixa"
                    l.garraEtapa == 2 -> "Rasgo Cruzado"
                    !l.noChao() -> "Garra Aerea Descendente"
                    else -> "Rasgo Descendente"
                }
            }
            2 -> {
                if (seqGarra && prevEtapaGarra in 1..2) {
                    l.garraEtapa = 3; l.garraDano = 9f
                    if (baixoGarra) {
                        l.garraDerruba = true
                        l.garraRotulo = "Gancho Rasteiro"
                    } else {
                        l.garraLanca = true
                        l.garraRotulo = "Gancho das Trevas"
                    }
                } else {
                    l.garraEtapa = 1; l.garraDano = 8f
                    l.garraDerruba = baixoGarra
                    l.garraRotulo = if (baixoGarra)
                        "Rasteira de Garra"
                        else if (!l.noChao()) "Garra Aerea Cruzada"
                        else "Rasgo Largo"
                }
            }
            3, 5 -> {
                l.garraEtapa = if (continuacaoGarra)
                    prevEtapaGarra + 1 else 1
                val forteGarra = tipo == 5
                l.garraDano = when {
                    forteGarra && l.garraEtapa == 3 -> 14f
                    forteGarra -> 10f
                    l.garraEtapa == 3 -> 10f
                    else -> 7f
                }
                if (l.garraEtapa == 3) {
                    if (forteGarra) l.garraDerruba = true
                    else l.garraLanca = true
                }
                l.garraRotulo = (if (forteGarra)
                    "Garras Fortes " else "Garras das Trevas ") +
                    l.garraEtapa + "/3"
            }
            7 -> {
                l.garraEtapa = if (seqGarra &&
                    prevEtapaGarra in 1..2)
                    prevEtapaGarra + 1 else 1
                l.garraDano = when (l.garraEtapa) {
                    3 -> 12f; 2 -> 10f; else -> 11f
                }
                l.garraLanca = l.garraEtapa == 3
                l.garraRotulo = if (l.garraEtapa == 3)
                    "Gancho Avancando" else "Avanco Rasgando"
            }
            8 -> {
                l.garraEtapa = 2; l.garraDano = 7f
                l.garraDerruba = true
                l.garraRotulo = "Rasgo de Recuo"
            }
            6 -> {
                // Teleporte arma o rasgo cruzado (ver efeito)
                l.garraEtapa = 1
                l.garraRotulo = "Teleporte Sombrio"
            }
        }
        // Rotulos dos normais por estilo (0.30.0) + bonus pelas
        // costas do Alex + chute rodado do Nuscas troca de lado
        if (tipo == 1 || tipo == 2) {
            l.golpeRotulo = when (l.def.nome) {
                "BATUTA" -> if (tipo == 1) "Soco Pesado"
                    else "Chute Pesado"
                "NUSCAS" -> if (tipo == 1) "Soco Giratório"
                    else "Chute Rodado"
                "PIU" -> if (tipo == 1) "Soco Esforçado"
                    else "Chute Rodado Atrapalhado"
                "MUSHI" -> if (tipo == 1) "Palma de Judô"
                    else "Chute de Judô"
                "ALEX" -> if (tipo == 1) "Soco Preciso"
                    else "Chute Baixo Preciso"
                else -> l.garraRotulo
            }
            if (l.def.nome == "NUSCAS" && tipo == 2)
                l.golpeTrocaLado = true
            if (l.def.nome == "ALEX" && l.costasT > 0f) {
                l.golpeDano = 3f // bonus pelas costas (fisica soma)
                l.golpeRotulo += " pelas Costas"
                l.costasT = 0f
            }
        }
        if (tipo == 6) { golpeUnico(l); return }
        if (tipo == 7 || tipo == 8) { golpeDirecional(l, tipo); return }
        if (custoEspecial > 0f) l.energia -= custoEspecial
        l.ataque = tipo
        l.jaAcertou = false
        // 0.27.0: BAIXO+SOCO = soco baixo (pega agachado),
        // BAIXO+CHUTE = rasteira (derruba, um pouco mais lenta)
        l.golpeBaixo = (tipo == 1 || tipo == 2) &&
            l.agachado && l.noChao()
        l.ataqueDur = when (tipo) {
            // Cruzado um pouco mais comprometido que o 1o rasgo;
            // gancho e o fechamento pesado da sequencia
            1 -> l.def.durSoco + if (l.golpeBaixo) 0.03f else 0f +
                if (l.garraEtapa == 2) 0.03f else 0f
            2 -> l.def.durChute + if (l.golpeBaixo) 0.09f else 0f +
                if (l.garraEtapa == 3) 0.04f else 0f
            // Rekka de garras: cada rasgo e mais curto que o
            // especial antigo de projetil (0,48s); o 3o segura
            // mais na recuperacao (punivel se errar/defender)
            3 -> if (ehDarkness) when (l.garraEtapa) {
                    3 -> 0.42f; else -> 0.34f
                } else l.def.durEspecial
            5 -> if (ehDarkness) when (l.garraEtapa) {
                    3 -> 0.50f; else -> 0.40f
                } else l.def.durEspecial
            else -> 0.75f
        }
        l.ataqueT = l.ataqueDur
        if ((tipo == 3 || tipo == 5) && l.def.nome == "ALEX") {
            // Avanco baixo do Alex (0.30.0): rapido preciso por
            // baixo, SEM projetil. Baixo+AVANCO = versao forte, mais
            // longa e com mais dano/empurrao. O avanco so sai no fim
            // do startup (impulso pendente, aplicado em fisica()).
            val forte = tipo == 5
            l.ataqueDur = l.def.durEspecial + if (forte) 0.06f else 0f
            l.ataqueT = l.ataqueDur
            l.impulsoPendente = true
            l.impulsoGolpeVx =
                l.virado * l.def.velEspecial * if (forte) 1.2f else 1f
            l.golpeDano = l.def.danoEspecial * if (forte) 1.5f else 1f
            l.golpeAlcance = 104f
            l.golpeEmpurrao = if (forte) 620f else 460f
            l.golpeBaixo = true // avanco BAIXO preciso (0.30.0)
            l.golpeRotulo = if (forte)
                "Avanço Baixo Forte" else "Avanço Baixo Preciso"
            l.jaAcertou = false
            faiscas(l.x + l.virado * 40f, CHAO - 170f - l.y,
                Color.rgb(249, 115, 22))
            somLutador(l, "especial", if (forte) 1f else 0.7f)
        } else if ((tipo == 3 || tipo == 5) && ehDarkness) {
            // GARRAS DAS TREVAS (0.29.0): sem projetil e sem bola
            // roxa -- ele AVANCA rasgando com a mao/garra na
            // frente (hitbox corpo a corpo na mao ativa, igual
            // ao SOCAO do Alex). O avanco sai no fim do startup:
            // da pra interromper batendo antes. Acertou, apertar
            // ESPECIAL de novo cancela pro proximo rasgo.
            val forteGarra = tipo == 5
            l.impulsoPendente = true
            l.impulsoGolpeVx = l.virado * when (l.garraEtapa) {
                1 -> 880f; 2 -> 760f; else -> 620f
            } * if (forteGarra) 0.92f else 1f
            l.golpeDano = l.garraDano
            l.golpeAlcance = 104f
            l.golpeEmpurrao = if (l.garraEtapa == 3) 560f
                else 340f
            l.jaAcertou = false
            faiscas(l.x + l.virado * 44f, CHAO - 210f - l.y,
                Color.rgb(168, 85, 247))
            somLutador(l, "especial",
                if (forteGarra) 1f else 0.75f)
        } else if (tipo == 3 || tipo == 5) {
            // ESTILOS KOF (0.30.0) + Punho Sismico (0.30.1):
            // Nuscas/Piu/Mushi especial corpo a corpo, sem
            // janela de erro, sem nota, sem raio, sem projetil.
            // Batuta e o UNICO com projetil: o Punho Sismico
            // nasce no fim do startup (da pra interromper
            // batendo antes) e so acerta no contato real da
            // caixa dele com a hurtbox (atualizarProjeteis).
            val forte = tipo == 5
            when (l.def.nome) {
                "BATUTA" -> { // Punho Sismico / forte que derruba
                    // Ombrada fica no frente+especial (com
                    // armadura) e no unico de longe; agarrão
                    // forte fica no cima+especial de perto.
                    l.ataqueDur = if (forte) 0.66f else 0.58f
                    l.impulsoGolpeVx = 0f // ele nao avanca: solta
                    l.golpeDano = if (forte) 20f else 14f
                    l.golpeAlcance = 0f // sem hitbox corpo a corpo
                    l.golpeEmpurrao = if (forte) 720f else 560f
                    l.golpeDerruba = forte
                    l.golpeRotulo = if (forte)
                        "Punho Sísmico Forte" else "Punho Sísmico"
                    l.projetilPendente = true
                    l.projetilForte = forte
                }
                "NUSCAS" -> { // giro avancando, troca de lado
                    l.ataqueDur = if (forte) 0.42f else 0.34f
                    l.impulsoGolpeVx = l.virado *
                        if (forte) 960f else 1060f
                    l.golpeDano = if (forte) 16f else 11f
                    l.golpeAlcance = 102f
                    l.golpeEmpurrao = 360f
                    l.golpeTrocaLado = true
                    l.golpeDerruba = forte
                    l.golpeRotulo = if (forte)
                        "Chute Rodado Forte"
                        else "Giro que Troca de Lado"
                }
                "PIU" -> { // chute rodado esforcado atrapalhado
                    l.contadorEspecial++
                    val critico = l.contadorEspecial % 4 == 0
                    l.ataqueDur = (if (forte) 0.50f else 0.40f) +
                        if (critico) 0.10f else 0f // tropeco
                    l.impulsoGolpeVx = l.virado *
                        if (forte) 850f else 930f
                    l.golpeDano = (if (forte) 16f else 11f) *
                        if (critico) 1.6f else 1f
                    l.golpeAlcance = 100f
                    l.golpeEmpurrao = 430f
                    l.golpeDerruba = forte
                    l.golpeRotulo = when {
                        critico -> "Crítico Atrapalhado!"
                        forte -> "Chute Rodado Forte"
                        else -> "Chute Rodado Esforçado"
                    }
                }
                else -> { // MUSHI: projecao / queda pesada
                    l.ataqueDur = if (forte) 0.60f else 0.50f
                    l.impulsoGolpeVx = l.virado *
                        if (forte) 680f else 770f
                    l.golpeDano = if (forte) 22f else 16f
                    l.golpeAlcance = 96f
                    l.golpeEmpurrao = 540f
                    l.golpeAgarrao = true
                    l.golpeDerruba = true
                    l.golpeRotulo = if (forte)
                        "Queda Pesada" else "Projeção de Judô"
                }
            }
            l.ataqueT = l.ataqueDur
            // Batuta nao avanca no especial: quem viaja e o
            // Punho Sismico (projetilPendente, fim do startup)
            l.impulsoPendente = l.def.nome != "BATUTA"
            l.jaAcertou = false
            faiscas(l.x + l.virado * 42f, CHAO - 180f - l.y,
                l.def.aura)
            somLutador(l, "especial", if (forte) 1f else 0.75f)
        } else if (tipo == 4) {
            // Taunt provoca e rende um pouco (0.27.0: +6, sem farm)
            l.energia = min(100f, l.energia + 6f)
            somLutador(l, "taunt")
        } else if (tipo == 1) {
            somLutador(l, "soco")
        } else if (tipo == 2) {
            somLutador(l, "chute")
        }
        // Frame data do golpe (startup/ativo/recuperacao somam a
        // duracao total de sempre)
        val tempos = temposGolpe(l.def, tipo, l.ataqueDur)
        l.ataqueStartup = tempos.startup *
            if (l.golpeBaixo && tipo == 2) 1.35f else 1f
        l.ataqueAtivoT = tempos.ativo
        if (ehDarkness && l.garraEtapa > 0) {
            // Frame data das garras (0.29.0): 1o rasgo rapido,
            // cruzado sai quase junto no cancel, gancho prepara
            // um pouco mais e fica ativo varrendo pra cima;
            // rekka do especial avanca com ativo longo na mao
            when (tipo) {
                1 -> if (l.garraEtapa == 2) {
                    l.ataqueStartup = 0.060f
                    l.ataqueAtivoT = 0.055f
                }
                2 -> if (l.garraEtapa == 3) {
                    l.ataqueStartup = 0.090f
                    l.ataqueAtivoT = 0.080f
                }
                3, 5 -> {
                    l.ataqueStartup = when {
                        l.garraEtapa > 1 -> 0.070f
                        tipo == 5 -> 0.150f
                        else -> 0.120f
                    }
                    l.ataqueAtivoT = if (l.garraEtapa == 3)
                        0.090f else 0.075f
                }
            }
        }
        l.ataqueRecuperacao = max(0.03f,
            l.ataqueDur - l.ataqueStartup - l.ataqueAtivoT)
    }

    /** 0.30.1: Punho Sismico -- unico projetil do jogo, so do
     *  Batuta (e do Assombrado copiando o estilo dele). Nasce
     *  no fim do startup, na altura do peito/punho (250,
     *  igual a caixa do soco; agachado passa por baixo), com
     *  a velocidade do estilo; o forte e um pouco mais lento,
     *  bate 20 e derruba no acerto. Qualquer outro lutador
     *  chamando aqui nao solta nada. */
    private fun soltarProjetil(l: Lutador) {
        if (l.def.nome != "BATUTA") return
        val forte = l.projetilForte
        projeteis.add(Projetil(l.x + l.virado * 86f, 250f,
            l.virado * l.def.velEspecial *
                if (forte) 0.92f else 1f,
            if (l === j1) 0 else 1,
            if (forte) 20f else 14f,
            punhoSismico = true, forte = forte))
        tremer(if (forte) 7f else 5f, l.virado, 0.20f)
        faiscas(l.x + l.virado * 86f, CHAO - 250f - l.y,
            Color.rgb(249, 115, 22))
        somLutador(l, "especial", if (forte) 1f else 0.8f)
    }

    /** Golpe unico de cada personagem: segurar CIMA + ESPECIAL.
     *  TAUNT e so provocacao (pose/energia), nunca golpe.
     * Darkness teleporte pras garras, Batuta agarrão forte,
     * Nuscas giro que muda de lado, Piu esforco com quack,
     * Mushi contra-ataque de judo, Alex sumico pelas costas
     * (0.30.0).
     *  (0.9.25) A energia e cobrada no inicio e o efeito so sai
     *  no fim do startup: apanhar antes interrompe o golpe. */
    private fun golpeUnico(l: Lutador) {
        // So no chao (0.27.0, trava em atacar): nada de zerar o
        // pulo aqui. PIU passou a custar 20: curar + energia de
        // graca era loop infinito longe do oponente.
        val custo = when (l.def.nome) {
            "DARKNESS", "ALEX", "PIU", "NUSCAS" -> 20f
            "MUSHI" -> 25f
            else -> 0f // BATUTA: agarrão de risco, sem custo
        }
        if (l.energia < custo) {
            l.garraEtapa = 0; l.garraRotulo = ""
            if (ehMeuLutador(l)) somMenu("erro")
            return
        }
        l.energia -= custo
        l.ataque = 6; l.jaAcertou = false
        l.ataqueDur = when (l.def.nome) {
            "DARKNESS" -> 0.22f
            "BATUTA" -> 0.43f
            "NUSCAS" -> 0.36f
            "PIU" -> 0.8f
            "ALEX" -> 0.30f
            else -> 0.55f // MUSHI: postura de contra-ataque
        }
        l.golpeRotulo = when (l.def.nome) {
            "DARKNESS" -> "Teleporte Sombrio"
            "BATUTA" -> "Agarrão Forte"
            "NUSCAS" -> "Giro que Muda de Lado"
            "PIU" -> "Esforço do Piu"
            "ALEX" -> "Sumiço pelas Costas"
            else -> "Contra-Ataque de Judô"
        }
        l.ataqueT = l.ataqueDur
        val tempos = temposGolpe(l.def, 6, l.ataqueDur)
        l.ataqueStartup = tempos.startup
        l.ataqueAtivoT = tempos.ativo
        l.ataqueRecuperacao = tempos.recuperacao
        l.unicoPendente = true
    }

    /** Efeito do golpe unico, no fim do startup (fisica chama). */
    private fun efeitoGolpeUnico(l: Lutador) {
        val outro = if (l === j1) j2 else j1
        when (l.def.nome) {
            "DARKNESS" -> {
                faiscas(l.x, CHAO - 170f, Color.rgb(168, 85, 247))
                // Teleporte curto: surge atras do oponente
                l.x = (outro.x - outro.virado * 92f).coerceIn(50f, VW - 50f)
                l.virado = if (outro.x >= l.x) 1 else -1
                l.invulnT = 0.32f
                l.ataque = 3; l.jaAcertou = true
                // 0.29.0: surge atras ja com a garra armada --
                // SOCO logo em seguida sai o rasgo cruzado
                l.garraEtapa = 1; l.ataqueConectou = true
                l.garraRotulo = "Teleporte Sombrio" 
                faiscas(l.x, CHAO - 170f, Color.rgb(216, 180, 254))
                somLutador(l, "unico")
            }
            "BATUTA" -> {
                // Perto e no chao = agarrão (ignora defesa, como
                // command grab de KOF; 0.27.0 nao pega no ar nem
                // invulneravel/caido); senao ombrada avançando
                if (abs(outro.x - l.x) < 128f && outro.noChao() &&
                    outro.invulnT <= 0f && !outro.caido) {
                    l.jaAcertou = true
                    val hurtAlvo = caixaHurtMundo(outro)
                    aplicarDano(outro, l, 16f, 6,
                        (if (l.x < outro.x) hurtAlvo.left
                         else hurtAlvo.right) to
                            (hurtAlvo.top + hurtAlvo.height() * 0.38f),
                        ignorarDefesa = true)
                    outro.caido = true; outro.caidoT = 0f
                    outro.vx = -l.virado * 560f // projeta pra tras
                    tremer(9f, l.virado, 0.26f)
                } else {
                    l.vx = l.virado * 720f
                }
                somLutador(l, "unico")
            }
            "NUSCAS" -> { // giro que muda de lado (0.30.0)
                l.jaAcertou = true
                faiscas(l.x, CHAO - 170f, l.def.aura)
                if (abs(outro.x - l.x) < 320f && outro.noChao()) {
                    // Passa girando pro outro lado do oponente
                    l.x = (outro.x + l.virado * 96f)
                        .coerceIn(50f, VW - 50f)
                    l.virado = if (outro.x >= l.x) 1 else -1
                    l.invulnT = max(l.invulnT, 0.28f)
                } else {
                    l.vx = l.virado * 920f // giro avancando
                    l.invulnT = max(l.invulnT, 0.16f)
                }
                faiscas(l.x, CHAO - 170f, Color.rgb(187, 247, 208))
                somLutador(l, "unico")
            }
            "PIU" -> { // esforco atrapalhado: recupera um pouco
                // e solta o quack de pato (sem freestyle/beat)
                l.ataque = 4; l.jaAcertou = true
                l.dancaT = l.ataqueT
                l.energia = min(100f, l.energia + 10f) // custo 20: saldo -10
                l.vida = min(l.vidaMaxAtual(), l.vida + 4f)
                for (i in 0 until 10) particulas.add(floatArrayOf(
                    l.x + Random.nextFloat() * 90f - 45f, CHAO - 196f - Random.nextFloat() * 92f,
                    Random.nextFloat() * 60f - 30f, -90f, 0.7f, Color.rgb(56, 189, 248).toFloat()))
                somLutador(l, "pato")
            }
            "ALEX" -> { // sumico curto pelas costas (0.30.0)
                l.jaAcertou = true
                faiscas(l.x, CHAO - 150f, l.def.aura)
                l.x = (outro.x - outro.virado * 88f)
                    .coerceIn(50f, VW - 50f)
                l.virado = if (outro.x >= l.x) 1 else -1
                l.agachado = true // surge baixo, preciso
                l.invulnT = max(l.invulnT, 0.30f)
                l.costasT = 0.9f // proximo soco/chute +3
                l.ataqueT = min(l.ataqueT, 0.12f)
                faiscas(l.x, CHAO - 150f, Color.rgb(254, 215, 170))
                somLutador(l, "unico")
            }
            else -> { // MUSHI: contra-ataque de judo (0.30.0)
                l.jaAcertou = true
                // Postura: se apanhar corpo a corpo na janela,
                // projeta quem bateu (ver aplicarDano). Sem
                // escudo, sem overclock, sem raio.
                l.contraT = 0.55f
                faiscas(l.x, CHAO - 196f, l.def.aura)
                somLutador(l, "unico")
            }
        }
    }

    /** Golpes por comando direcional (0.9.18): FRENTE+ESPECIAL (tipo 7,
     *  avanco) e TRAS+ESPECIAL (tipo 8, recuo), 20 de energia cada.
     *  Frente = direcao do oponente (virado), tras = oposta. Sem
     *  energia: bip de erro e nao executa. TAUNT segue so provocacao. */
    private fun golpeDirecional(l: Lutador, tipo: Int) {
        if (l.energia < 20f) { if (ehMeuLutador(l)) somMenu("erro"); return }
        l.energia -= 20f
        l.ataque = tipo
        // Padrao: sem dano/alcance (recuos puros); acerto em fisica()
        l.golpeDano = 0f; l.golpeAlcance = 0f; l.golpeEmpurrao = 0f
        l.jaAcertou = true
        if (tipo == 7) {
            // Avanco rapido pra frente (vx decai em fisica())
            when (l.def.nome) {
                "DARKNESS" -> { // Avanco Rasgando (0.29.0): fechando
                    // a sequencia vira gancho que lanca (etapa 3)
                    l.ataqueDur = if (l.garraEtapa == 3) 0.33f
                        else 0.27f
                    l.impulsoGolpeVx = l.virado *
                        if (l.garraEtapa == 3) 900f else 1020f
                    l.golpeDano = l.garraDano
                    l.golpeAlcance = 104f
                    l.golpeEmpurrao = if (l.garraEtapa == 3)
                        560f else 380f
                }
                "BATUTA" -> { // Ombrada avancando, empurrao grande
                    l.ataqueDur = 0.38f; l.impulsoGolpeVx = l.virado * 820f
                    l.golpeDano = 14f; l.golpeAlcance = 100f; l.golpeEmpurrao = 720f
                    l.golpeRotulo = "Ombrada Avançando"
                }
                "NUSCAS" -> { // Giro avancando, troca de lado
                    l.ataqueDur = 0.28f; l.impulsoGolpeVx = l.virado * 1080f
                    l.golpeDano = 9f; l.golpeAlcance = 100f; l.golpeEmpurrao = 340f
                    l.golpeTrocaLado = true
                    l.golpeRotulo = "Giro Avançando"
                }
                "PIU" -> { // Chute rodado curto esforcado
                    l.ataqueDur = 0.30f; l.impulsoGolpeVx = l.virado * 1000f
                    l.golpeDano = 9f; l.golpeAlcance = 98f; l.golpeEmpurrao = 380f
                    l.golpeRotulo = "Chute Rodado Curto"
                }
                "ALEX" -> { // Avanco baixo rapido e preciso
                    l.ataqueDur = 0.24f; l.impulsoGolpeVx = l.virado * 1180f
                    l.golpeDano = 11f; l.golpeAlcance = 102f; l.golpeEmpurrao = 420f
                    l.golpeBaixo = true
                    l.golpeRotulo = "Avanço Baixo Rápido"
                }
                else -> { // MUSHI: avanco de agarrão que projeta
                    l.ataqueDur = 0.40f; l.impulsoGolpeVx = l.virado * 800f
                    l.golpeDano = 13f; l.golpeAlcance = 96f; l.golpeEmpurrao = 540f
                    l.golpeAgarrao = true; l.golpeDerruba = true
                    l.golpeRotulo = "Avanço de Agarrão"
                }
            }
            l.jaAcertou = false
        } else {
            // Recuo rapido pra tras, efeito proprio de cada um
            when (l.def.nome) {
                "DARKNESS" -> { // Rasgo de Recuo (0.29.0): recua
                    // rasgando cruzado na frente; quem encostar na
                    // garra cai. Invulnerabilidade mais curta que o
                    // Passo Sombrio antigo porque agora tem dano.
                    l.ataqueDur = 0.28f
                    l.impulsoGolpeVx = -l.virado * 940f
                    l.invulnT = max(l.invulnT, 0.18f)
                    l.golpeDano = l.garraDano
                    l.golpeAlcance = 96f; l.golpeEmpurrao = 520f
                    l.jaAcertou = false
                }
                "BATUTA" -> { // Recuo de guarda: empurra quem encosta
                    l.ataqueDur = 0.36f; l.impulsoGolpeVx = -l.virado * 600f
                    l.golpeDano = 6f; l.golpeAlcance = 130f; l.golpeEmpurrao = 680f
                    l.golpeRotulo = "Recuo de Guarda"
                    l.jaAcertou = false
                }
                "NUSCAS" -> { // Giro de recuo: sai girando, protegido
                    l.ataqueDur = 0.28f; l.impulsoGolpeVx = -l.virado * 960f
                    l.invulnT = max(l.invulnT, 0.18f)
                    l.golpeDano = 5f; l.golpeAlcance = 96f; l.golpeEmpurrao = 360f
                    l.golpeRotulo = "Giro de Recuo"
                    l.jaAcertou = false
                }
                "PIU" -> { // Recuo tropecando que empurra
                    l.ataqueDur = 0.34f; l.impulsoGolpeVx = -l.virado * 880f
                    l.golpeDano = 5f; l.golpeAlcance = 130f; l.golpeEmpurrao = 560f
                    l.golpeRotulo = "Recuo Tropeçando"
                    l.jaAcertou = false
                }
                "ALEX" -> { // Sumico curto pra tras, arma as costas
                    l.ataqueDur = 0.24f; l.impulsoGolpeVx = -l.virado * 980f
                    l.invulnT = max(l.invulnT, 0.28f)
                    l.costasT = max(l.costasT, 0.6f)
                    l.golpeRotulo = "Sumiço Curto"
                }
                else -> { // MUSHI: postura de contra-ataque recuando
                    l.ataqueDur = 0.42f; l.impulsoGolpeVx = -l.virado * 520f
                    l.contraT = 0.55f
                    l.golpeRotulo = "Postura de Contra-Ataque"
                }
            }
        }
        l.ataqueT = l.ataqueDur
        // Avanco/recuo so sai no fim do startup (0.9.25); a
        // invulnerabilidade/escudo/energia valem desde o inicio
        l.impulsoPendente = true
        val tempos = temposGolpe(l.def, tipo, l.ataqueDur)
        l.ataqueStartup = tempos.startup
        l.ataqueAtivoT = tempos.ativo
        l.ataqueRecuperacao = tempos.recuperacao
        faiscas(l.x, CHAO - 170f - l.y, l.def.aura)
        somLutador(l, if (tipo == 7) "especial" else "dash", 0.65f)
    }

    /** Alcance real corpo a corpo do golpe atual (0 = sem caixa de
     *  ataque). Usado pelo acerto em fisica() e pelos quadros de
     *  hitbox do treino, pra caixa desenhada ser a de verdade. */
    // ---------------- animacao MUGEN 0.15.0 ----------------
    // Quadro atual do lutador: clip + indice, deterministicamente
    // do estado (mesmo resultado no desenho, na colisao e no
    // treino). Loops andam em ticks de 60Hz no ritmo do lutador;
    // golpes seguem as fases reais (startup = antecipacao quadros
    // 0-1, ativo = golpe quadros 2-3 com hitbox, recuperacao =
    // quadro 4), com os ticks de cada quadro como peso desigual
    // dentro da fase. Recuar toca o clip de andar ao contrario.
    private fun ritmoAnim(l: Lutador): Float = when (l.def.nome) {
        "BATUTA" -> 0.72f; "NUSCAS" -> 1.32f; "PIU" -> 1.35f
        "ALEX" -> 1.38f; "MUSHI" -> 0.85f; else -> 1f
    }

    /** Indice do loop + fracao 0..1 DENTRO do quadro (0.28.0:
     *  a fracao alimenta os inbetweens visuais; o indice continua
     *  o mesmo de sempre pra colisao/treino). */
    private fun indiceLoopFrac(clip: ClipAnim, ritmo: Float):
            Pair<Int, Float> {
        val total = clip.ticksTotal
        var pos = (tempoGlobal * 60f * ritmo) % total
        if (pos < 0f) pos += total
        for ((i, q) in clip.quadros.withIndex()) {
            if (pos < q.ticks)
                return i to (pos / q.ticks).coerceIn(0f, 1f)
            pos -= q.ticks
        }
        return clip.quadros.lastIndex to 1f
    }

    /** Passada do ciclo completo (2 passos) em px do mundo,
     * proporcional a altura: andar ~205px/ciclo (Darkness a
     * 420px/s = ciclo de 0,50s, igual aos 30 ticks do clip;
     * Batuta lento/pesado demora mais, Piu rapidinho), correr
     * ~325px/ciclo (passada longa de voo). E ISTO que amarra a
     * velocidade ao ciclo: quem anda mais rapido (ou com
     * overclock, ou sem lag) gira o ciclo mais rapido na mesma
     * proporcao -- o pe plantado nao desliza. */
    private fun passadaCiclo(l: Lutador, correndo: Boolean): Float =
        (if (correndo) 325f else 205f) * l.def.alturaEscala

    /** Avanca a fase do passo pela distancia REAL [dx] (px,
     * sinal da tela). Recuar (dx contra o virado) anda pra tras
     * no ciclo, tocando o clip ao contrario sem truque de indice.
     * No contato (cada meio ciclo) solta poeira/som se pedido. */
    private fun avancarPasso(l: Lutador, dx: Float,
                             correndo: Boolean,
                             emitirContato: Boolean = false) {
        if (dx == 0f) return
        l.fasePasso += dx * l.virado / passadaCiclo(l, correndo)
        // Mantem a fase perto de 0 (precisao de float em luta longa)
        if (l.fasePasso > 64f || l.fasePasso < -64f) {
            val voltas = kotlin.math.floor(l.fasePasso)
            l.fasePasso -= voltas
            l.ultimoMeioPasso -= (voltas * 2).toInt()
        }
        val meio = kotlin.math.floor(l.fasePasso * 2f).toInt()
        if (meio != l.ultimoMeioPasso) {
            l.ultimoMeioPasso = meio
            if (emitirContato) {
                somLutador(l, "passo")
                poeiraChao(l.x - l.virado * 26f, 3,
                    0.75f * movimentoPers(l.def).poeira)
            }
        }
    }

    /** Quadro do clip de passo pela FASE (0..1 do ciclo), com os
     * ticks desiguais como peso -- nao pelo relogio. */
    private fun indicePassoFrac(clip: ClipAnim, fase: Float):
            Pair<Int, Float> {
        val total = clip.ticksTotal
        var pos = ((fase % 1f) + 1f) % 1f * total
        for ((i, q) in clip.quadros.withIndex()) {
            if (pos < q.ticks)
                return i to (pos / q.ticks).coerceIn(0f, 1f)
            pos -= q.ticks
        }
        return clip.quadros.lastIndex to 1f
    }

    /** Indice dentro de [inicio, fim) pelo progresso 0..1 da fase,
     *  com os ticks de cada quadro como peso (timing desigual). */
    private fun indiceFaseFrac(clip: ClipAnim, inicio: Int, fim: Int,
                               prog: Float): Pair<Int, Float> {
        val fatia = clip.quadros.subList(inicio, fim)
        val total = fatia.sumOf { it.ticks }.toFloat()
        var pos = prog.coerceIn(0f, 0.999f) * total
        for ((i, q) in fatia.withIndex()) {
            if (pos < q.ticks)
                return (inicio + i) to (pos / q.ticks).coerceIn(0f, 1f)
            pos -= q.ticks
        }
        return (fim - 1) to 1f
    }

    /** Quadro atual + fracao dentro dele (0.28.0). O par
     *  (clip, indice) e EXATAMENTE o de antes -- hitbox, hurtbox,
     *  pushbox e treino leem so ele; a fracao e so pro desenho
     *  interpolar as transformacoes entre quadros (inbetween). */
    private fun quadroAtualFrac(l: Lutador,
                                idleForcado: Boolean = false):
            Triple<ClipAnim, Int, Float> {
        val ritmo = ritmoAnim(l)
        if (idleForcado) {
            val (i, f) = indiceLoopFrac(CLIP_IDLE, ritmo)
            return Triple(CLIP_IDLE, i, f)
        }
        if (l.caido) {
            var pos = l.caidoT * 60f
            for ((i, q) in CLIP_CAIR.quadros.withIndex()) {
                if (pos < q.ticks)
                    return Triple(CLIP_CAIR, i,
                        (pos / q.ticks).coerceIn(0f, 1f))
                pos -= q.ticks
            }
            return Triple(CLIP_CAIR, CLIP_CAIR.quadros.lastIndex, 1f)
        }
        if (fase >= 2 && vencedorRound === l) {
            val (i, f) = indiceLoopFrac(CLIP_VITORIA, ritmo)
            return Triple(CLIP_VITORIA, i, f)
        }
        if (l.ataque in 1..8 && l.ataque != 4 && l.ataqueDur > 0f) {
            // Batuta/Mushi: especial/agarrão usa o clip de SOCO
            // (a pose especial do sprite tem redemoinho/raio
            // embutidos -- temas removidos na 0.30.0)
            val clip = when {
                l.ataque == 1 -> CLIP_SOCO
                l.ataque == 2 -> CLIP_CHUTE
                l.def.nome == "BATUTA" ||
                    l.def.nome == "MUSHI" -> CLIP_SOCO
                else -> CLIP_ESPECIAL
            }
            val dec = l.decorridoAtaque()
            val (i, f) = when {
                dec < l.ataqueStartup -> indiceFaseFrac(clip, 0, 2,
                    if (l.ataqueStartup > 0f) dec / l.ataqueStartup
                    else 1f)
                dec < l.ataqueStartup + l.ataqueAtivoT ->
                    indiceFaseFrac(clip, 2, 4,
                        (dec - l.ataqueStartup) /
                            max(0.001f, l.ataqueAtivoT))
                else -> 4 to ((dec - l.ataqueStartup -
                    l.ataqueAtivoT) /
                    max(0.001f, l.ataqueRecuperacao))
                    .coerceIn(0f, 1f) // recuperacao: volta pra guarda
            }
            return Triple(clip, i, f)
        }
        if (l.ataque == 4 && l.ataqueDur > 0f) {
            val (i, f) = indiceFaseFrac(CLIP_TAUNT, 0, 4,
                l.decorridoAtaque() / l.ataqueDur)
            return Triple(CLIP_TAUNT, i, f)
        }
        if (l.hitstun > 0f) {
            val prog = if (l.reacaoDur > 0f)
                1f - (l.reacaoT / l.reacaoDur).coerceIn(0f, 1f)
                else 0.5f
            val (i, f) = indiceFaseFrac(CLIP_APANHAR, 0, 4, prog)
            return Triple(CLIP_APANHAR, i, f)
        }
        if (l.levantarT > 0.02f) {
            val (i, f) = indiceFaseFrac(CLIP_LEVANTAR, 0, 5,
                1f - (l.levantarT / 0.42f).coerceIn(0f, 1f))
            return Triple(CLIP_LEVANTAR, i, f)
        }
        if (l.bloqueioT > 0f) {
            val (i, f) = indiceFaseFrac(CLIP_BLOQUEAR, 0, 3,
                1f - (l.bloqueioT / 0.16f).coerceIn(0f, 1f))
            return Triple(CLIP_BLOQUEAR, i, f)
        }
        if (l.defendendo) {
            val (i, f) = indiceLoopFrac(CLIP_BLOQUEAR, ritmo * 0.7f)
            return Triple(CLIP_BLOQUEAR, i, f)
        }
        if (l.puloPreT > 0f) {
            val (i, f) = indiceFaseFrac(CLIP_AGACHAR, 0, 2,
                1f - (l.puloPreT / movimentoPers(l.def).prePulo)
                    .coerceIn(0f, 1f))
            return Triple(CLIP_AGACHAR, i, f)
        }
        if (l.pousoT > 0.03f && !l.correndo && l.andando == 0)
            return Triple(CLIP_AGACHAR, 1, 0.5f)
        if (!l.noChao()) return Triple(CLIP_PULAR, when {
            l.vy > 420f -> 0; l.vy > 140f -> 1; l.vy < -420f -> 4
            l.vy < -140f -> 3; else -> 2
        }, 0f) // no ar quem suaviza e a inclinacao continua por vy
        if (l.agachado) {
            val (i, f) = indiceLoopFrac(CLIP_AGACHAR, ritmo * 0.6f)
            return Triple(CLIP_AGACHAR, i, f)
        }
        // Andar/correr pela FASE da distancia (0.23.0), nao pelo
        // relogio: recuar ja vem com fase decrescente da fisica.
        if (l.correndo || (l.dashT > 0f && l.dashDir == l.virado)) {
            val (i, f) = indicePassoFrac(CLIP_CORRER, l.fasePasso)
            return Triple(CLIP_CORRER, i, f)
        }
        if (l.andando != 0 || l.dashT > 0f) {
            val (i, f) = indicePassoFrac(CLIP_ANDAR, l.fasePasso)
            return Triple(CLIP_ANDAR, i, f)
        }
        val (i, f) = indiceLoopFrac(CLIP_IDLE, ritmo)
        return Triple(CLIP_IDLE, i, f)
    }

    private fun quadroAtual(l: Lutador,
                            idleForcado: Boolean = false):
            Pair<ClipAnim, Int> {
        val (clip, idx, _) = quadroAtualFrac(l, idleForcado)
        return clip to idx
    }

    /** Ease dos inbetweens (0.28.0): HOLD + transicao estilo
     *  KOF -- segura a pose desenhada no comeco do quadro (timing
     *  de arcade, pe plantado nao desliza) e transita suave no
     *  restante ate o proximo quadro. Idle respira sem hold. */
    private fun easeInbetween(clip: ClipAnim, frac: Float): Float {
        val hold = when (clip.nome) {
            "idle", "vitoria" -> 0f
            "andar", "correr" -> 0.30f
            "soco", "chute", "especial" -> 0.18f
            else -> 0.15f
        }
        val u = ((frac - hold) / (1f - hold)).coerceIn(0f, 1f)
        return u * u * (3f - 2f * u) // smoothstep
    }

    /** Caixa do quadro em coordenadas do mundo (tela virtual):
     *  eixo nos pes, espelhada pelo virado, escala do lutador. */
    private fun caixaMundo(l: Lutador, quadro: QuadroAnim,
                           caixa: CaixaAnim): RectF {
        val esc = l.def.alturaEscala
        val base = CHAO - l.y
        // dx do quadro no desenho e multiplicado por
        // FATOR_TAMANHO (deslocX em desenharSprite); a caixa usa
        // o MESMO fator pra acompanhar o sprite (0.25.0).
        val dxVisual = quadro.dx * FATOR_TAMANHO
        val xa = l.x + l.virado * (dxVisual + caixa.x * esc)
        val xb = l.x + l.virado * (dxVisual + (caixa.x + caixa.w) * esc)
        return RectF(min(xa, xb), base - (caixa.y + caixa.h) * esc,
            max(xa, xb), base - caixa.y * esc)
    }

    /** Pushbox verde atual (corpo que empurra; 0.25.0). */
    private fun caixaPushMundo(l: Lutador): RectF {
        val esc = l.def.alturaEscala
        val base = CHAO - l.y
        val meia = PUSH_CORPO.w / 2f * esc * larguraCorpo(l)
        return RectF(l.x - meia,
            base - (PUSH_CORPO.y + PUSH_CORPO.h) * esc,
            l.x + meia, base - PUSH_CORPO.y * esc)
    }

    /** Empurrao entre corpos pela PUSHBOX (0.25.0): se as
     *  pushboxes se sobrepoem (horizontal E vertical -- pular
     *  alto por cima continua possivel), separa metade/metade;
     *  quem esta encostado na parede empurra o outro inteiro.
     *  Ninguem atravessa ninguem no chao. */
    private fun resolverPushbox() {
        val a = caixaPushMundo(j1); val b = caixaPushMundo(j2)
        if (!caixasColidem(a, b)) return
        val sobre = min(a.right, b.right) - max(a.left, b.left)
        if (sobre <= 0f) return
        val dir = if (j2.x >= j1.x) 1f else -1f
        val metade = sobre / 2f + 0.5f
        val j1Parede = (dir > 0 && j1.x <= 52f) ||
            (dir < 0 && j1.x >= VW - 52f)
        val j2Parede = (dir > 0 && j2.x >= VW - 52f) ||
            (dir < 0 && j2.x <= 52f)
        when {
            j1Parede && !j2Parede -> j2.x += dir * (sobre + 1f)
            j2Parede && !j1Parede -> j1.x -= dir * (sobre + 1f)
            else -> { j1.x -= dir * metade; j2.x += dir * metade }
        }
    }

    /** Largura do corpo desenhado (0.30.3): TODOS na proporcao
     *  do Darkness, entao hurtbox e pushbox tem a mesma largura
     *  pra turma toda -- a do Darkness magrinho (0.88). */
    private fun larguraCorpo(l: Lutador): Float = 0.88f

    /** Comprimento do membro (0.30.3): mesma proporcao pra
     *  todos, alcance igual -- a frente da hitbox fica na
     *  ponta do membro desenhado, sem braco gigante de ninguem.
     *  O estilo de cada um segue no frame data/dano/movimento. */
    private fun alcanceMembro(l: Lutador): Float = 1.0f

    /** Hurtbox azul atual (corpo que apanha), do quadro do clip. */
    private fun caixaHurtMundo(l: Lutador): RectF {
        val (clip, idx) = quadroAtual(l)
        val quadro = clip.quadros[idx]
        val h = quadro.hurt
        val f = larguraCorpo(l)
        val centro = h.x + h.w / 2f
        return caixaMundo(l, quadro, CaixaAnim(
            centro - h.w * f / 2f, h.y, h.w * f, h.h))
    }

    /** Hitbox vermelha atual, ou null fora do quadro ativo.
     *  0.25.0: a caixa e a do MEMBRO desenhado (punho/pe/mao),
     *  sem calibragem por alcance generico -- a frente dela e a
     *  ponta do membro na pose. Golpe direcional/SOCAO usa a
     *  mesma caixa do especial, esticada so ate o alcance
     *  proprio do golpe (avanco com o corpo). */
    private fun caixaHitMundo(l: Lutador): RectF? {
        if (alcanceCorpoACorpo(l) <= 0f) return null
        val (clip, idx) = quadroAtual(l)
        val quadro = clip.quadros[idx]
        val hit = quadro.hit ?: return null
        // especial corpo a corpo (Punho Sismico tem alcance 0:
        // sem hitbox no corpo, so a caixa do projetil)
        val direcional = l.ataque == 7 || l.ataque == 8 ||
            l.ataque == 3 || l.ataque == 5
        if (!direcional) {
            val f = alcanceMembro(l)
            // 0.27.0: golpe baixo mira as pernas de verdade
            // (soco baixo na altura do joelho, rasteira no pe)
            // 0.29.0: caixa das GARRAS acompanha a mao e a
            // direcao do rasgo desenhado -- descendente cobre
            // do alto ao meio, cruzado varre o peito/rosto,
            // gancho sobe varrendo do baixo ao alto. A frente
            // da caixa e a ponta das garras da trilha.
            val caixaBaixa = when {
                l.def.nome == "DARKNESS" && l.golpeBaixo &&
                    l.ataque == 1 ->
                    CaixaAnim(30f, 84f, 92f, 76f)
                l.def.nome == "DARKNESS" && l.golpeBaixo &&
                    l.ataque == 2 ->
                    CaixaAnim(28f, 12f, 98f, 68f)
                l.def.nome == "DARKNESS" && l.ataque == 1 &&
                    l.garraEtapa == 2 ->
                    CaixaAnim(30f, 208f, 96f, 74f)
                l.def.nome == "DARKNESS" && l.ataque == 1 ->
                    CaixaAnim(30f, 186f, 92f, 92f)
                l.def.nome == "DARKNESS" && l.ataque == 2 &&
                    l.garraEtapa == 3 ->
                    CaixaAnim(26f, 146f, 88f, 154f)
                l.def.nome == "DARKNESS" && l.ataque == 2 ->
                    CaixaAnim(28f, 178f, 94f, 96f)
                l.golpeBaixo && l.ataque == 1 ->
                    CaixaAnim(hit.x * f, 92f, hit.w * f, 72f)
                l.golpeBaixo && l.ataque == 2 ->
                    CaixaAnim(hit.x * f, 16f, (hit.w + 12f) * f, 64f)
                else -> CaixaAnim(hit.x * f, hit.y, hit.w * f, hit.h)
            }
            return caixaMundo(l, quadro, caixaBaixa)
        }
        val esc = l.def.alturaEscala
        val frenteAlvo = (l.golpeAlcance + 40f) / esc
        val largura = (frenteAlvo - hit.x).coerceIn(hit.w * 0.6f,
            hit.w * 1.5f)
        // Gancho das garras (etapa 3) varre de baixo pra cima:
        // caixa alta na mao que sobe; rasgo de recuo cobre o
        // peito na frente enquanto ele recua
        val caixaDir = when {
            l.def.nome == "DARKNESS" && l.garraEtapa == 3 ->
                CaixaAnim(hit.x, 150f, largura, 150f)
            l.def.nome == "DARKNESS" ->
                CaixaAnim(hit.x, 182f, largura, 96f)
            // Alex avanca BAIXO: caixa nas pernas/cintura
            l.def.nome == "ALEX" ->
                CaixaAnim(hit.x, 78f, largura, 92f)
            // Nuscas/Piu rodados: caixa varre alto e baixo
            l.def.nome == "NUSCAS" || l.def.nome == "PIU" ->
                CaixaAnim(hit.x, 116f, largura, 158f)
            // Mushi agarrão: caixa no tronco, alcance curto
            l.def.nome == "MUSHI" ->
                CaixaAnim(hit.x, 138f, largura, 138f)
            // Batuta ombro/soco pesado: caixa no peito/ombro
            l.def.nome == "BATUTA" ->
                CaixaAnim(hit.x, 168f, largura, 112f)
            else -> CaixaAnim(hit.x, hit.y, largura, hit.h)
        }
        return caixaMundo(l, quadro, caixaDir)
    }

    private fun caixasColidem(a: RectF, b: RectF): Boolean =
        a.left < b.right && a.right > b.left &&
            a.top < b.bottom && a.bottom > b.top

    /** Frente real da hitbox (px do eixo ate a ponta do
     *  membro); a CPU usa pra decidir distancia. */
    private fun alcanceCorpoACorpo(l: Lutador): Float = when {
        // Ponta das garras um pouco alem do punho (0.29.0)
        l.ataque == 1 && l.def.nome == "DARKNESS" ->
            126f * l.def.alturaEscala + 22f
        l.ataque == 2 && l.def.nome == "DARKNESS" ->
            122f * l.def.alturaEscala + 18f
        l.ataque == 1 -> 114f * l.def.alturaEscala + 22f
        l.ataque == 2 -> 116f * l.def.alturaEscala + 18f
        l.ataque == 6 && l.def.nome == "BATUTA" -> 128f
        l.ataque == 7 || l.ataque == 8 ||
            l.ataque == 3 || l.ataque == 5 -> l.golpeAlcance
        else -> 0f
    }

    /** Frame ativo (0.15.0): janela ativa do golpe E quadro do
     *  clip com hitbox (quadros 2-3). Antes do startup e na
     *  recuperacao nao acerta; o acerto em si e caixa x caixa. */
    private fun ataqueAtivo(l: Lutador): Boolean {
        if (alcanceCorpoACorpo(l) <= 0f || l.jaAcertou) return false
        val decorrido = l.decorridoAtaque()
        if (decorrido < l.ataqueStartup ||
            decorrido >= l.ataqueStartup + l.ataqueAtivoT) return false
        return caixaHitMundo(l) != null
    }

    /**
     * Cancelamento estilo KOF (0.25.0): SO no HIT de verdade.
     * Golpe defendido (block) nao cancela e golpe no vazio
     * (whiff) nao cancela -- fica a recuperacao inteira, punivel
     * igual KOF. Soco que acertou cancela em soco/chute/
     * especial/forte/unico/direcional; chute que acertou, em
     * especial/forte/direcional. A janela abre no fim do
     * startup e fecha no meio da recuperacao.
     */
    private fun podeCancelar(l: Lutador, proximoTipo: Int): Boolean {
        if (!l.ataqueConectou) return false // so hit, nao block/whiff
        if (proximoTipo !in 1..8 || proximoTipo == 4) return false
        val decorrido = l.decorridoAtaque()
        if (decorrido < l.ataqueStartup) return false
        if (decorrido > l.ataqueStartup + l.ataqueAtivoT +
            l.ataqueRecuperacao * 0.55f) return false
        // GARRAS (0.29.0): a sequencia continua rasgo a rasgo --
        // 1o rasgo cancela em tudo (cruzado/gancho/rekka),
        // cruzado fecha no gancho ou na rekka, rekka avanca
        // etapa a etapa ate o 3o (que nao cancela: recuperacao
        // punivel), avanco rasgando entra na sequencia e o
        // teleporte (ataque 3 armado) sai direto no cruzado.
        if (l.def.nome == "DARKNESS" && l.garraEtapa > 0) {
            return when {
                l.ataque == 1 && l.garraEtapa == 1 -> true
                l.ataque == 1 -> proximoTipo in listOf(2, 3, 5, 7)
                l.ataque == 2 && l.garraEtapa == 1 -> true
                l.ataque == 2 -> proximoTipo in listOf(3, 5, 7)
                (l.ataque == 3 || l.ataque == 5) &&
                    l.garraEtapa in 1..2 ->
                    proximoTipo == l.ataque ||
                        proximoTipo in listOf(1, 2, 7)
                l.ataque == 7 && l.garraEtapa in 1..2 ->
                    proximoTipo in listOf(1, 2, 3, 5)
                else -> false
            }
        }
        // Especial/avanco que pegou cancela em normal/direcional
        // (giro do Nuscas, rodado do Piu, avanco do Alex);
        // agarrão que projeta/derruba nao cancela (0.30.0)
        if ((l.ataque == 3 || l.ataque == 5 || l.ataque == 7) &&
            !l.golpeAgarrao)
            return proximoTipo in listOf(1, 2, 7, 8)
        if (l.ataque != 1 && l.ataque != 2) return false
        return if (l.ataque == 1) true
            else proximoTipo in listOf(3, 5, 6, 7, 8)
    }

    /**
     * Comeca o pulo estilo KOF (0.9.24): agachamento/impulso
     * inicial rapidinho (pre-pulo squash de 0,055s, ainda no chao
     * deslizando com o momento) e so depois sai do chao com o
     * impulso guardado. Vale igual pro jogador e pra CPU, com o
     * mesmo momento de corrida/dash de antes.
     */
    private fun iniciarPulo(l: Lutador, vy: Float, vx: Float,
                            corrida: Boolean, cortado: Boolean) {
        if (l.puloPreT > 0f || !l.noChao()) return
        l.puloPreT = movimentoPers(l.def).prePulo
        // Impulso um pouco maior compensa a gravidade de subida
        // mais forte: apice parecido, sem flutuar (ver fisica)
        l.puloPreVy = vy * 1.07f
        l.puloPreVx = vx
        l.puloCorrida = corrida
        l.puloCortado = cortado
        l.ataqueAereoFeito = false // um golpe aereo por pulo
        l.dashT = 0f; l.correndo = false
        l.pousoT = 0f; l.levantarT = 0f; l.pousoRecuperacao = 0f
    }

    // Poeira nos pes: nuvem baixa que abre pros lados e some
    private fun poeiraChao(x: Float, quantidade: Int, forca: Float) {
        for (i in 0 until quantidade) {
            val lado = if (i % 2 == 0) 1f else -1f
            efeitos.add(Efeito(
                x + lado * (8f + Random.nextFloat() * 26f) * forca,
                CHAO - 2f - Random.nextFloat() * 7f,
                lado * (55f + Random.nextFloat() * 120f) * forca,
                -14f - Random.nextFloat() * 34f * forca,
                0.30f + Random.nextFloat() * 0.22f, 0.5f,
                Color.rgb(203, 190, 220),
                (10f + Random.nextFloat() * 13f) * forca, 0))
        }
        if (efeitos.size > 140) efeitos.subList(0, efeitos.size - 140).clear()
    }

    /** Shake proporcional (0.23.0): amplitude/duracao pelo dano,
     * oscilacao deterministica no desenho (sem Random por frame,
     * que tremia pra qualquer lado e ate nos menus). */
    private fun tremer(amplitude: Float, dir: Int, duracao: Float) {
        if (amplitude >= tremor || tremorT <= 0f) {
            tremor = amplitude; tremorDir = if (dir < 0) -1 else 1
            tremorDur = duracao; tremorT = duracao
        }
    }

    /** Ponto EXATO do contato: centro da sobreposicao entre a
     * hitbox do atacante e a hurtbox do alvo. Sem hitbox (lag do
     * Nuscas, agarrao), a borda da hurtbox virada pro atacante na
     * altura do peito. E aqui que faisca/anel/estrela nascem. */
    private fun pontoContato(atacante: Lutador, alvo: Lutador):
            Pair<Float, Float> {
        val hurt = caixaHurtMundo(alvo)
        val hit = caixaHitMundo(atacante)
        if (hit != null && caixasColidem(hit, hurt)) {
            val x0 = max(hit.left, hurt.left)
            val x1 = min(hit.right, hurt.right)
            val y0 = max(hit.top, hurt.top)
            val y1 = min(hit.bottom, hurt.bottom)
            return (x0 + x1) / 2f to (y0 + y1) / 2f
        }
        val bordaX = if (atacante.x < alvo.x) hurt.left else hurt.right
        return bordaX to (hurt.top + hurt.bottom) / 2f
    }

    /**
     * Impacto arcade profissional (0.25.0), sem sol/alvo de
     * desenho infantil: nucleo branco pequeno ALONGADO na
     * direcao do golpe (tipo 5, lente com lascas), lascas
     * triangulares voando em cone assimetrico com gravidade
     * (tipo 4), anel de choque FINO expandindo e apagando
     * (tipo 1) e speedlines curtas afiladas (tipo 2). Tudo
     * nasce EXATAMENTE em (x,y) = centro da sobreposicao
     * hitbox x hurtbox; quem chama so chama se encostou.
     */
    private fun impactoEfeitos(x: Float, y: Float, dir: Int, cor: Int,
                               forca: Float) {
        // Nucleo alongado + lascas do burst (desenho tipo 5)
        efeitos.add(Efeito(x, y, dir * 1f, 0f, 0.13f, 0.13f, cor,
            20f * forca, 5))
        // Anel de choque fino (expande rapido, apaga fino)
        efeitos.add(Efeito(x, y, dir * 1f, 0f, 0.20f, 0.20f, cor,
            9f * forca, 1))
        // Lascas/fragmentos triangulares: cone assimetrico na
        // direcao do golpe, velocidades e tamanhos variados,
        // gravidade puxa pra baixo (atualizarParticulas tipo 4)
        val nLascas = (8 + forca * 7).toInt().coerceIn(8, 18)
        for (i in 0 until nLascas) {
            val ang = (Random.nextFloat() - 0.42f) * 1.65f
            val v = (260f + Random.nextFloat() * 480f) * forca
            efeitos.add(Efeito(x, y, dir * kotlin.math.cos(ang) * v,
                kotlin.math.sin(ang) * v - 90f,
                0.16f + Random.nextFloat() * 0.20f, 0.36f,
                if (i % 4 == 0) Color.WHITE else cor,
                (3.2f + Random.nextFloat() * 4.6f) * forca, 4))
        }
        // Speedlines curtas atravessando o contato no sentido
        // do golpe (nascem atras, riscam pra frente e somem)
        val nLinhas = (3 + forca * 4).toInt().coerceIn(3, 9)
        for (i in 0 until nLinhas) {
            efeitos.add(Efeito(x - dir * (14f + Random.nextFloat() * 30f),
                y + (Random.nextFloat() - 0.5f) * 64f * forca,
                dir * (640f + Random.nextFloat() * 420f) * forca, 0f,
                0.11f, 0.11f, Color.WHITE, 2.6f, 2))
        }
        if (efeitos.size > 180)
            efeitos.subList(0, efeitos.size - 180).clear()
    }

    /** Giro do Nuscas (0.30.0): acertou, ele passa pro outro
     *  lado do oponente ja virado pra ele, protegido por
     *  instantes -- muda de lado igual ao estilo giratorio. */
    private fun trocarDeLado(l: Lutador, outro: Lutador) {
        val dirAntes = l.virado
        l.x = (outro.x + dirAntes * 98f).coerceIn(50f, VW - 50f)
        l.virado = if (outro.x >= l.x) 1 else -1
        l.invulnT = max(l.invulnT, 0.18f)
        faiscas(l.x, CHAO - 170f - l.y, l.def.aura)
    }

    private fun fisica(l: Lutador, outro: Lutador, dt: Float) {
        // Inicio do dash (jogador, CPU ou amigo no host): whoosh
        // no timbre do lutador, oponente mais baixo (0.9.29)
        if (l.dashT > 0f && l.somDashAnterior <= 0f)
            somLutador(l, "dash")
        l.somDashAnterior = l.dashT
        if (l.hitstun > 0f) l.hitstun -= dt
        if (l.blockstun > 0f) l.blockstun -= dt
        if (l.flashImpactoT > 0f) l.flashImpactoT -= dt
        if (l.pousoRecuperacao > 0f) l.pousoRecuperacao -= dt
        // Timers so de animacao (0.9.24)
        if (l.impulsoT > 0f) l.impulsoT -= dt
        if (l.pousoT > 0f) l.pousoT -= dt
        if (l.reacaoT > 0f) l.reacaoT -= dt
        if (l.bloqueioT > 0f) l.bloqueioT -= dt
        if (l.recuoT > 0f) l.recuoT -= dt
        if (l.levantarT > 0f) l.levantarT -= dt
        if (l.caido) {
            l.caidoT += dt
            // 0.27.0: derrubado (rasteira/golpe pesado no ar)
            // levanta sozinho com invulnerabilidade curta de
            // wakeup; K.O. de verdade (vida 0) nao levanta
            if (fase == 1 && l.vida > 0f && l.noChao() &&
                l.caidoT > 0.85f) {
                l.caido = false; l.caidoT = 0f
                l.levantarT = 0.42f; l.hitstun = 0f
                l.invulnT = max(l.invulnT, 0.35f)
                l.ataqueAereoFeito = false
            }
        }
        // Agachar/defender/pre-pulo/pouso/levantar com transicao
        // suave (0 em pe, 1 agachado), sem trocar de pose seco
        val alvoAgach = if (l.noChao() && (l.agachado || l.defendendo ||
            (l.golpeBaixo && l.ataque in 1..2) ||
            l.puloPreT > 0f || l.pousoT > 0.03f || l.levantarT > 0.16f)) 1f else 0f
        l.agachamento += (alvoAgach - l.agachamento) *
            min(1f, dt * 16f)
        if (l.piscar > 0f) l.piscar -= dt
        // lag/escudo/overclock removidos (0.30.0): so decrementa
        // campo de protocolo antigo, sem efeito nenhum
        if (l.lagT > 0f) l.lagT -= dt
        if (l.invulnT > 0f) l.invulnT -= dt
        if (l.dancaT > 0f) l.dancaT -= dt
        if (l.escudoT > 0f) l.escudoT -= dt
        if (l.overclockT > 0f) l.overclockT -= dt
        if (l.contraT > 0f) l.contraT -= dt
        if (l.costasT > 0f) l.costasT -= dt
        if (l.ataque > 0) {
            l.ataqueT -= dt
            // Fim do startup (0.9.25): projetil nasce, avanco/
            // recuo sai e o efeito do golpe unico acontece
            if (l.decorridoAtaque() >= l.ataqueStartup) {
                if (l.projetilPendente) {
                    l.projetilPendente = false; soltarProjetil(l)
                }
                if (l.impulsoPendente) {
                    l.impulsoPendente = false
                    l.vx = l.impulsoGolpeVx
                    if (l.impulsoGolpeVy != 0f) {
                        l.vy = l.impulsoGolpeVy; l.y = max(l.y, 1f)
                    }
                }
                if (l.unicoPendente) {
                    l.unicoPendente = false; efeitoGolpeUnico(l)
                }
            }
            // Acerto corpo a corpo so na janela ativa
            if (l.ataque == 6 && l.def.nome == "BATUTA" &&
                ataqueAtivo(l) &&
                caixaHitMundo(l)?.let { caixasColidem(it,
                    caixaHurtMundo(outro)) } == true) {
                // Ombrada do Batuta quando nao alcanca o agarrão
                l.jaAcertou = true
                aplicarDano(outro, l, 13f, 6)
                outro.vx = l.virado * max(abs(outro.vx), 620f)
                tremer(8f, l.virado, 0.24f)
            }
            // Acerto do golpe direcional (7 avanco / 8 recuo com
            // empurrao) e do SOCAO do Alex: so na janela ativa,
            // depois do startup e antes da recuperacao (0.9.25)
            if ((l.ataque == 7 || l.ataque == 8 ||
                    l.ataque == 3 || l.ataque == 5) &&
                ataqueAtivo(l) && l.golpeAlcance > 0f) {
                if (caixaHitMundo(l)?.let { caixasColidem(it,
                        caixaHurtMundo(outro)) } == true) {
                    l.jaAcertou = true
                    if (outro.invulnT <= 0f && !outro.caido) {
                        if (l.golpeDano > 0f) {
                            aplicarDano(outro, l, l.golpeDano,
                                l.ataque)
                        } else {
                            // Empurrao puro: conecta e trava
                            // defendendo por instantes
                            l.ataqueConectou = true
                            outro.blockstun =
                                max(outro.blockstun, 0.12f)
                        }
                        if (l.golpeEmpurrao > 0f && !l.golpeAgarrao)
                            outro.vx = l.virado *
                                max(abs(outro.vx), l.golpeEmpurrao)
                        // Giro do Nuscas: acertou, TROCA DE LADO
                        if (l.golpeTrocaLado && l.ataqueConectou)
                            trocarDeLado(l, outro)
                        if (l.def.nome == "BATUTA") tremer(8f, l.virado, 0.24f)
                        if (l.def.nome == "ALEX") tremer(7f, l.virado, 0.22f)
                    }
                }
            }
            if ((l.ataque == 1 || l.ataque == 2) && ataqueAtivo(l)) {
                // Acerto caixa x caixa (0.15.0): hitbox vermelha
                // do quadro de golpe contra hurtbox azul do quadro
                // atual do oponente (agachado/pulando muda a caixa)
                if (caixaHitMundo(l)?.let { caixasColidem(it,
                        caixaHurtMundo(outro)) } == true) {
                    l.jaAcertou = true
                    // Garras: dano proprio de cada rasgo (0.29.0);
                    // golpeDano aqui e o bonus pelas costas (Alex)
                    val danoNormal = if (l.def.nome == "DARKNESS" &&
                        l.garraDano > 0f) l.garraDano
                        else (if (l.ataque == 1) l.def.danoSoco
                        else l.def.danoChute) + l.golpeDano
                    aplicarDano(outro, l, danoNormal, l.ataque)
                    if (l.golpeTrocaLado && l.ataqueConectou)
                        trocarDeLado(l, outro)
                }
            }
            if (l.ataqueT <= 0f) {
                l.ataque = 0; l.golpeBaixo = false
                l.golpeRotulo = ""; l.golpeAgarrao = false
                l.golpeDerruba = false; l.golpeLanca = false
                l.golpeTrocaLado = false
                // Sequencia de garras so vive dentro da janela
                // de cancelamento: acabou o golpe, recomeca do 1o
                l.garraEtapa = 0; l.garraDano = 0f
                l.garraLanca = false; l.garraDerruba = false
                l.garraRotulo = ""
            }
        }
        // Movimento horizontal estilo KOF: dash (toque duplo) e o
        // mais rapido, corrida (segurar pra frente) vem depois, andar
        // e o passo normal, cada um na velocidade do seu estilo
        if (!l.noChao() || l.ocupado() || l.dashT > 0f)
            l.corridaVel = 0f
        val vel = l.def.velocidade // sem lag/overclock (0.30.0)
        if (l.dashT > 0f) l.dashT -= dt
        // Fantasma do rastro da corrida/dash estilo KOF/Iori:
        // copia translucida da pose a cada 0,045s (0.9.24)
        if (l.noChao() && !l.caido && !l.assombrado &&
            (l.correndo || l.dashT > 0f)) {
            l.rastroT -= dt
            if (l.rastroT <= 0f) {
                l.rastroT = 0.045f
                rastros.add(Rastro(l.x, CHAO, l.virado,
                    if (l.dashT > 0f && !l.correndo) "andar" else "andar",
                    l.def, l.skin, 0.20f, 0.20f))
                if (rastros.size > 24) rastros.removeAt(0)
            }
        }
        if (l.puloPreT > 0f) {
            // Pre-pulo: agachado deslizando com parte do momento
            // (corrida nao para seco), depois impulsiona pra cima
            l.puloPreT -= dt
            l.x += l.puloPreVx * 0.55f * dt
            l.vx = 0f
            if (l.puloPreT <= 0f && !l.caido && l.hitstun <= 0f) {
                l.y = 1f; l.vy = l.puloPreVy; l.vx = l.puloPreVx
                l.impulsoT = 0.09f
                somLutador(l, "pulo")
                poeiraChao(l.x, if (l.puloCorrida) 8 else 5, 0.9f)
                efeitos.add(Efeito(l.x, CHAO + 2f, 0f, 0f, 0.26f, 0.26f,
                    Color.rgb(203, 190, 220), 18f, 3))
            } else if (l.puloPreT <= 0f) {
                l.puloCorrida = false
            }
        } else if (l.noChao() && !l.ocupado() && l.dashT > 0f) {
            val velDash = vel * if (l.dashDir == l.virado) 3.0f else 2.65f
            val dxDash = l.dashDir * velDash * dt
            l.x += dxDash
            avancarPasso(l, dxDash, correndo = true)
            l.vx = 0f
            // Linhas de velocidade do dash
            if (Random.nextFloat() < 0.8f) efeitos.add(Efeito(
                l.x - l.dashDir * 40f, CHAO - 40f - Random.nextFloat() * 170f,
                -l.dashDir * 60f, 0f, 0.14f, 0.14f, l.def.aura, 3f, 2))
        } else if (l.noChao() && !l.ocupado()) {
            val correndoAgora = l.correndo && l.andando == l.virado
            // Corrida com ACELERACAO (0.25.0): sai do passo e
            // embala ate a velocidade cheia em ~0,18s; soltar ou
            // virar freia rapido. Andar continua direto (KOF).
            val velAlvo = if (correndoAgora)
                vel * estiloMecanica(l.def).corridaMult else vel
            val taxa = if (velAlvo > l.corridaVel) 3200f else 5200f
            l.corridaVel = when {
                l.corridaVel < velAlvo ->
                    min(velAlvo, l.corridaVel + taxa * dt)
                l.corridaVel > velAlvo ->
                    max(velAlvo, l.corridaVel - taxa * dt)
                else -> velAlvo
            }
            val dxPasso = l.andando * l.corridaVel * dt
            l.x += dxPasso
            // Fase pela distancia; poeira/som so no contato do
            // ciclo (meio ciclo), no pe que acabou de plantar
            avancarPasso(l, dxPasso, correndoAgora,
                emitirContato = correndoAgora)
            l.vx = 0f
            if (l.correndo) {
                if (Random.nextFloat() < 0.55f) efeitos.add(Efeito(
                    l.x - l.virado * 44f, CHAO - 52f - Random.nextFloat() * 157f,
                    -l.virado * 50f, 0f, 0.13f, 0.13f, l.def.aura, 2.6f, 2))
            }
        } else if (!l.noChao()) {
            // No ar manda o momento do pulo (dash/corrida = pulo
            // longo), com so um ajuste fino de direcao; pulo de
            // corrida perde bem menos velocidade no ar (0.9.23)
            val ajuste = if (l.puloCorrida) 0.16f else 0.34f
            l.x += (l.vx + l.andando * vel * ajuste) * dt
            l.vx *= max(0f, 1f - dt * if (l.puloCorrida) 0.12f else 0.35f)
        } else {
            l.x += l.vx * dt
            // Recuo suave (0.9.24): soco desliza macio, chute e
            // poder saem mais rapido e freiam progressivo, com
            // distancia total parecida com a de antes. Avanco do
            // Alex (Dash Punch/cabecada) desliza mais longe.
            val decaimento = when {
                l.def.nome == "ALEX" && (l.ataque == 3 || l.ataque == 5 ||
                    l.ataque == 6 || l.ataque == 7) -> 4.5f
                // Avanco rasgando das garras desliza ate a mao
                // alcancar; recuo rasgando freia um pouco antes
                l.def.nome == "DARKNESS" &&
                    (l.ataque == 3 || l.ataque == 5 ||
                        l.ataque == 7) -> 5.5f
                l.def.nome == "DARKNESS" && l.ataque == 8 -> 6.5f
                l.hitstun > 0f && l.reacaoTipo == 1 -> 7.7f
                l.hitstun > 0f && l.reacaoTipo == 2 -> 11f
                l.hitstun > 0f && (l.reacaoTipo == 3 || l.reacaoTipo == 5) -> 10f
                l.bloqueioT > 0f -> 8.5f
                else -> 9.5f
            }
            l.vx *= max(0f, 1f - dt * decaimento)
        }
        // Gravidade assimetrica estilo KOF (0.25.0): subida
        // rapida (1,18x), apice BREVE (1,30x -- nao flutua no
        // topo) e queda bem mais rapida (1,65x). Hop e pulo
        // alto leem secos, sem sensacao de lua.
        if (l.y > 0f || l.vy > 0f) {
            val grav = l.def.gravidade * when {
                l.vy > 140f -> 1.18f
                l.vy < -140f -> 1.65f
                else -> 1.30f
            }
            val vyAntes = l.vy
            l.y += l.vy * dt
            l.vy -= grav * dt
            if (l.y <= 0f) {
                l.y = 0f; l.vy = 0f; l.vx = 0f
                // 0.27.0: pouso cancela o golpe aereo (a
                // recuperacao e a do pouso, nao a do golpe)
                if (l.ataqueAereoFeito && l.ataque in 1..2) {
                    l.ataque = 0; l.golpeBaixo = false
                }
                l.ataqueAereoFeito = false
                val eraHop = l.puloCortado
                l.puloCortado = false
                // Pouso com compressao breve + poeira, na forca
                // da queda; pousando correndo a compressao e mais
                // curta pra nao travar a corrida (0.9.24)
                val retomaCorrida = l.puloCorrida &&
                    l.andando == l.virado && !l.ocupado()
                l.pousoForca = (-vyAntes / (l.def.puloVy * 1.15f))
                    .coerceIn(0.35f, 1.15f)
                somLutador(l, "pouso", l.pousoForca)
                l.pousoT = if (retomaCorrida) 0.07f
                    else 0.10f + l.pousoForca * 0.07f
                poeiraChao(l.x, (5 + l.pousoForca * 7).toInt(),
                    (0.7f + l.pousoForca * 0.5f) * movimentoPers(l.def).poeira)
                efeitos.add(Efeito(l.x, CHAO + 2f, 0f, 0f, 0.30f, 0.30f,
                    Color.rgb(203, 190, 220), 16f + l.pousoForca * 14f, 3))
                // Pousou segurando pra frente depois de pulo de
                // corrida/dash: retoma a corrida (0.9.23) depois
                // da recuperacao curta do pouso (0.9.25): hop
                // recupera mais rapido que pulo alto, pouso de
                // corrida e o mais curto, Batuta pesado demora
                // mais e Piu quase nao para. Toque no pouso fica
                // no buffer e sai assim que libera.
                val estiloPouso = estiloMecanica(l.def)
                l.pousoRecuperacao = when {
                    retomaCorrida -> estiloPouso.pousoHop * 0.8f
                    eraHop -> estiloPouso.pousoHop
                    else -> estiloPouso.pousoPulo
                }
                l.correndo = retomaCorrida
                l.puloCorrida = false
            }
        }
        l.energia = min(100f, l.energia + dt * 3.2f)
    }

    private fun aplicarDano(alvo: Lutador, atacante: Lutador, danoBase: Float, tipo: Int = 0,
                            contato: Pair<Float, Float>? = null,
                            ignorarDefesa: Boolean = false) {
        if (fase != 1) return // sem dano fora da luta (K.O./anuncio)
        // So o chefao forte bate mais forte que o estilo copiado;
        // o Assombrado jogavel tem o dano normal do estilo
        var dano = danoBase * if (atacante.chefeForte) 1.25f else 1f
        if (alvo.caido || alvo.invulnT > 0f) return
        // Contra-ataque de judo do Mushi (0.30.0): postura ativa
        // e golpe corpo a corpo chegando de perto = ele projeta
        // quem bateu, sem apanhar. Agarrão nao e contra-atacado.
        if (alvo.def.nome == "MUSHI" && alvo.contraT > 0f &&
            atacante !== alvo && tipo in 1..8 && tipo != 4 &&
            atacante.noChao() && alvo.noChao() &&
            !atacante.golpeAgarrao &&
            abs(atacante.x - alvo.x) < 200f) {
            alvo.contraT = 0f; atacante.contraT = 0f
            alvo.ataque = 0; alvo.golpeRotulo = "Contra-Ataque de Judô"
            aplicarDano(atacante, alvo, 15f, 6, contato,
                ignorarDefesa = true)
            atacante.caido = true; atacante.caidoT = 0f
            atacante.vx = -alvo.virado * 560f
            tremer(9f, alvo.virado, 0.26f)
            return
        }
        // Armadura leve do Batuta (0.30.1): na janela ativa da
        // OMBRADA avancando (frente+especial), um soco/chute
        // leve nao interrompe -- dano pela metade, sem
        // hitstun, a ombrada segue. Projetil, especial,
        // agarrão e golpe no startup interrompem normal.
        if (alvo.def.nome == "BATUTA" && alvo.ataque == 7 &&
            tipo in 1..2 && alvo.noChao() &&
            alvo.decorridoAtaque() >= alvo.ataqueStartup &&
            alvo.decorridoAtaque() < alvo.ataqueStartup +
                alvo.ataqueAtivoT + alvo.ataqueRecuperacao * 0.5f) {
            val danoArmadura = dano * 0.5f
            alvo.vida = max(0f, alvo.vida - danoArmadura)
            alvo.piscar = 0.07f; alvo.flashImpactoT = 1f / 60f
            if (atacante.ataque == tipo)
                atacante.ataqueConectou = true
            atacante.energia = min(100f,
                atacante.energia + danoArmadura * 0.9f)
            alvo.energia = min(100f,
                alvo.energia + danoArmadura * 0.5f)
            val (armX, armY) = contato ?: pontoContato(atacante, alvo)
            ultimoContatoX = armX; ultimoContatoY = armY
            ultimoContatoDir = atacante.virado
            impactoEfeitos(armX, armY, atacante.virado,
                Color.rgb(249, 115, 22), 0.7f)
            faiscasImpacto(armX, armY, atacante.virado,
                Color.rgb(249, 115, 22))
            somLutador(alvo, "defesa", 0.6f)
            tremer(3f, atacante.virado, 0.12f)
            return
        }
        // Contra-ataque (0.10.0, logica KOF): acertar quem esta
        // na preparacao (startup) do proprio golpe da +20% de
        // dano, mais hitstun e o aviso na tela. Host decide no
        // PvP; o convidado ve a vida pelo snapshot.
        val contraAtaque = alvo.ataque in 1..8 && alvo.ataque != 4 &&
            alvo.ataqueDur > 0f &&
            alvo.decorridoAtaque() < alvo.ataqueStartup &&
            alvo.hitstun <= 0f && !alvo.defendendo
        if (contraAtaque) {
            dano *= 1.20f
            contraT = 0.9f
        }
        // 0.27.0: combo dos DOIS lados, so continua se o alvo
        // ainda esta em hitstun ou no ar (juggle) -- antes so o
        // j1 contava e qualquer hit em 0,85s somava, mesmo com o
        // oponente ja recuperado. Dano decrescente por hit
        // (100/90/80/68/56/45%) igual KOF: sem infinito de soco.
        val ladoAtacante = if (atacante === j1) 0 else 1
        val continuaCombo = comboT > 0f &&
            comboLado == ladoAtacante && comboHits >= 1 &&
            (alvo.hitstun > 0f || !alvo.noChao())
        if (continuaCombo) dano *= when (comboHits) {
            1 -> 0.90f; 2 -> 0.80f; 3 -> 0.68f; 4 -> 0.56f
            else -> 0.45f
        }
        // Defende segurando pra tras no chao, ou ja em blockstun
        // (sequencia defendida); em hitstun nao defende (0.9.25).
        // Agarrão (Batuta/Mushi) ignora a defesa, igual command
        // grab de KOF -- mas nao pega no ar (caixa nao alcanca).
        val agarrao = atacante.golpeAgarrao &&
            atacante.ataque == tipo
        val defendeu = !ignorarDefesa && !agarrao &&
            alvo.noChao() && alvo.hitstun <= 0f &&
            (alvo.defendendo || alvo.blockstun > 0f)
        // escudoT e campo de protocolo antigo (0.30.0): ninguem
        // liga; se um host antigo mandar, absorve como antes
        val escudado = !defendeu && alvo.escudoT > 0f
        // Conectou de verdade (0.25.0): SO hit abre cancelamento;
        // defendido/escudado NAO cancela, igual KOF.
        if (atacante.ataque == tipo && !defendeu && !escudado)
            atacante.ataqueConectou = true
        if (!defendeu && !escudado) {
            if (continuaCombo) comboHits++ else {
                comboHits = 1; comboLado = ladoAtacante
                comboSeq.clear()
            }
            comboT = 0.85f; comboPopT = 0.18f
            comboSeq.add(tipo)
            if (comboSeq.takeLast(3) == listOf(1, 1, 2)) {
                dano += 4f; comboTextoT = 1.0f
                // Sem faisca generica no corpo: o burst do combo
                // sai no ponto de contato real, mais abaixo.
            }
        }
        val danoFinal2 = when {
            defendeu -> 1f
            escudado -> max(1f, dano * 0.25f)
            else -> dano
        }
        alvo.vida = max(0f, alvo.vida - danoFinal2)
        // Pontos do Arcade (0.12.0): dano vale pontos, contra-
        // ataque e combo dao bonus. So o jogador pontua, so no
        // Arcade de verdade (demo/PvP/treino nao pontuam).
        if (modo == Modo.ARCADE && !attractAtivo &&
            atacante === j1 && !defendeu) {
            pontuacaoArcade +=
                (danoFinal2 * 20f).toInt() / 10 * 10
            if (contraAtaque) pontuacaoArcade += 200
            if (comboHits >= 3) pontuacaoArcade += comboHits * 50
        }
        alvo.dashT = 0f; alvo.correndo = false; alvo.puloCorrida = false
        alvo.puloPreT = 0f // apanhou no pre-pulo: nao sai o pulo
        // Apanhou no startup: projetil/avanco/unico nao saem
        alvo.projetilPendente = false; alvo.impulsoPendente = false
        alvo.unicoPendente = false
        // Flash e reacao diferentes por golpe (0.9.24): soco
        // estala cabeca/tronco, chute joga o corpo pra tras,
        // poder empurra com aura; defesa tem reacao propria.
        alvo.piscar = when {
            defendeu || escudado -> 0.07f
            tipo == 1 -> 0.10f
            tipo == 2 -> 0.14f
            tipo == 3 || tipo == 5 -> 0.18f
            else -> 0.13f
        }
        // Flash de 1 tick no defensor (0.25.0): silhueta branca
        // exata no frame do contato (segura durante o hitstop,
        // apaga no tick seguinte). Defesa pisca azul curtinho.
        alvo.flashImpactoT = 1f / 60f
        atacante.energia = min(100f, atacante.energia + dano * 0.9f)
        alvo.energia = min(100f, alvo.energia + dano * 0.5f)
        // Hitstun/blockstun POR FORCA em ticks 60Hz (0.25.0):
        // leve trava pouco, pesado trava muito; defender trava
        // ~60% do hitstun (defender e melhor, mas nao age no
        // meio da sequencia); contra-ataque +3f de hitstun.
        val travaFrames = when (tipo) {
            1 -> 11f; 2 -> 15f; 3 -> 19f; 5 -> 23f
            6, 7, 8 -> 17f; else -> 13f
        } + if (contraAtaque && !defendeu) 3f else 0f
        val trava = travaFrames / 60f
        if (!defendeu && !escudado) {
            alvo.hitstun = trava
            alvo.blockstun = 0f
            alvo.ataque = 0
            alvo.reacaoTipo = tipo
            alvo.reacaoDur = alvo.hitstun
            alvo.reacaoT = alvo.hitstun
            alvo.reacaoForca = (dano / 12f).coerceIn(0.45f, 1.35f)
            atacante.recuoT = 0.10f // recuo visual de quem acertou
            alvo.golpeBaixo = false
            // Apanhou no meio da sequencia: garras recomecam
            alvo.garraEtapa = 0; alvo.garraDano = 0f
            alvo.garraLanca = false; alvo.garraDerruba = false
            alvo.garraRotulo = ""
            alvo.golpeRotulo = ""; alvo.golpeAgarrao = false
            alvo.golpeDerruba = false; alvo.golpeLanca = false
            alvo.golpeTrocaLado = false; alvo.contraT = 0f
            // 0.27.0: juggle e queda -- hit no ar levanta um
            // pouco (da pra continuar o combo), golpe pesado no
            // ar e rasteira DERRUBAM (levanta com wakeup em
            // fisica); antes o alvo so caia no K.O.
            val pesado = tipo in listOf(3, 5, 7, 8) || dano >= 12f
            if (!alvo.noChao()) {
                alvo.vy = max(alvo.vy, 240f + dano * 10f)
                if (pesado) { alvo.caido = true; alvo.caidoT = 0f }
            } else if (atacante.golpeBaixo && tipo == 2) {
                alvo.caido = true; alvo.caidoT = 0f
            }
            // Fechamento das garras (0.29.0): gancho LANCA pro
            // juggle (sobe com hitstun, da pra continuar a
            // sequencia no ar); gancho rasteiro/forte/rasgo de
            // recuo DERRUBA (levanta com wakeup, igual rasteira)
            if (atacante.def.nome == "DARKNESS" &&
                atacante.ataque == tipo) {
                if (atacante.garraLanca) {
                    alvo.caido = false; alvo.caidoT = 0f
                    alvo.y = max(alvo.y, 2f)
                    alvo.vy = max(alvo.vy, 560f)
                    alvo.hitstun = max(alvo.hitstun, 0.42f)
                    alvo.reacaoDur = alvo.hitstun
                    alvo.reacaoT = alvo.hitstun
                } else if (atacante.garraDerruba &&
                    alvo.noChao()) {
                    alvo.caido = true; alvo.caidoT = 0f
                }
            }
            // Estilos da turma (0.30.0): queda pesada/projecao
            // DERRUBA, golpe que lanca sobe pro juggle
            if (atacante.ataque == tipo) {
                if (atacante.golpeLanca) {
                    alvo.caido = false; alvo.caidoT = 0f
                    alvo.y = max(alvo.y, 2f)
                    alvo.vy = max(alvo.vy, 560f)
                    alvo.hitstun = max(alvo.hitstun, 0.42f)
                    alvo.reacaoDur = alvo.hitstun
                    alvo.reacaoT = alvo.hitstun
                } else if (atacante.golpeDerruba &&
                    alvo.noChao()) {
                    alvo.caido = true; alvo.caidoT = 0f
                }
            }
        } else {
            // Escudo do Mushi continua sem travar; defesa normal
            // entra em blockstun proporcional ao golpe
            if (defendeu) alvo.blockstun = trava * 0.60f
            alvo.bloqueioT = 0.16f
            alvo.reacaoTipo = tipo
        }
        // Pushback (0.9.25): quem apanha/defende desliza pra tras
        // proporcional ao golpe e ao estilo do atacante (Batuta
        // empurra muito, Piu pouquinho); quem bate recua um
        // pouco nos golpes normais e, com o oponente no canto,
        // o empurrao que nao cabe volta pro atacante
        val empurrao = (85f + dano * 10f) *
            estiloMecanica(atacante.def).empurraoMult *
            (if (defendeu || escudado) 0.85f else 1f) *
            // Empurrao cresce no combo (0.27.0): a sequencia
            // empurra pra fora em vez de travar no lugar
            if (continuaCombo)
                1f + 0.08f * min(comboHits, 6) else 1f
        alvo.vx = if (agarrao && !defendeu && !escudado)
            // Projecao de judo/agarrão forte: joga pra TRAS de
            // quem agarrou, caindo pesado (0.30.0)
            -atacante.virado * max(empurrao, 540f)
            else atacante.virado * empurrao *
            if (!defendeu && !escudado &&
                atacante.def.nome == "DARKNESS" &&
                atacante.garraLanca) 0.45f else 1f
        val noCanto = (atacante.virado > 0 && alvo.x > VW - 110f) ||
            (atacante.virado < 0 && alvo.x < 110f)
        if (noCanto) {
            atacante.vx = -atacante.virado * empurrao * 0.55f
        } else if (tipo == 1 || tipo == 2) {
            atacante.vx = -atacante.virado * (20f + dano * 2f)
        }
        // Hitstop em ticks 60Hz (0.25.0): defesa 2f, leve 3f,
        // chute 4f, pesado/especial/forte 6f, K.O. 12f (no
        // fimDoRound); contra-ataque +1f. Congela lutadores E
        // efeitos juntos (ver atualizar).
        hitstopT = max(hitstopT, (when {
            defendeu || escudado -> 2
            tipo == 3 || tipo == 5 || tipo == 6 ||
                tipo == 7 || tipo == 8 -> 6
            tipo == 2 -> 4
            else -> 3
        } + if (contraAtaque && !defendeu) 1 else 0) / 60f)
        // Flash proporcional ao dano (0.23.0): defesa pisca
        // fraquinho e curto, forte lava mais e por mais tempo
        impactoFlashDur = if (defendeu || escudado) 0.035f
            else 0.05f + (danoFinal2 / 220f).coerceIn(0f, 0.05f)
        impactoFlashT = impactoFlashDur
        impactoFlashForca = if (defendeu || escudado) 0.35f
            else (0.45f + danoFinal2 / 26f).coerceIn(0.45f, 1f)
        impactoFlashCor = when {
            defendeu || escudado -> Color.rgb(56, 189, 248)
            tipo == 3 || tipo == 5 -> atacante.def.aura
            else -> Color.WHITE
        }
        // Plateia da Usina vibra proporcional ao impacto (0.23.0)
        plateiaAgitacao = max(plateiaAgitacao,
            if (defendeu || escudado) 0.3f
            else (0.45f + danoFinal2 / 22f).coerceIn(0.45f, 1f))
        // Shake proporcional: base do tipo + dano, no sentido do
        // golpe (0.23.0; antes era fixo por tipo e aleatorio)
        tremer(when {
            defendeu || escudado -> 1.6f
            tipo == 1 -> 2.6f
            tipo == 2 -> 4.2f
            tipo == 5 -> 6.5f
            tipo == 3 -> 5.2f
            else -> 4f
        } + danoFinal2 * 0.28f + if (contraAtaque) 1.2f else 0f,
            atacante.virado,
            if (defendeu || escudado) 0.10f else 0.16f +
                (danoFinal2 / 160f).coerceIn(0f, 0.10f))
        val corImpacto = when {
            escudado -> Color.rgb(34, 211, 238)
            defendeu -> Color.rgb(56, 189, 248)
            tipo == 3 || tipo == 5 -> atacante.def.aura
            else -> Color.rgb(250, 204, 21)
        }
        // Faisca SO se encostou de verdade (0.25.0): contato
        // explicito (projetil/agarrao) ou sobreposicao real
        // hitbox x hurtbox. Sem encostar, NAO ha faisca no ar
        // (lag do Nuscas, empurrao puro etc. nao explodem).
        val hitCaixa = caixaHitMundo(atacante)
        val hurtCaixa = caixaHurtMundo(alvo)
        val encostou = contato != null ||
            (hitCaixa != null && caixasColidem(hitCaixa, hurtCaixa))
        if (encostou) {
            val (contatoX, contatoY) = contato ?:
                pontoContato(atacante, alvo)
            ultimoContatoX = contatoX; ultimoContatoY = contatoY
            ultimoContatoDir = atacante.virado
            impactoEfeitos(contatoX, contatoY, atacante.virado,
                corImpacto, when {
                    defendeu || escudado -> 0.62f
                    else -> (0.72f + danoFinal2 / 17f)
                        .coerceIn(0.72f, 1.55f)
                })
            faiscasImpacto(contatoX, contatoY, atacante.virado,
                corImpacto)
        }
        if (defendeu || escudado) somLutador(alvo, "defesa",
            (dano / 14f).coerceIn(0.2f, 1f))
        else somLutador(atacante, "acerto",
            (danoFinal2 / 16f).coerceIn(0.15f, 1f))
    }

    private fun atualizarProjeteis(dt: Float) {
        val remover = mutableListOf<Projetil>()
        // 0.27.0: projeteis opostos se ANULAM no encontro
        // (clash estilo KOF), com impacto no ponto do encontro
        for (a in projeteis) for (b in projeteis) {
            if (a.dono < b.dono && a !in remover && b !in remover &&
                abs(a.x - b.x) < 40f && abs(a.y - b.y) < 46f) {
                remover.add(a); remover.add(b)
                val mx = (a.x + b.x) / 2f
                val my = CHAO - (a.y + b.y) / 2f
                impactoEfeitos(mx, my, if (a.vx >= 0f) 1 else -1,
                    Color.rgb(250, 204, 21), 0.9f)
                faiscasImpacto(mx, my, if (a.vx >= 0f) 1 else -1,
                    Color.WHITE)
                somMenu("defesa")
            }
        }
        for (pr in projeteis) {
            if (pr in remover) continue
            pr.x += pr.vx * dt
            if (Random.nextFloat() < 0.7f) {
                particulas.add(floatArrayOf(pr.x, CHAO - pr.y, -pr.vx * 0.1f, -30f, 0.2f,
                    (when {
                        pr.raioCibernetico -> Color.rgb(34, 211, 238)
                        pr.notaMusical -> Color.rgb(56, 189, 248)
                        pr.folhaTech -> Color.rgb(74, 222, 128)
                        pr.chamaTrevas -> Color.rgb(124, 58, 237)
                        pr.punhoSismico -> Color.rgb(249, 115, 22)
                        else -> Color.rgb(249, 115, 22)
                    }).toFloat()))
            }
            val alvo = if (pr.dono == 0) j2 else j1
            val atacante = if (pr.dono == 0) j1 else j2
            // Projetil tambem acerta por caixa: caixa dele contra
            // a hurtbox azul do quadro atual do alvo (0.15.0)
            val caixaProj = RectF(pr.x - 18f, CHAO - pr.y - 22f,
                pr.x + 18f, CHAO - pr.y + 22f)
            val hurtAlvo = caixaHurtMundo(alvo)
            // 0.27.0: atravessa quem esta invulneravel/caido
            // (antes o dash pra tras COMIA o projetil)
            if (!alvo.caido && alvo.invulnT <= 0f &&
                caixasColidem(caixaProj, hurtAlvo)) {
                // Contato exato projetil x hurtbox (0.23.0):
                // sem encostar, sem dano/faisca/combo. Forte
                // entra como tipo 5 (cancel/combo so no HIT,
                // defendido nao cancela -- ver aplicarDano).
                val contatoProj = (max(caixaProj.left, hurtAlvo.left) +
                    min(caixaProj.right, hurtAlvo.right)) / 2f to
                    (max(caixaProj.top, hurtAlvo.top) +
                    min(caixaProj.bottom, hurtAlvo.bottom)) / 2f
                aplicarDano(alvo, atacante, pr.dano,
                    if (pr.forte) 5 else 3, contatoProj)
                // Punho Sismico que pegou empurra forte; o
                // forte derruba (defendido nao derruba)
                if (pr.punhoSismico && alvo.hitstun > 0f) {
                    alvo.vx = (if (pr.vx >= 0f) 1f else -1f) *
                        max(abs(alvo.vx),
                            if (pr.forte) 720f else 560f)
                    if (pr.forte && alvo.noChao()) {
                        alvo.caido = true; alvo.caidoT = 0f
                    }
                }
                remover.add(pr)
            } else if (pr.x < 10f || pr.x > VW - 10f) {
                remover.add(pr)
            }
        }
        projeteis.removeAll(remover)
    }

    /** Particulas do impacto: cone na direcao do golpe com
     *  gravidade (nao explosao radial simetrica). */
    private fun faiscasImpacto(x: Float, y: Float, dir: Int, cor: Int) {
        for (i in 0 until 14) {
            val ang = (Random.nextFloat() - 0.45f) * 1.8f
            val v = 260f + Random.nextFloat() * 520f
            particulas.add(floatArrayOf(x, y,
                dir * kotlin.math.cos(ang) * v,
                kotlin.math.sin(ang) * v - 110f,
                0.18f + Random.nextFloat() * 0.20f,
                (if (i % 4 == 0) Color.WHITE else cor).toFloat()))
        }
    }

    private fun faiscas(x: Float, y: Float, cor: Int) {
        for (i in 0 until 20) {
            val ang = Random.nextFloat() * 6.28f
            val v = 170f + Random.nextFloat() * 390f
            particulas.add(floatArrayOf(x, y, kotlin.math.cos(ang) * v, kotlin.math.sin(ang) * v - 60f,
                0.24f + Random.nextFloat() * 0.18f, cor.toFloat()))
        }
    }

    private fun atualizarParticulas(dt: Float) {
        // Flash de 1 tick tambem apaga no convidado PvP (que
        // nao roda fisica); no host a fisica decrementa junto,
        // sem mudar o frame em que ele aparece.
        if (this::j1.isInitialized && j1.flashImpactoT > 0f)
            j1.flashImpactoT -= dt
        if (this::j2.isInitialized && j2.flashImpactoT > 0f)
            j2.flashImpactoT -= dt
        val it = particulas.iterator()
        while (it.hasNext()) {
            val pt = it.next()
            pt[0] += pt[2] * dt; pt[1] += pt[3] * dt
            pt[3] += 700f * dt; pt[4] -= dt
            if (pt[4] <= 0f) it.remove()
        }
        // Efeitos (0.9.24): poeira abre e assenta, faisca cai,
        // linha de velocidade anda reto, anel so expande no desenho
        val itE = efeitos.iterator()
        while (itE.hasNext()) {
            val e = itE.next()
            e.x += e.vx * dt; e.y += e.vy * dt
            when (e.tipo) {
                0 -> { e.vx *= max(0f, 1f - dt * 3.2f); e.vy += 90f * dt }
                4 -> e.vy += 900f * dt
            }
            e.vida -= dt
            if (e.vida <= 0f) itE.remove()
        }
        val itR = rastros.iterator()
        while (itR.hasNext()) {
            val r = itR.next()
            r.vida -= dt
            if (r.vida <= 0f) itR.remove()
        }
    }

    // ---------------- PvP 2 jogadores (0.9.28) ----------------
    // Protocolo v2 (0.17.0, formatos) em linhas de texto UTF-8,
    // MESMO desenho pra paridade Mobile/3DS (o 3DS implementa
    // igual: formato+times no handshake/selecao):
    //   HELLO 2 <formatoN>            (os dois, ao conectar;
    //     o formato do HOST manda: o convidado adota o dele)
    //   SEL <pronto 0/1> <cursor> <skinCursor> <timeCsv|->
    //       <skinsCsv|->              (selecao: meu time na
    //     ordem ja confirmado + cursor atual; ~2x/s e a cada
    //     toque; pronto so vale com o time cheio de N)
    //   START <formatoN> <cenario> <tempo> <timeP1Csv>
    //       <skinsP1Csv> <timeP2Csv> <skinsP2Csv>
    //                                 (host, os dois prontos
    //     e na revanche; P1=host/esquerda, P2=convidado)
    //   INPUT bits | ACT tipo | PAUSA 0/1 | DENOVO 0/1 | SAIR
    //   SNAP|fase|timer|round|cenario|pausa|tremor|combo...|
    //     lutador1|lutador2|projeteis|aviso|idxEsq,idxDir,
    //     equipeVencedora,formatoN    (ultimo campo novo na
    //     v2: estado da eliminacao pros chips do convidado;
    //     quem simula a eliminacao e so o host)
    // csv = indices/skins separados por virgula, na ordem de
    // luta (ex.: "0,4,5"); "-" = time ainda vazio. Versao
    // antiga (HELLO 1) nao e compativel: os dois aparelhos
    // precisam estar na 0.17.0+ (Mobile e 3DS novos).
    // Host (quem cria a sala, PLAYER 1) simula a luta e manda
    // SNAP ~30x/s; convidado (PLAYER 2) manda INPUT (direcoes
    // seguradas) e ACT (golpe ja resolvido: soco/chute/especial/
    // taunt e frente/tras/baixo/cima). Toda a rede fica em
    // try/catch e threads daemon: erro vira aviso, nunca crash.

    fun encerrarRede() { pvpFecharConexao(avisar = false) }

    private fun pvpEnviar(linha: String) {
        try { pvpSaida?.println(linha) } catch (e: Exception) { }
    }

    private fun pvpFecharSockets() {
        try { pvpSaida?.close() } catch (e: Exception) { }
        try { pvpSocket?.close() } catch (e: Exception) { }
        try { pvpServidor?.close() } catch (e: Exception) { }
        pvpSaida = null; pvpSocket = null; pvpServidor = null
    }

    /** Encerra a conexao PvP (e o Wi-Fi Direct) sem crashar. */
    private fun pvpFecharConexao(avisar: Boolean) {
        pvpGeracao++ // threads antigas passam a ser ignoradas
        if (avisar && pvpConectado) pvpEnviar("SAIR")
        pvpConectado = false
        pvpFecharSockets()
        pvpTcpIniciado = false
        wifiConectando = false
        val manager = wifiManager; val canal = wifiCanal
        if (manager != null && canal != null) {
            val nada = object : WifiP2pManager.ActionListener {
                override fun onSuccess() { }
                override fun onFailure(motivo: Int) { }
            }
            try { manager.cancelConnect(canal, nada) } catch (e: Exception) { }
            try { manager.stopPeerDiscovery(canal, nada) } catch (e: Exception) { }
            if (wifiGrupoFormado) {
                try { manager.removeGroup(canal, nada) } catch (e: Exception) { }
            }
        }
        wifiGrupoFormado = false
        btConectando = false
        try { btAdapter?.cancelDiscovery() } catch (e: Exception) { }
        btReceiver?.let {
            try { context.unregisterReceiver(it) } catch (e: Exception) { }
        }
        btReceiver = null
        btEncontrados.clear(); btListaEscolha = emptyList()
        wifiReceiver?.let {
            try { context.unregisterReceiver(it) } catch (e: Exception) { }
        }
        wifiReceiver = null
        pvpProntoEu = false; pvpProntoAmigo = false
        pvpDenovoEu = false; pvpDenovoAmigo = false
        pvpPausaAmigo = false
        pvpSnapshotPendente = null
        pvpMensagens.clear(); pvpAcoesRemotas.clear()
    }

    /** Volta pro menu encerrando o PvP (cancelar/sair/perda). */
    private fun pvpVoltarMenu(avisar: Boolean) {
        pvpFecharConexao(avisar)
        pvpConexaoPerdida = false
        pausado = false; mostrandoComandos = false
        pvpEtapa = 0
        tela = Tela.MENU
    }

    private fun pvpErroSimples(e: Exception): String = when (e) {
        is ConnectException ->
            "Não consegui conectar: a sala do amigo não está aberta " +
                "ou ele recusou. Confira se ele criou a sala."
        is SocketTimeoutException ->
            "Tempo esgotado esperando o amigo. Confira o IP e se " +
                "vocês estão na mesma rede."
        is UnknownHostException ->
            "Esse IP não foi encontrado. Confira os números e " +
                "tente de novo."
        else -> "Erro de conexão. Confira a rede e tente de novo."
    }

    private fun ipsLocais(): List<String> {
        val lista = mutableListOf<String>()
        try {
            val interfaces = NetworkInterface.getNetworkInterfaces()
            while (interfaces != null && interfaces.hasMoreElements()) {
                val ni = interfaces.nextElement()
                if (!ni.isUp || ni.isLoopback) continue
                val enderecos = ni.inetAddresses
                while (enderecos.hasMoreElements()) {
                    val addr = enderecos.nextElement()
                    if (addr is Inet4Address && !addr.isLoopbackAddress) {
                        addr.hostAddress?.let { lista.add(it) }
                    }
                }
            }
        } catch (e: Exception) { }
        return lista
    }

    /** Comeca o fluxo PvP (criar ou entrar, local Wi-Fi Direct,
     *  local Bluetooth ou online). */
    private fun pvpIniciarFluxo(local: Boolean, host: Boolean,
            bluetooth: Boolean = false) {
        pvpFecharConexao(avisar = false)
        modo = Modo.PVP
        pvpLocal = local; pvpHost = host; pvpBluetooth = bluetooth
        pvpEtapa = 2
        pvpConexaoPerdida = false
        pvpDetalhe = ""
        if (local && bluetooth) {
            pvpStatus = "Pedindo permissão do Bluetooth..."
            val activity = context as? MainActivity
            if (activity == null) {
                pvpStatus = "Não consegui pedir a permissão do " +
                    "Bluetooth neste aparelho."
            } else activity.pedirPermissaoBluetooth()
        } else if (local) {
            pvpStatus = "Pedindo permissão do Wi-Fi..."
            val activity = context as? MainActivity
            if (activity == null) {
                pvpStatus = "Não consegui pedir a permissão do " +
                    "Wi-Fi neste aparelho."
            } else activity.pedirPermissaoWifi()
        } else if (host) {
            val ips = ipsLocais()
            pvpStatus = "Sala online criada. Aguardando o amigo " +
                "entrar..."
            pvpDetalhe = (if (ips.isEmpty())
                "Não achei o IP deste aparelho. Confira se o " +
                    "Wi-Fi está ligado."
            else "Passe este IP pro amigo: " + ips.joinToString("  ·  ")) +
                "\nNa mesma rede Wi-Fi funciona direto. Pela " +
                "internet, pode precisar liberar a porta " +
                "$PVP_PORTA no roteador."
            pvpServidorTcp(pvpGeracao)
        }
    }

    private fun pvpEntrarOnline(ip: String) {
        pvpFecharConexao(avisar = false)
        modo = Modo.PVP
        pvpLocal = false; pvpHost = false; pvpBluetooth = false
        pvpEtapa = 2
        pvpConexaoPerdida = false
        pvpDetalhe = ""
        if (ip.isEmpty()) {
            pvpStatus = "Digite o IP do amigo pra entrar na sala."
            return
        }
        pvpStatus = "Conectando no amigo ($ip)..."
        pvpConectarTcp(ip, pvpGeracao)
    }

    fun pvpPermissaoResultado(concedida: Boolean) {
        if (tela != Tela.PVP || pvpEtapa != 2 || !pvpLocal ||
            pvpBluetooth) return
        if (concedida) {
            pvpIniciarLocal()
        } else {
            pvpStatus = "Sem permissão do Wi-Fi o modo local não " +
                "funciona. Toque em CANCELAR, tente de novo e " +
                "permita o acesso a aparelhos próximos (nos " +
                "Android antigos, a localização)."
            pvpDetalhe = "Nada foi conectado."
        }
    }

    private fun temPermissaoWifi(): Boolean {
        val permissao = if (Build.VERSION.SDK_INT >= 33)
            Manifest.permission.NEARBY_WIFI_DEVICES
        else Manifest.permission.ACCESS_FINE_LOCATION
        return context.checkSelfPermission(permissao) ==
            PackageManager.PERMISSION_GRANTED
    }

    // ---- PvP local via Bluetooth (0.9.28) ----
    // Mesma UX do Wi-Fi Direct: CRIAR SALA / ENTRAR NA SALA,
    // status em pt-BR e CANCELAR. Quem cria fica visivel e
    // escuta no RFCOMM (SPP); quem entra procura aparelhos,
    // escolhe o do amigo na lista e conecta. Conectado, e o
    // mesmo protocolo em linhas do TCP/Wi-Fi Direct.

    fun pvpPermissaoBluetoothResultado(concedida: Boolean) {
        if (tela != Tela.PVP || pvpEtapa != 2 || !pvpLocal ||
            !pvpBluetooth) return
        if (!concedida) {
            pvpStatus = "Sem permissão do Bluetooth o modo " +
                "Bluetooth não funciona. Toque em CANCELAR, " +
                "tente de novo e permita o acesso a aparelhos " +
                "próximos (nos Android antigos, a localização)."
            pvpDetalhe = "Nada foi conectado."
            return
        }
        val manager = context.getSystemService(
            Context.BLUETOOTH_SERVICE) as? BluetoothManager
        val adapter = manager?.adapter
        if (adapter == null) {
            pvpStatus = "Este aparelho não tem Bluetooth, " +
                "então esse modo não funciona nele."
            return
        }
        btAdapter = adapter
        if (!adapter.isEnabled) {
            pvpStatus = "O Bluetooth está desligado. " +
                "Pedindo pra ligar..."
            val activity = context as? MainActivity
            if (activity == null) pvpBluetoothLigadoResultado(false)
            else activity.pedirLigarBluetooth()
        } else pvpIniciarBluetooth()
    }

    fun pvpBluetoothLigadoResultado(ligado: Boolean) {
        if (tela != Tela.PVP || pvpEtapa != 2 || !pvpBluetooth) return
        if (ligado) pvpIniciarBluetooth()
        else pvpStatus = "Bluetooth desligado. Ligue o " +
            "Bluetooth dos dois celulares e tente de novo."
    }

    fun pvpBluetoothVisivelResultado(visivel: Boolean) {
        if (tela != Tela.PVP || pvpEtapa != 2 || !pvpBluetooth ||
            !pvpHost || pvpConectado) return
        pvpDetalhe = if (visivel)
            "Este celular está visível por 3 minutos: o amigo " +
                "toca em BLUETOOTH → ENTRAR NA SALA e escolhe " +
                "este aparelho na lista. Se o Android pedir " +
                "pareamento, aceite nos dois."
        else "Você não deixou o celular visível: só entra " +
            "quem já estiver pareado com este aparelho. Pra " +
            "deixar visível, toque em CANCELAR e crie a sala " +
            "de novo aceitando o pedido."
    }

    private fun pvpIniciarBluetooth() {
        val adapter = btAdapter ?: return
        val gen = pvpGeracao
        if (pvpHost) {
            pvpStatus = "Sala Bluetooth criada. Aguardando o " +
                "amigo entrar (ele toca em ENTRAR NA SALA)..."
            pvpDetalhe = "Sem roteador e sem internet: os dois " +
                "celulares se ligam direto pelo Bluetooth, " +
                "lado a lado."
            val activity = context as? MainActivity
            activity?.pedirBluetoothVisivel()
            pvpServidorBluetooth(gen)
        } else {
            btEncontrados.clear()
            // Ja pareados entram na lista de cara
            try {
                adapter.bondedDevices?.forEach { aparelho ->
                    btEncontrados[aparelho.address] = aparelho
                }
            } catch (e: Exception) { }
            val receiver = object : BroadcastReceiver() {
                override fun onReceive(ctx: Context?,
                        intent: Intent?) {
                    if (gen != pvpGeracao || intent == null) return
                    when (intent.action) {
                        BluetoothDevice.ACTION_FOUND -> {
                            @Suppress("DEPRECATION")
                            val aparelho: BluetoothDevice? =
                                if (Build.VERSION.SDK_INT >= 33)
                                    intent.getParcelableExtra(
                                        BluetoothDevice.EXTRA_DEVICE,
                                        BluetoothDevice::class.java)
                                else intent.getParcelableExtra(
                                    BluetoothDevice.EXTRA_DEVICE)
                            if (aparelho != null) {
                                btEncontrados[aparelho.address] =
                                    aparelho
                                pvpStatus = "Procurando o celular " +
                                    "do amigo... (" +
                                    "${btEncontrados.size} " +
                                    "aparelho(s) por perto)"
                            }
                        }
                        BluetoothAdapter.ACTION_DISCOVERY_FINISHED ->
                            pvpBluetoothMostrarLista(gen)
                    }
                }
            }
            btReceiver = receiver
            val filtro = IntentFilter().apply {
                addAction(BluetoothDevice.ACTION_FOUND)
                addAction(
                    BluetoothAdapter.ACTION_DISCOVERY_FINISHED)
            }
            try {
                if (Build.VERSION.SDK_INT >= 33) {
                    context.registerReceiver(receiver, filtro,
                        Context.RECEIVER_EXPORTED)
                } else {
                    context.registerReceiver(receiver, filtro)
                }
            } catch (e: Exception) {
                pvpStatus = "Não consegui preparar o " +
                    "Bluetooth. Tente de novo."
                return
            }
            pvpStatus = "Procurando o celular do amigo por " +
                "perto..."
            pvpDetalhe = "O amigo precisa ter tocado em " +
                "BLUETOOTH → CRIAR SALA e deixado o celular " +
                "visível. A lista aparece quando a procura " +
                "terminar (uns 12 segundos)."
            try {
                if (!adapter.startDiscovery()) {
                    pvpBluetoothMostrarLista(gen)
                }
            } catch (e: SecurityException) {
                pvpPermissaoBluetoothResultado(false)
            } catch (e: Exception) {
                pvpStatus = "Erro no Bluetooth. Confira se " +
                    "ele está ligado e tente de novo."
            }
        }
    }

    private fun nomeBluetooth(aparelho: BluetoothDevice): String {
        val nome = try { aparelho.name } catch (e: Exception) { null }
        val pareado = try {
            aparelho.bondState == BluetoothDevice.BOND_BONDED
        } catch (e: Exception) { false }
        return (nome?.takeIf { it.isNotBlank() }
            ?: "aparelho sem nome") +
            if (pareado) " (pareado)" else ""
    }

    private fun pvpBluetoothMostrarLista(gen: Int) {
        if (gen != pvpGeracao || pvpHost || btConectando ||
            pvpConectado) return
        btListaEscolha = btEncontrados.values.toList()
        if (btListaEscolha.isEmpty()) {
            pvpStatus = "Não achei nenhum aparelho Bluetooth " +
                "por perto. Confira se o amigo criou a sala, " +
                "deixou o celular visível e tente de novo."
            return
        }
        pvpStatus = "Escolha o celular do amigo na lista..."
        val activity = context as? MainActivity
        if (activity == null) {
            pvpStatus = "Não consegui abrir a lista de " +
                "aparelhos Bluetooth."
            return
        }
        activity.mostrarAparelhosBluetooth(
            btListaEscolha.map { nomeBluetooth(it) }) { indice ->
            if (gen != pvpGeracao) return@mostrarAparelhosBluetooth
            val aparelho = btListaEscolha.getOrNull(indice)
            if (aparelho == null) {
                pvpStatus = "Nenhum aparelho escolhido. Toque " +
                    "em CANCELAR e tente de novo pra procurar " +
                    "outra vez."
            } else pvpConectarBluetooth(aparelho, gen)
        }
    }

    private fun pvpServidorBluetooth(gen: Int) {
        if (pvpTcpIniciado || pvpConectado) return
        pvpTcpIniciado = true
        Thread {
            var servidor: BluetoothServerSocket? = null
            try {
                val adapter = btAdapter
                    ?: throw IllegalStateException("sem adapter")
                servidor = adapter.listenUsingRfcommWithServiceRecord(
                    "Aquela Galera", PVP_BT_UUID)
                if (gen != pvpGeracao) {
                    try { servidor.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpServidor = servidor
                val socket = servidor.accept()
                if (gen != pvpGeracao) {
                    try { socket.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpSocketPronto(socket, socket.inputStream,
                    socket.outputStream, gen)
            } catch (e: Exception) {
                if (gen == pvpGeracao && !pvpConectado) {
                    pvpTcpIniciado = false
                    pvpStatus = "Não consegui abrir a sala " +
                        "Bluetooth neste aparelho. Confira se o " +
                        "Bluetooth está ligado e tente de novo."
                }
            }
        }.apply { isDaemon = true }.start()
    }

    private fun pvpConectarBluetooth(aparelho: BluetoothDevice,
            gen: Int) {
        if (btConectando || pvpConectado) return
        btConectando = true
        val nome = nomeBluetooth(aparelho)
        pvpStatus = "Conectando em $nome... Se o Android " +
            "pedir pareamento, aceite nos dois aparelhos."
        try { btAdapter?.cancelDiscovery() } catch (e: Exception) { }
        Thread {
            try {
                val socket = aparelho
                    .createRfcommSocketToServiceRecord(PVP_BT_UUID)
                socket.connect()
                if (gen != pvpGeracao) {
                    try { socket.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpSocketPronto(socket, socket.inputStream,
                    socket.outputStream, gen)
            } catch (e: Exception) {
                btConectando = false
                if (gen == pvpGeracao && !pvpConectado) {
                    pvpStatus = "Não consegui conectar em " +
                        "$nome. Confira se o amigo criou a sala " +
                        "Bluetooth, se vocês estão lado a lado " +
                        "e tente de novo."
                }
            }
        }.apply { isDaemon = true }.start()
    }

    /** PvP local sem internet/roteador: Wi-Fi Direct. Quem cria
     *  a sala cria o grupo; quem entra descobre e conecta no
     *  primeiro aparelho encontrado. Formado o grupo, o dono
     *  hospeda o TCP na porta 7777 e o outro conecta nele
     *  (o PLAYER 1 continua sendo quem criou a sala). */
    private fun pvpIniciarLocal() {
        if (!temPermissaoWifi()) {
            pvpPermissaoResultado(false)
            return
        }
        val manager = context.getSystemService(
            Context.WIFI_P2P_SERVICE) as? WifiP2pManager
        if (manager == null) {
            pvpStatus = "Este aparelho não tem Wi-Fi Direct, " +
                "então o modo local não funciona nele."
            return
        }
        wifiManager = manager
        val canal = manager.initialize(context,
            Looper.getMainLooper(), null)
        wifiCanal = canal
        if (canal == null) {
            pvpStatus = "Não consegui ligar o Wi-Fi Direct. " +
                "Confira se o Wi-Fi está ligado e tente de novo."
            return
        }
        val gen = pvpGeracao
        val receiver = object : BroadcastReceiver() {
            override fun onReceive(ctx: Context?, intent: Intent?) {
                if (gen != pvpGeracao || intent == null) return
                when (intent.action) {
                    WifiP2pManager.WIFI_P2P_STATE_CHANGED_ACTION -> {
                        val estado = intent.getIntExtra(
                            WifiP2pManager.EXTRA_WIFI_STATE, -1)
                        if (estado !=
                                WifiP2pManager.WIFI_P2P_STATE_ENABLED &&
                            !pvpConectado) {
                            pvpStatus = "O Wi-Fi está desligado. " +
                                "Ligue o Wi-Fi dos dois aparelhos " +
                                "(não precisa de internet) e " +
                                "tente de novo."
                        }
                    }
                    WifiP2pManager.WIFI_P2P_PEERS_CHANGED_ACTION -> {
                        if (!pvpHost && !wifiConectando &&
                            !pvpConectado) {
                            try {
                                manager.requestPeers(canal) { peers ->
                                    pvpAparelhosEncontrados(
                                        peers.deviceList.toList(), gen)
                                }
                            } catch (e: Exception) { }
                        }
                    }
                    WifiP2pManager.WIFI_P2P_CONNECTION_CHANGED_ACTION -> {
                        try {
                            manager.requestConnectionInfo(canal) { info ->
                                if (gen != pvpGeracao) return@requestConnectionInfo
                                if (info != null && info.groupFormed) {
                                    wifiGrupoFormado = true
                                    if (info.isGroupOwner) {
                                        if (!pvpConectado) pvpStatus =
                                            "Grupo local criado. " +
                                                "Aguardando o amigo " +
                                                "entrar..."
                                        pvpServidorTcp(gen)
                                    } else {
                                        val ip = info.groupOwnerAddress
                                            ?.hostAddress
                                        if (ip != null) {
                                            pvpStatus = "Amigo " +
                                                "encontrado. " +
                                                "Conectando..."
                                            pvpConectarTcp(ip, gen)
                                        }
                                    }
                                }
                            }
                        } catch (e: Exception) { }
                    }
                }
            }
        }
        wifiReceiver = receiver
        val filtro = IntentFilter().apply {
            addAction(WifiP2pManager.WIFI_P2P_STATE_CHANGED_ACTION)
            addAction(WifiP2pManager.WIFI_P2P_PEERS_CHANGED_ACTION)
            addAction(WifiP2pManager.WIFI_P2P_CONNECTION_CHANGED_ACTION)
            addAction(WifiP2pManager.WIFI_P2P_THIS_DEVICE_CHANGED_ACTION)
        }
        try {
            if (Build.VERSION.SDK_INT >= 33) {
                context.registerReceiver(receiver, filtro,
                    Context.RECEIVER_EXPORTED)
            } else {
                context.registerReceiver(receiver, filtro)
            }
        } catch (e: Exception) {
            pvpStatus = "Não consegui preparar o Wi-Fi Direct. " +
                "Tente de novo."
            return
        }
        val listener = object : WifiP2pManager.ActionListener {
            override fun onSuccess() {
                if (gen != pvpGeracao) return
                pvpStatus = if (pvpHost)
                    "Sala local criada. Aguardando o amigo " +
                        "entrar (ele toca em ENTRAR NA SALA)..."
                else "Procurando o aparelho do amigo por perto..."
                pvpDetalhe = "Sem roteador e sem internet: os " +
                    "dois celulares se ligam direto pelo Wi-Fi. " +
                    "Se o Android pedir confirmação, aceite nos " +
                    "dois aparelhos. Se não encontrar, ligue a " +
                    "localização dos dois celulares."
            }
            override fun onFailure(motivo: Int) {
                if (gen != pvpGeracao) return
                pvpStatus = "Não consegui " +
                    (if (pvpHost) "criar a sala local"
                     else "procurar aparelhos por perto") +
                    ". Confira se o Wi-Fi está ligado nos dois " +
                    "celulares e tente de novo."
            }
        }
        try {
            if (pvpHost) {
                // Remove grupo antigo (se sobrou de outra sessao)
                // e cria o novo em seguida, de qualquer jeito
                val criar = object : WifiP2pManager.ActionListener {
                    override fun onSuccess() {
                        try { manager.createGroup(canal, listener) }
                        catch (e: Exception) { listener.onFailure(0) }
                    }
                    override fun onFailure(motivo: Int) {
                        try { manager.createGroup(canal, listener) }
                        catch (e: Exception) { listener.onFailure(0) }
                    }
                }
                manager.removeGroup(canal, criar)
            } else manager.discoverPeers(canal, listener)
        } catch (e: SecurityException) {
            pvpPermissaoResultado(false)
        } catch (e: Exception) {
            pvpStatus = "Erro no Wi-Fi Direct. Confira se o " +
                "Wi-Fi está ligado e tente de novo."
        }
    }

    private fun pvpAparelhosEncontrados(
            aparelhos: List<WifiP2pDevice>, gen: Int) {
        if (gen != pvpGeracao || pvpHost || wifiConectando ||
            pvpConectado) return
        if (aparelhos.isEmpty()) {
            pvpStatus = "Procurando o aparelho do amigo por perto..."
            return
        }
        // Conecta no primeiro encontrado e mostra qual foi
        val aparelho = aparelhos[0]
        wifiConectando = true
        val nome = aparelho.deviceName?.takeIf { it.isNotBlank() }
            ?: "aparelho sem nome"
        pvpStatus = "Encontrado: $nome. Conectando..."
        val manager = wifiManager; val canal = wifiCanal
        if (manager == null || canal == null) {
            wifiConectando = false
            return
        }
        val config = WifiP2pConfig()
        config.deviceAddress = aparelho.deviceAddress
        config.groupOwnerIntent = 0 // prefere o amigo como dono do grupo
        try {
            manager.connect(canal, config,
                object : WifiP2pManager.ActionListener {
                    override fun onSuccess() {
                        if (gen != pvpGeracao) return
                        pvpStatus = "Conectando em $nome... Se o " +
                            "Android pedir confirmação, aceite " +
                            "nos dois aparelhos."
                    }
                    override fun onFailure(motivo: Int) {
                        if (gen != pvpGeracao) return
                        wifiConectando = false
                        pvpStatus = "Não consegui conectar em " +
                            "$nome. Confira se o amigo criou a " +
                            "sala e tente de novo."
                    }
                })
        } catch (e: SecurityException) {
            wifiConectando = false
            pvpPermissaoResultado(false)
        } catch (e: Exception) {
            wifiConectando = false
            pvpStatus = "Erro ao conectar no aparelho do amigo. " +
                "Tente de novo."
        }
    }

    private fun pvpServidorTcp(gen: Int) {
        if (pvpTcpIniciado || pvpConectado) return
        pvpTcpIniciado = true
        Thread {
            try {
                val servidor = ServerSocket()
                servidor.reuseAddress = true
                servidor.bind(InetSocketAddress(PVP_PORTA))
                if (gen != pvpGeracao) {
                    try { servidor.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpServidor = servidor
                val socket = servidor.accept()
                if (gen != pvpGeracao) {
                    try { socket.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpSocketPronto(socket, socket.getInputStream(),
                    socket.getOutputStream(), gen)
            } catch (e: Exception) {
                if (gen == pvpGeracao && !pvpConectado) {
                    pvpTcpIniciado = false
                    pvpStatus = "Não consegui abrir a porta " +
                        "$PVP_PORTA neste aparelho. Ela pode estar " +
                        "ocupada; feche e tente de novo."
                }
            }
        }.apply { isDaemon = true }.start()
    }

    private fun pvpConectarTcp(ip: String, gen: Int) {
        if (pvpTcpIniciado || pvpConectado) return
        pvpTcpIniciado = true
        Thread {
            try {
                val socket = Socket()
                socket.connect(InetSocketAddress(ip, PVP_PORTA), 9000)
                if (gen != pvpGeracao) {
                    try { socket.close() } catch (e: Exception) { }
                    return@Thread
                }
                pvpSocketPronto(socket, socket.getInputStream(),
                    socket.getOutputStream(), gen)
            } catch (e: Exception) {
                if (gen == pvpGeracao && !pvpConectado) {
                    pvpTcpIniciado = false
                    pvpStatus = pvpErroSimples(e)
                }
            }
        }.apply { isDaemon = true }.start()
    }

    /** Conexao pronta (TCP ou Bluetooth): mesmo protocolo. */
    private fun pvpSocketPronto(socket: Closeable,
            entradaFluxo: InputStream, saidaFluxo: OutputStream,
            gen: Int) {
        if (socket is Socket) {
            try { socket.tcpNoDelay = true } catch (e: Exception) { }
        }
        pvpSocket = socket
        try {
            pvpSaida = PrintWriter(saidaFluxo, true)
        } catch (e: Exception) {
            pvpStatus = "Erro ao abrir a conexão com o amigo."
            return
        }
        pvpConectado = true
        pvpEnviar("HELLO 2 $formatoN")
        Thread {
            try {
                val entrada = BufferedReader(InputStreamReader(
                    entradaFluxo, "UTF-8"))
                while (true) {
                    val linha = entrada.readLine() ?: break
                    when {
                        linha.startsWith("SNAP|") ->
                            pvpSnapshotPendente = linha
                        linha.startsWith("INPUT ") ->
                            pvpDirsRemotas =
                                linha.substring(6).trim()
                                    .toIntOrNull() ?: 0
                        linha.startsWith("ACT ") ->
                            linha.substring(4).trim().toIntOrNull()
                                ?.let { pvpAcoesRemotas.add(it) }
                        else -> pvpMensagens.add(linha)
                    }
                }
                pvpCaiu(gen, "A conexão com o amigo caiu.")
            } catch (e: Exception) {
                pvpCaiu(gen, "A conexão com o amigo caiu.")
            }
        }.apply { isDaemon = true }.start()
        pvpHandler.post {
            if (gen != pvpGeracao) return@post
            modo = Modo.PVP
            pvpConexaoPerdida = false
            pvpProntoEu = false; pvpProntoAmigo = false
            pvpDenovoEu = false; pvpDenovoAmigo = false
            pvpPausaAmigo = false
            pvpSelAmigo = outroLutador(selJogador)
            pvpSkinAmigo = 1
            pvpTimeAmigo.clear(); pvpSkinsAmigo.clear()
            equipeJogador.clear(); equipeSkinsJogador.clear()
            selFase = 0
            selCpu = pvpSelAmigo
            pvpStatus = "Conectado!"
            tela = Tela.SELECAO
            pvpEnviarSelecao()
            somMenu("confirmar")
        }
    }

    private fun pvpCaiu(gen: Int, motivo: String) {
        if (gen != pvpGeracao) return
        pvpHandler.post {
            if (gen != pvpGeracao) return@post
            val estavaJogando = tela == Tela.LUTA ||
                tela == Tela.SELECAO
            pvpFecharConexao(avisar = false)
            if (estavaJogando) {
                // Pausa com aviso; o botao volta pro menu
                pvpConexaoPerdida = true
                somMenu("erro")
                pvpMotivoPerda = motivo
            } else if (tela == Tela.PVP) {
                pvpStatus = motivo + " Toque em CANCELAR e " +
                    "tente de novo."
            }
        }
    }

    private fun csvDe(lista: List<Int>): String =
        if (lista.isEmpty()) "-" else lista.joinToString(",")

    private fun listaDeCsv(texto: String?): MutableList<Int> {
        val lista = mutableListOf<Int>()
        if (texto.isNullOrEmpty() || texto == "-") return lista
        for (parte in texto.split(",")) {
            val v = parte.toIntOrNull() ?: continue
            lista.add(v)
        }
        return lista
    }

    /** Meu time confirmado + cursor atual pro amigo (v2). */
    private fun pvpEnviarSelecao() {
        pvpEnviar("SEL " + if (pvpProntoEu) "1" else "0" +
            " $selJogador ${skinEscolhida[selJogador]} " +
            csvDe(equipeJogador) + " " +
            csvDe(equipeSkinsJogador))
    }

    private fun pvpEnviarStart() {
        pvpEnviar("START $formatoN $pvpCenario " +
            "$pvpTempoRound " + csvDe(pvpTimeP1) + " " +
            csvDe(pvpSkinsP1) + " " + csvDe(pvpTimeP2) + " " +
            csvDe(pvpSkinsP2))
    }

    /** Host: os dois prontos com os times cheios, ele decide
     *  cenario e tempo (opcoes dele) e manda comecar. */
    private fun pvpHostComecar() {
        pvpTimeP1.clear(); pvpTimeP1.addAll(equipeJogador)
        pvpSkinsP1.clear()
        pvpSkinsP1.addAll(equipeSkinsJogador)
        pvpTimeP2.clear(); pvpTimeP2.addAll(pvpTimeAmigo)
        pvpSkinsP2.clear(); pvpSkinsP2.addAll(pvpSkinsAmigo)
        pvpSelP1 = pvpTimeP1.firstOrNull() ?: 0
        pvpSkinP1 = pvpSkinsP1.firstOrNull() ?: 1
        pvpSelP2 = pvpTimeP2.firstOrNull() ?: 1
        pvpSkinP2 = pvpSkinsP2.firstOrNull() ?: 1
        pvpCenario = if (cenarioOpcao == 0) Random.nextInt(1, 4)
            else cenarioOpcao
        pvpTempoRound = tempoRound
        pvpProntoEu = false; pvpProntoAmigo = false
        pvpEnviarStart()
        comecarPartida(comVs = true)
    }

    private fun pvpProcessarMensagens() {
        while (true) {
            val linha = pvpMensagens.poll() ?: break
            try {
                val partes = linha.split(" ")
                when (partes[0]) {
                    "HELLO" -> {
                        // Formato do host manda: convidado adota
                        // (e recomeca a montar o time se mudou)
                        val formatoAmigo = partes.getOrNull(2)
                            ?.toIntOrNull()?.coerceIn(1, 3)
                        if (!pvpHost && formatoAmigo != null &&
                            formatoAmigo != formatoN) {
                            formatoN = formatoAmigo
                            equipeJogador.clear()
                            equipeSkinsJogador.clear()
                            pvpProntoEu = false
                            pvpEnviarSelecao()
                        }
                    }
                    "SEL" -> {
                        // SEL pronto cursor skinCursor time skins
                        pvpProntoAmigo = partes.getOrNull(1) == "1"
                        val idx = (partes.getOrNull(2)
                            ?.toIntOrNull() ?: 1)
                            .coerceIn(0, LUTADORES.size - 1)
                        pvpSelAmigo = idx
                        pvpSkinAmigo = (partes.getOrNull(3)
                            ?.toIntOrNull() ?: 1).coerceIn(
                            1, 1)
                        val time = listaDeCsv(partes.getOrNull(4))
                            .map { it.coerceIn(0,
                                LUTADORES.size - 1) }
                            .take(formatoN)
                        val skins = listaDeCsv(partes.getOrNull(5))
                        pvpTimeAmigo.clear()
                        pvpTimeAmigo.addAll(time)
                        pvpSkinsAmigo.clear()
                        for ((i, lut) in time.withIndex())
                            pvpSkinsAmigo.add(
                                (skins.getOrNull(i) ?: 1).coerceIn(
                                    1, 1))
                        if (tela == Tela.SELECAO) selCpu = idx
                    }
                    "START" -> if (!pvpHost) {
                        // START formato cenario tempo P1 skinsP1
                        //       P2 skinsP2 (host autoritativo)
                        formatoN = (partes.getOrNull(1)
                            ?.toIntOrNull() ?: formatoN)
                            .coerceIn(1, 3)
                        pvpCenario = (partes.getOrNull(2)
                            ?.toIntOrNull() ?: 1).coerceIn(1, 3)
                        // 999 = tempo infinito (0.30.5), o
                        // host manda e os dois mostram infinito
                        pvpTempoRound = (partes.getOrNull(3)
                            ?.toIntOrNull() ?: 60)
                            .coerceIn(10, TEMPO_INFINITO)
                        fun lerTime(csv: String?,
                                skinsCsv: String?):
                                Pair<MutableList<Int>,
                                    MutableList<Int>> {
                            val time = listaDeCsv(csv).map {
                                it.coerceIn(0,
                                    LUTADORES.size - 1) }
                                .take(formatoN).toMutableList()
                            val skinsBrutas = listaDeCsv(skinsCsv)
                            val skins = mutableListOf<Int>()
                            for ((i, lut) in time.withIndex())
                                skins.add((skinsBrutas
                                    .getOrNull(i) ?: 1).coerceIn(1, 1))
                            return time to skins
                        }
                        val (t1, s1) = lerTime(partes.getOrNull(4),
                            partes.getOrNull(5))
                        val (t2, s2) = lerTime(partes.getOrNull(6),
                            partes.getOrNull(7))
                        pvpTimeP1.clear(); pvpTimeP1.addAll(t1)
                        pvpSkinsP1.clear(); pvpSkinsP1.addAll(s1)
                        pvpTimeP2.clear(); pvpTimeP2.addAll(t2)
                        pvpSkinsP2.clear(); pvpSkinsP2.addAll(s2)
                        pvpSelP1 = t1.firstOrNull() ?: 0
                        pvpSkinP1 = s1.firstOrNull() ?: 1
                        pvpSelP2 = t2.firstOrNull() ?: 1
                        pvpSkinP2 = s2.firstOrNull() ?: 1
                        pvpProntoEu = false; pvpProntoAmigo = false
                        // 1a partida (veio da selecao) tem VS;
                        // revanche (fase 3) entra direto
                        comecarPartida(comVs = tela == Tela.SELECAO)
                    }
                    "PAUSA" -> pvpPausaAmigo =
                        partes.getOrNull(1) == "1"
                    "DENOVO" -> {
                        pvpDenovoAmigo =
                            partes.getOrNull(1) == "1"
                        if (pvpHost && pvpDenovoEu &&
                            pvpDenovoAmigo && tela == Tela.LUTA &&
                            fase == 3) {
                            // Revanche: os dois apertaram DENOVO,
                            // mesmos times/formato no START
                            pvpEnviarStart()
                            comecarPartida()
                        }
                    }
                    "SAIR" -> {
                        val estavaJogando = tela == Tela.LUTA ||
                            tela == Tela.SELECAO
                        pvpFecharConexao(avisar = false)
                        if (estavaJogando) {
                            pvpConexaoPerdida = true
                            pvpMotivoPerda =
                                "O amigo saiu da partida."
                        }
                    }
                    else -> { } // desconhecidas: ignora
                }
            } catch (e: Exception) { }
        }
    }

    /** Rede no loop do jogo (thread da tela): selecao, snapshot
     *  do host e comandos do convidado. */
    private fun pvpAtualizarRede(dt: Float) {
        pvpProcessarMensagens()
        if (!pvpConectado) return
        if (tela == Tela.SELECAO) {
            pvpSelT -= dt
            if (pvpSelT <= 0f) {
                pvpSelT = 0.5f
                pvpEnviarSelecao()
            }
            if (pvpHost && pvpProntoEu && pvpProntoAmigo &&
                equipeJogador.size >= formatoN &&
                pvpTimeAmigo.size >= formatoN &&
                !pvpConexaoPerdida) {
                pvpHostComecar()
            }
        } else if (tela == Tela.LUTA) {
            if (pvpHost) {
                pvpSnapshotT -= dt
                if (pvpSnapshotT <= 0f) {
                    pvpSnapshotT = 1f / 30f
                    pvpEnviar(pvpMontarSnapshot())
                }
            } else {
                val snapshot = pvpSnapshotPendente
                if (snapshot != null) {
                    pvpSnapshotPendente = null
                    pvpAplicarSnapshot(snapshot)
                }
                pvpInputT -= dt
                val bits = pvpBitsLocais()
                if (bits != pvpUltimoInput || pvpInputT <= 0f) {
                    pvpUltimoInput = bits
                    pvpInputT = 0.1f
                    pvpEnviar("INPUT $bits")
                }
            }
        }
    }

    private fun pvpBitsLocais(): Int {
        var bits = 0
        if (apertados.contains("esq")) bits = bits or 1
        if (apertados.contains("dir")) bits = bits or 2
        if (apertados.contains("cima")) bits = bits or 4
        if (apertados.contains("baixo")) bits = bits or 8
        return bits
    }

    private fun pvpDirsDoBits(bits: Int): Set<String> {
        val dirs = mutableSetOf<String>()
        if (bits and 1 != 0) dirs.add("esq")
        if (bits and 2 != 0) dirs.add("dir")
        if (bits and 4 != 0) dirs.add("cima")
        if (bits and 8 != 0) dirs.add("baixo")
        return dirs
    }

    /** Host aplica o golpe do amigo assim que couber (livre ou
     *  na janela de cancelamento), com buffer curto igual ao
     *  do jogador local. Simples e honesto: sem rollback. */
    private fun pvpAplicarAcoesRemotas(dt: Float) {
        if (pvpBufferRemotoT > 0f) {
            pvpBufferRemotoT -= dt
            if (pvpBufferRemotoT <= 0f) pvpBufferRemotoTipo = 0
        }
        while (true) {
            val tipo = pvpAcoesRemotas.poll() ?: break
            if (tipo in 1..8) {
                pvpBufferRemotoTipo = tipo
                pvpBufferRemotoT = 8f / 60f // buffer unico 8f (0.22.0)
            }
        }
        val tipo = pvpBufferRemotoTipo
        if (tipo > 0 && fase == 1 &&
            (!j2.ocupado() || podeCancelar(j2, tipo))) {
            pvpBufferRemotoTipo = 0; pvpBufferRemotoT = 0f
            atacar(j2, tipo, forcado = true)
        }
    }

    private fun pvpCodificarLutador(l: Lutador): String {
        fun b(v: Boolean) = if (v) "1" else "0"
        return listOf(
            LUTADORES.indexOf(l.def).toString(), l.skin.toString(),
            l.x.toString(), l.y.toString(), l.vx.toString(),
            l.vy.toString(), l.virado.toString(), l.vida.toString(),
            l.energia.toString(), l.andando.toString(),
            b(l.agachado), b(l.defendendo), l.ataque.toString(),
            l.ataqueT.toString(), l.ataqueDur.toString(),
            l.hitstun.toString(), l.blockstun.toString(),
            b(l.caido), l.vitorias.toString(), l.piscar.toString(),
            l.lagT.toString(), l.invulnT.toString(),
            l.dancaT.toString(), l.escudoT.toString(),
            l.overclockT.toString(), l.dashT.toString(),
            l.dashDir.toString(), b(l.correndo),
            l.agachamento.toString(), l.puloPreT.toString(),
            l.impulsoT.toString(), l.pousoT.toString(),
            l.pousoForca.toString(), l.reacaoT.toString(),
            l.reacaoDur.toString(), l.reacaoTipo.toString(),
            l.reacaoForca.toString(), l.bloqueioT.toString(),
            l.recuoT.toString(), l.caidoT.toString(),
            l.levantarT.toString(), l.ataqueStartup.toString(),
            l.ataqueAtivoT.toString(),
            l.ataqueRecuperacao.toString(), b(l.jaAcertou),
            b(l.puloCortado), b(l.puloCorrida),
            l.pousoRecuperacao.toString(), b(l.ataqueConectou),
            b(l.assombrado), l.estiloIdx.toString(),
            // 0.29.0 aditivo: etapa/rotulo das garras (convidado
            // antigo ignora; host antigo nao manda e assume 0)
            l.garraEtapa.toString(), b(l.golpeBaixo),
            b(l.garraLanca),
            // 0.30.0 aditivo: contra/costas/flags de estilo
            l.contraT.toString(), l.costasT.toString(),
            b(l.golpeAgarrao), b(l.golpeDerruba),
            b(l.golpeTrocaLado)
        ).joinToString(",")
    }

    private fun pvpMontarSnapshot(): String {
        val vencedorIdx = when (vencedorRound) {
            j1 -> 0; j2 -> 1; else -> -1
        }
        val projeteisTxt = if (projeteis.isEmpty()) "-"
            else projeteis.joinToString(";") { pr ->
                var flags = 0
                if (pr.folhaTech) flags = flags or 1
                if (pr.notaMusical) flags = flags or 2
                if (pr.raioCibernetico) flags = flags or 4
                if (pr.chamaTrevas) flags = flags or 8
                if (pr.punhoSismico) flags = flags or 16
                if (pr.forte) flags = flags or 32
                "${pr.x},${pr.y},${pr.vx},${pr.dono},${pr.dano},$flags"
            }
        val pausa = if (pausado || pvpPausaAmigo) 1 else 0
        return "SNAP|$fase|$timer|$round|$cenario|$pausa|$tremor|" +
            "$comboHits|$comboT|$comboTextoT|$vencedorIdx|$anuncio|" +
            pvpCodificarLutador(j1) + "|" +
            pvpCodificarLutador(j2) + "|" + projeteisTxt + "|" +
            "$avisoAssombradoT;$avisoAssombradoTexto|" +
            // v2: estado da eliminacao (chips/vitoria do guest)
            "$idxEquipeJogador,$idxEquipeCpu," +
            "$equipeVencedora,$formatoN" +
            // 0.27.0 aditivo: lado do combo (host antigo nao
            // manda, convidado novo assume 0; convidado antigo
            // ignora o campo extra)
            "|$comboLado"
    }

    private fun pvpAplicarLutador(atual: Lutador, texto: String,
            lado: Int): Lutador {
        val v = texto.split(",")
        fun f(i: Int) = v[i].toFloat()
        fun b(i: Int) = v[i] == "1"
        val defIdx = v[0].toInt().coerceIn(0, LUTADORES.size - 1)
        val skin = v[1].toInt().coerceIn(
            1, 1)
        val l = if (atual.def != LUTADORES[defIdx] ||
            atual.skin != skin) {
            Lutador(LUTADORES[defIdx], f(2), lado, skin)
        } else atual
        val xAntesSnap = l.x
        l.x = f(2); l.y = f(3); l.vx = f(4); l.vy = f(5)
        l.virado = v[6].toInt(); l.vida = f(7); l.energia = f(8)
        l.andando = v[9].toInt(); l.agachado = b(10)
        l.defendendo = b(11); l.ataque = v[12].toInt()
        l.ataqueT = f(13); l.ataqueDur = f(14)
        l.hitstun = f(15); l.blockstun = f(16); l.caido = b(17)
        l.vitorias = v[18].toInt(); l.piscar = f(19)
        l.lagT = f(20); l.invulnT = f(21); l.dancaT = f(22)
        l.escudoT = f(23); l.overclockT = f(24); l.dashT = f(25)
        l.dashDir = v[26].toInt(); l.correndo = b(27)
        l.agachamento = f(28); l.puloPreT = f(29)
        l.impulsoT = f(30); l.pousoT = f(31); l.pousoForca = f(32)
        l.reacaoT = f(33); l.reacaoDur = f(34)
        l.reacaoTipo = v[35].toInt(); l.reacaoForca = f(36)
        l.bloqueioT = f(37); l.recuoT = f(38); l.caidoT = f(39)
        l.levantarT = f(40); l.ataqueStartup = f(41)
        l.ataqueAtivoT = f(42); l.ataqueRecuperacao = f(43)
        l.jaAcertou = b(44); l.puloCortado = b(45)
        l.puloCorrida = b(46); l.pousoRecuperacao = f(47)
        l.ataqueConectou = b(48)
        // Convidado: fase do passo pelo deslocamento entre
        // snapshots (protocolo intacto, sem campo novo); salto
        // grande = teleporte/round novo, nao gira o ciclo
        val dxSnap = l.x - xAntesSnap
        if (l === atual && abs(dxSnap) < 60f && l.noChao() &&
            (l.andando != 0 || l.correndo || l.dashT > 0f))
            avancarPasso(l, dxSnap,
                correndo = l.correndo || l.dashT > 0f)
        // Assombrado no PvP: identidade, vida propria e estilo
        // copiado vem do host (a troca de estilo e dele)
        if (v.size > 50 && b(49)) {
            l.assombrado = true
            l.vidaMaxPropria = 110f
            l.estiloIdx = v[50].toInt().coerceIn(0, ASSOMBRADO_IDX - 1)
        }
        if (v.size > 53) {
            l.garraEtapa = v[51].toInt().coerceIn(0, 3)
            l.golpeBaixo = b(52); l.garraLanca = b(53)
        }
        if (v.size > 58) {
            l.contraT = f(54); l.costasT = f(55)
            l.golpeAgarrao = b(56); l.golpeDerruba = b(57)
            l.golpeTrocaLado = b(58)
        }
        return l
    }

    /** Sons locais do convidado PvP (0.9.29) inferidos das
     *  transicoes do snapshot, sem mudar o protocolo: golpe
     *  que comeca (whoosh/especial/unico/taunt), dash, pulo,
     *  pouso, passos da corrida, acerto/defesa (queda de vida
     *  / blockstun) e anuncios (pronto/lutem/KO). O meu
     *  lutador (j2) soa cheio, o do amigo (j1) mais baixo. */
    private fun pvpSonsDoSnapshot() {
        fun somGolpe(l: Lutador, anterior: Int) {
            if (l.ataque == anterior || l.ataque == 0) return
            when (l.ataque) {
                1 -> somLutador(l, "soco")
                2 -> somLutador(l, "chute")
                3, 5 -> somLutador(l, "especial",
                    if (l.ataque == 5) 1f else 0.7f)
                4 -> somLutador(l, "taunt")
                6 -> somLutador(l, "unico")
                7 -> somLutador(l, "especial", 0.65f)
                8 -> somLutador(l, "dash", 0.65f)
            }
        }
        fun somMovimento(l: Lutador, yAnterior: Float,
                dashAnterior: Float, passoT: Float): Float {
            if (dashAnterior <= 0f && l.dashT > 0f)
                somLutador(l, "dash")
            if (yAnterior >= 0f) {
                if (yAnterior <= 0.5f && l.y > 4f)
                    somLutador(l, "pulo")
                else if (yAnterior > 4f && l.y <= 0.5f)
                    somLutador(l, "pouso", 0.6f)
            }
            // Passos da corrida no ritmo do personagem
            // (snapshot chega ~30x/s)
            var t = passoT
            if (l.correndo && l.noChao() && fase == 1) {
                t -= 1f / 30f
                if (t <= 0f) {
                    t = 3.4f / movimentoPers(l.def).correrFreq
                    somLutador(l, "passo")
                }
            } else t = 0f
            return t
        }
        if (pvpSomAtaque1 >= 0) {
            somGolpe(j1, pvpSomAtaque1)
            somGolpe(j2, pvpSomAtaque2)
            // Acerto/defesa: vida caiu desde o ultimo snapshot
            if (pvpVidaAnterior1 >= 0f &&
                j1.vida < pvpVidaAnterior1 - 0.5f) {
                val queda = pvpVidaAnterior1 - j1.vida
                if (j1.blockstun > 0f || queda <= 1.05f)
                    somLutador(j1, "defesa", 0.5f)
                else somLutador(j2, "acerto",
                    (queda / 16f).coerceIn(0.15f, 1f))
            }
            if (pvpVidaAnterior2 >= 0f &&
                j2.vida < pvpVidaAnterior2 - 0.5f) {
                val queda = pvpVidaAnterior2 - j2.vida
                if (j2.blockstun > 0f || queda <= 1.05f)
                    somLutador(j2, "defesa", 0.5f)
                else somLutador(j1, "acerto",
                    (queda / 16f).coerceIn(0.15f, 1f))
            }
            if (anuncio != pvpSomAnuncio) {
                when {
                    anuncio == "LUTEM!" -> somMenu("lutem")
                    anuncio == "K.O.!" ||
                        anuncio == "TEMPO ESGOTADO" ->
                        somMenu("ko")
                    anuncio.startsWith("ROUND") ||
                        anuncio == "TREINO" -> somMenu("pronto")
                }
            }
        }
        pvpSomPasso1 = somMovimento(j1, pvpSomY1,
            pvpSomDash1, pvpSomPasso1)
        pvpSomPasso2 = somMovimento(j2, pvpSomY2,
            pvpSomDash2, pvpSomPasso2)
        pvpSomAtaque1 = j1.ataque; pvpSomAtaque2 = j2.ataque
        pvpSomY1 = j1.y; pvpSomY2 = j2.y
        pvpSomDash1 = j1.dashT; pvpSomDash2 = j2.dashT
        pvpSomFase = fase; pvpSomAnuncio = anuncio
    }

    /** Convidado aplica o estado que o host mandou. Particulas
     *  de impacto sao locais (faísca quando a vida cai). */
    private fun pvpAplicarSnapshot(linha: String) {
        try {
            val campos = linha.split("|")
            if (campos.size < 15) return
            fase = campos[1].toInt()
            timer = campos[2].toFloat()
            round = campos[3].toInt()
            cenario = campos[4].toInt().coerceIn(1, 3)
            pvpPausaAmigo = campos[5] == "1" && !pausado
            tremer(campos[6].toFloat(), 1, 0.20f) // shake do host
            comboHits = campos[7].toInt()
            comboLado = campos.getOrNull(17)?.toIntOrNull() ?: 0
            comboT = campos[8].toFloat()
            comboTextoT = campos[9].toFloat()
            vencedorRound = when (campos[10].toInt()) {
                0 -> j1; 1 -> j2; else -> null
            }
            anuncio = campos[11]
            j1 = pvpAplicarLutador(j1, campos[12], 0)
            j2 = pvpAplicarLutador(j2, campos[13], 1)
            if (vencedorRound != null && campos[10].toInt() == 0)
                vencedorRound = j1
            if (vencedorRound != null && campos[10].toInt() == 1)
                vencedorRound = j2
            // v2: estado da eliminacao vindo do host
            val elimTxt = campos.getOrNull(16)
            if (elimTxt != null) {
                val ev = elimTxt.split(",")
                idxEquipeJogador = ev.getOrNull(0)
                    ?.toIntOrNull() ?: idxEquipeJogador
                idxEquipeCpu = ev.getOrNull(1)?.toIntOrNull()
                    ?: idxEquipeCpu
                equipeVencedora = ev.getOrNull(2)?.toIntOrNull()
                    ?: equipeVencedora
                formatoN = (ev.getOrNull(3)?.toIntOrNull()
                    ?: formatoN).coerceIn(1, 3)
            }
            // Aviso de troca de estilo do Assombrado (host manda)
            val avisoTxt = campos.getOrNull(15)
            if (avisoTxt != null) {
                val partesAviso = avisoTxt.split(";", limit = 2)
                avisoAssombradoT = partesAviso[0].toFloat()
                avisoAssombradoTexto = partesAviso.getOrNull(1) ?: ""
            }
            projeteis.clear()
            val projeteisTxt = campos[14]
            if (projeteisTxt != "-") {
                for (item in projeteisTxt.split(";")) {
                    val v = item.split(",")
                    val flags = v[5].toInt()
                    projeteis.add(Projetil(v[0].toFloat(),
                        v[1].toFloat(), v[2].toFloat(),
                        v[3].toInt(), v[4].toFloat(),
                        folhaTech = flags and 1 != 0,
                        notaMusical = flags and 2 != 0,
                        raioCibernetico = flags and 4 != 0,
                        chamaTrevas = flags and 8 != 0,
                        punhoSismico = flags and 16 != 0,
                        forte = flags and 32 != 0))
                }
            }
            // Convidado: impacto local na BORDA do corpo virada
            // pro atacante (0.25.0), nao no centro/no ar.
            fun impactoConvidado(alvo: Lutador, atacante: Lutador) {
                val hurt = caixaHurtMundo(alvo)
                val cx = if (atacante.x < alvo.x) hurt.left
                    else hurt.right
                val cy = hurt.top + hurt.height() * 0.36f
                impactoEfeitos(cx, cy, atacante.virado,
                    atacante.def.aura, 0.95f)
                faiscasImpacto(cx, cy, atacante.virado,
                    atacante.def.aura)
                alvo.flashImpactoT = 1f / 60f
            }
            if (pvpVidaAnterior1 >= 0f &&
                j1.vida < pvpVidaAnterior1 - 0.5f)
                impactoConvidado(j1, j2)
            if (pvpVidaAnterior2 >= 0f &&
                j2.vida < pvpVidaAnterior2 - 0.5f)
                impactoConvidado(j2, j1)
            pvpSonsDoSnapshot()
            pvpVidaAnterior1 = j1.vida
            pvpVidaAnterior2 = j2.vida
        } catch (e: Exception) { }
    }

    // ---------------- desenho ----------------

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val escala = min(width / VW, height / VH)
        val ox = (width - VW * escala) / 2f
        val oy = (height - VH * escala) / 2f
        canvas.drawColor(Color.rgb(5, 3, 10))
        // Tela cheia adaptavel (0.12.0): em celular mais largo
        // ou mais alto que 16:9, o fundo do jogo se estende
        // ate as bordas (cenario na luta, grade+chamas nas
        // telas) em vez de faixa preta. A area de jogo 960x540
        // continua inteira e centrada: nada de HUD/controle
        // cortado em nenhum smartphone.
        if (width > 0 && height > 0) {
            val escalaFundo = max(width / VW, height / VH)
            if (escalaFundo > escala + 0.001f &&
                tela != Tela.SPLASH) {
                canvas.save()
                canvas.translate(width / 2f, height / 2f)
                canvas.scale(escalaFundo, escalaFundo)
                canvas.translate(-VW / 2f, -VH / 2f)
                if (tela == Tela.LUTA || tela == Tela.ATTRACT ||
                    tela == Tela.ENDING) {
                    val bmpFundo = obterCenario()
                    if (bmpFundo != null) {
                        p.isFilterBitmap = false // cenario pixel: nearest
                        p.colorFilter = null
                        canvas.drawBitmap(bmpFundo, null,
                            RectF(0f, 0f, VW, VH), p)
                    } else desenharGrade(canvas)
                    p.color = Color.argb(125, 5, 3, 10)
                    canvas.drawRect(0f, 0f, VW, VH, p)
                } else {
                    desenharFundoMenu(canvas)
                    p.color = Color.argb(90, 5, 3, 10)
                    canvas.drawRect(0f, 0f, VW, VH, p)
                }
                canvas.restore()
            }
        }
        canvas.save()
        canvas.translate(ox, oy)
        canvas.scale(escala, escala)
        if (tremor > 0f && tremorT > 0f) {
            // Shake deterministico (0.23.0): oscila no sentido do
            // golpe e decai com tremorT; offset quantizado em
            // degraus de 2px (pixel nao treme borrado)
            val decaimento = (tremorT / tremorDur).coerceIn(0f, 1f)
            val osc = sin(tremorT * 95f) * tremor * decaimento
            val shakeX = (tremorDir * osc / 2f).roundToInt() * 2f
            val shakeY = (cos(tremorT * 113f) * tremor * 0.45f *
                decaimento / 2f).roundToInt() * 2f
            canvas.translate(shakeX, shakeY)
        }
        botoes.clear()
        if (tela != telaDesenhadaAnterior) {
            // Entrada animada dos menus recomeca a cada tela,
            // mesmo nas trocas diretas de `tela`
            telaDesenhadaAnterior = tela
            tempoTela = 0f
        }
        try {
        when (tela) {
            Tela.SPLASH -> desenharSplash(canvas)
            Tela.INTRO -> desenharIntro(canvas)
            Tela.TITULO -> desenharTitulo(canvas)
            Tela.MENU -> desenharMenu(canvas)
            Tela.FORMATO -> desenharFormato(canvas)
            Tela.SELECAO -> desenharSelecao(canvas)
            Tela.OPCOES -> desenharOpcoes(canvas)
            Tela.CREDITOS -> desenharCreditos(canvas)
            Tela.PVP -> desenharPvp(canvas)
            Tela.LUTA -> desenharLuta(canvas)
            Tela.ATTRACT -> desenharLuta(canvas)
            Tela.PONTUACOES -> desenharPontuacoes(canvas)
            Tela.ENDING -> desenharEnding(canvas)
        }
        } catch (e: Throwable) { registrarErroQuadro(e) }
        canvas.restore()
        // Moldura roxa fina na area de jogo quando a tela do
        // aparelho nao e 16:9 (fecha o visual de fliperama)
        if (width > 0 && height > 0 &&
            (ox > 1f || oy > 1f)) {
            p.style = Paint.Style.STROKE
            p.strokeWidth = 3f
            p.color = Color.argb(150, 139, 92, 246)
            canvas.drawRect(ox, oy, ox + VW * escala,
                oy + VH * escala, p)
            p.style = Paint.Style.FILL
        }
    }

    private fun texto(c: Canvas, s: String, x: Float, y: Float, tam: Float, cor: Int,
                      alinhamento: Paint.Align = Paint.Align.CENTER, negrito: Boolean = true) {
        p.style = Paint.Style.FILL
        p.color = cor
        p.textSize = tam
        p.textAlign = alinhamento
        p.typeface = if (negrito) Typeface.DEFAULT_BOLD else Typeface.DEFAULT
        p.setShadowLayer(4f, 2f, 2f, Color.BLACK)
        c.drawText(s, x, y, p)
        p.clearShadowLayer()
    }

    private fun caixa(c: Canvas, r: RectF, fundo: Int, borda: Int, raio: Float = 12f) {
        p.style = Paint.Style.FILL; p.color = fundo
        c.drawRoundRect(r, raio, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f; p.color = borda
        c.drawRoundRect(r, raio, raio, p)
        p.style = Paint.Style.FILL
    }

    /** Entrada suave escalonada dos menus (0.18.0): 0..1 com
     *  atraso por item, a partir do tempo na tela. */
    private fun entradaMenu(atraso: Float): Float {
        val u = ((tempoTela - atraso) / 0.45f).coerceIn(0f, 1f)
        return 1f - (1f - u) * (1f - u) * (1f - u)
    }

    /** Lutador de vitrine dos menus, em cache e com a skin
     *  escolhida (sprites fieis existentes, sem alteracao). */
    private fun lutadorMenu(idx: Int): Lutador {
        while (lutadoresMenu.size <= idx)
            lutadoresMenu.add(Lutador(
                LUTADORES[lutadoresMenu.size], 0f, 0, 1))
        val lut = lutadoresMenu[idx]
        lut.skin = 1
        lut.assombrado = false
        lut.silhuetaVisual = false
        return lut
    }

    /** Fundo moderno dos menus (0.18.0), combinando com a logo
     *  opcao 1: noite escura roxo/vermelho, lua roxa com brilho
     *  limpo, cortes diagonais, silhueta da praca/cidade,
     *  caixas de som do show nas laterais, chao com reflexo e
     *  poeira de luz. SEM lavaredas/chamas nas pontas. */
    private fun desenharFundoMenu(c: Canvas, comLua: Boolean = true) {
        p.shader = null
        p.colorFilter = null
        for (i in 0 until 27) {
            val f = i / 27f
            val onda = sin(f * 3.14159f)
            p.color = Color.rgb(13 + (16 * onda).toInt(),
                8 + (5 * onda).toInt(), 38 - (18 * f).toInt())
            c.drawRect(0f, i * 20f, VW, i * 20f + 21f, p)
        }
        p.style = Paint.Style.FILL
        for (i in 0 until 80) {
            val sx = (i * 173.3f) % VW
            val sy = (i * 97.7f) % 320f
            val alfa = 60 + (110 * (0.5f +
                0.5f * sin(tempoGlobal * 2.2f + i * 1.7f))).toInt()
            p.color = Color.argb(alfa, 230, 235, 255)
            c.drawCircle(sx, sy, if (i % 7 == 0) 2f else 1.3f, p)
        }
        if (comLua) {
            val lx = 806f; val ly = 96f
            p.color = Color.argb(30, 168, 85, 247)
            c.drawCircle(lx, ly, 104f, p)
            p.color = Color.argb(44, 168, 85, 247)
            c.drawCircle(lx, ly, 78f, p)
            p.color = Color.argb(64, 168, 85, 247)
            c.drawCircle(lx, ly, 60f, p)
            p.color = Color.rgb(226, 214, 250)
            c.drawCircle(lx, ly, 46f, p)
            p.color = Color.rgb(196, 178, 232)
            c.drawCircle(lx - 16f, ly - 12f, 11f, p)
            c.drawCircle(lx + 14f, ly + 18f, 9f, p)
            p.color = Color.rgb(206, 192, 240)
            c.drawCircle(lx + 20f, ly - 22f, 7f, p)
        }
        // Cortes diagonais limpos roxo/vermelho
        p.color = Color.argb(72, 124, 58, 237)
        caminhoPainel.reset()
        caminhoPainel.moveTo(560f, -30f); caminhoPainel.lineTo(1010f, -110f)
        caminhoPainel.lineTo(1010f, -78f); caminhoPainel.lineTo(600f, 2f)
        caminhoPainel.close(); c.drawPath(caminhoPainel, p)
        p.color = Color.argb(84, 220, 38, 38)
        caminhoPainel.reset()
        caminhoPainel.moveTo(620f, 14f); caminhoPainel.lineTo(1010f, -58f)
        caminhoPainel.lineTo(1010f, -40f); caminhoPainel.lineTo(650f, 28f)
        caminhoPainel.close(); c.drawPath(caminhoPainel, p)
        p.color = Color.argb(58, 124, 58, 237)
        caminhoPainel.reset()
        caminhoPainel.moveTo(560f, VH); caminhoPainel.lineTo(1010f, 330f)
        caminhoPainel.lineTo(1010f, 392f); caminhoPainel.lineTo(660f, VH)
        caminhoPainel.close(); c.drawPath(caminhoPainel, p)
        p.color = Color.argb(64, 220, 38, 38)
        caminhoPainel.reset()
        caminhoPainel.moveTo(700f, VH); caminhoPainel.lineTo(1010f, 410f)
        caminhoPainel.lineTo(1010f, 438f); caminhoPainel.lineTo(770f, VH)
        caminhoPainel.close(); c.drawPath(caminhoPainel, p)
        // Silhueta da praca/cidade no horizonte
        var bx = -10f
        for (i in 0 until 15) {
            val larg = 52f + (i * 37) % 46
            val alt = 46f + (i * 53) % 86
            p.color = Color.rgb(9, 6, 24)
            c.drawRect(bx, 452f - alt, bx + larg, 452f, p)
            p.color = Color.argb(90, 250, 204, 21)
            for (j in 0 until 3) {
                val wx = bx + 8f + (j * 17 + i * 7) % max(10f, larg - 16f)
                val wy = 452f - alt + 10f +
                    (j * 23 + i * 11) % max(12f, alt - 22f)
                c.drawRect(wx, wy, wx + 4f, wy + 6f, p)
            }
            bx += larg + 6f
        }
        // Caixas de som do show nas laterais (silhueta)
        for (lado in 0..1) {
            val sx = if (lado == 0) 18f else 884f
            for (j in 0 until 3) {
                val sy = 330f + j * 42f
                retTemp.set(sx, sy, sx + 58f, sy + 38f)
                p.color = Color.rgb(12, 10, 26)
                c.drawRoundRect(retTemp, 5f, 5f, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 2f
                p.color = Color.rgb(70, 54, 110)
                c.drawRoundRect(retTemp, 5f, 5f, p)
                c.drawCircle(sx + 29f, sy + 19f, 12f, p)
                p.style = Paint.Style.FILL
                p.color = Color.rgb(48, 38, 78)
                c.drawCircle(sx + 29f, sy + 19f, 5f, p)
            }
        }
        // Chao da praca com reflexo luar/roxo/vermelho
        p.color = Color.rgb(16, 12, 32)
        c.drawRect(0f, 452f, VW, VH, p)
        p.color = Color.argb(170, 168, 85, 247)
        c.drawRect(0f, 452f, VW, 455f, p)
        p.strokeWidth = 2f
        for (i in 0 until 16) {
            val y = 462f + (i * 29) % 72
            val x0 = (i * 211f) % 900f
            val comp = 40f + (i * 47) % 130
            p.color = when (i % 4) {
                0 -> Color.argb(52, 168, 85, 247)
                1 -> Color.argb(52, 239, 68, 68)
                2 -> Color.argb(44, 250, 204, 21)
                else -> Color.argb(44, 200, 210, 255)
            }
            c.drawLine(x0, y, x0 + comp, y, p)
        }
        // Poeira de luz subindo devagar (nao e chama)
        for (i in 0 until 24) {
            val ciclo = (tempoGlobal * 0.03f + i * 0.137f) % 1f
            val px = (i * 137.5f) % VW +
                sin(tempoGlobal * 0.8f + i * 1.9f) * 10f
            val py = 510f - ciclo * 450f
            p.color = if (i % 4 == 0)
                Color.argb(110, 250, 204, 21)
            else Color.argb(90, 216, 180, 254)
            c.drawCircle(px, py, 2f, p)
        }
    }

    /** Painel inclinado limpo dos menus (0.18.0): sombra,
     *  faixa superior roxa, corte vermelho no destaque,
     *  acento esquerdo e borda dourada pulsante no destaque
     *  (roxa nos demais). Sem chamas nas pontas. */
    private fun painelInclinado(c: Canvas, esq: Float, topo: Float,
            dir: Float, base: Float, destaque: Boolean,
            inclinacao: Float = 18f) {
        p.style = Paint.Style.FILL
        p.color = Color.argb(130, 0, 0, 0)
        caminhoPainelEm(esq, topo, dir, base, inclinacao, 4f, 5f)
        c.drawPath(caminhoPainel, p)
        p.color = if (destaque) Color.rgb(52, 20, 98)
            else Color.argb(232, 16, 12, 34)
        caminhoPainelEm(esq, topo, dir, base, inclinacao, 0f, 0f)
        c.drawPath(caminhoPainel, p)
        // Faixa superior roxa (luz do painel)
        val altFaixa = (base - topo) * 0.42f
        caminhoPainel.reset()
        caminhoPainel.moveTo(esq + inclinacao, topo)
        caminhoPainel.lineTo(dir, topo)
        caminhoPainel.lineTo(dir - inclinacao * 0.35f, topo + altFaixa)
        caminhoPainel.lineTo(esq + inclinacao * 0.65f, topo + altFaixa)
        caminhoPainel.close()
        p.color = if (destaque) Color.argb(150, 124, 58, 237)
            else Color.argb(70, 88, 48, 150)
        c.drawPath(caminhoPainel, p)
        if (destaque) {
            // Corte vermelho limpo na ponta direita
            caminhoPainel.reset()
            caminhoPainel.moveTo(dir - 52f, topo)
            caminhoPainel.lineTo(dir, topo)
            caminhoPainel.lineTo(dir - inclinacao, base)
            caminhoPainel.lineTo(dir - 52f - inclinacao, base)
            caminhoPainel.close()
            p.color = Color.argb(120, 220, 38, 38)
            c.drawPath(caminhoPainel, p)
        }
        // Acento esquerdo
        caminhoPainel.reset()
        caminhoPainel.moveTo(esq + inclinacao, topo)
        caminhoPainel.lineTo(esq + inclinacao + 7f, topo)
        caminhoPainel.lineTo(esq + 7f, base)
        caminhoPainel.lineTo(esq, base)
        caminhoPainel.close()
        p.color = if (destaque) Color.rgb(250, 204, 21)
            else Color.rgb(198, 44, 52)
        c.drawPath(caminhoPainel, p)
        // Borda (dourada pulsante no destaque)
        caminhoPainelEm(esq, topo, dir, base, inclinacao, 0f, 0f)
        p.style = Paint.Style.STROKE
        p.strokeWidth = if (destaque) 3f else 2f
        p.color = if (destaque) {
            val pulso = 0.5f + 0.5f * sin(tempoGlobal * 4.5f)
            Color.argb((205 + 50 * pulso).toInt(), 250, 204, 21)
        } else Color.argb(200, 139, 92, 246)
        c.drawPath(caminhoPainel, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(110, 255, 255, 255)
        c.drawLine(esq + inclinacao, topo, dir, topo, p)
    }

    private fun caminhoPainelEm(esq: Float, topo: Float,
            dir: Float, base: Float, inclinacao: Float,
            dx: Float, dy: Float) {
        caminhoPainel.reset()
        caminhoPainel.moveTo(esq + inclinacao + dx, topo + dy)
        caminhoPainel.lineTo(dir + dx, topo + dy)
        caminhoPainel.lineTo(dir - inclinacao + dx, base + dy)
        caminhoPainel.lineTo(esq + dx, base + dy)
        caminhoPainel.close()
    }

    /** Texto grande inclinado estilo fighting game atual. */
    private fun textoInclinado(c: Canvas, s: String, x: Float,
            y: Float, tam: Float, cor: Int,
            alinhamento: Paint.Align = Paint.Align.CENTER) {
        c.save()
        c.translate(x, y)
        c.skew(-0.14f, 0f)
        texto(c, s, 0f, 0f, tam, cor, alinhamento)
        c.restore()
    }

    /** Icones limpos desenhados por codigo (menus 0.18.0):
     *  0 arcade, 1 espadas, 2 alvo, 3 trofeu, 4 engrenagem,
     *  5 pessoas, 6 bluetooth, 7 wifi, 8 globo. */
    private fun iconeMenu(c: Canvas, tipo: Int, cx: Float,
            cy: Float, cor: Int, esc: Float = 1f) {
        p.style = Paint.Style.STROKE
        p.strokeWidth = 3f * esc
        p.strokeCap = Paint.Cap.ROUND
        p.color = cor
        when (tipo) {
            0 -> {
                retTemp.set(cx - 13f * esc, cy - 16f * esc,
                    cx + 13f * esc, cy + 16f * esc)
                c.drawRoundRect(retTemp, 4f, 4f, p)
                retTemp.set(cx - 8f * esc, cy - 11f * esc,
                    cx + 8f * esc, cy + 1f * esc)
                c.drawRect(retTemp, p)
                c.drawLine(cx - 6f * esc, cy + 10f * esc,
                    cx - 6f * esc, cy + 5f * esc, p)
                p.style = Paint.Style.FILL
                c.drawCircle(cx - 6f * esc, cy + 4f * esc, 3f * esc, p)
                c.drawCircle(cx + 5f * esc, cy + 9f * esc, 2.6f * esc, p)
            }
            1 -> for (lado in 0..1) {
                val sg = if (lado == 0) -1 else 1
                c.drawLine(cx - 13f * esc * sg, cy - 14f * esc,
                    cx + 10f * esc * sg, cy + 9f * esc, p)
                c.drawLine(cx + 5f * esc * sg, cy + 12f * esc,
                    cx + 13f * esc * sg, cy + 4f * esc, p)
                c.drawLine(cx + 10f * esc * sg, cy + 9f * esc,
                    cx + 14f * esc * sg, cy + 15f * esc, p)
            }
            2 -> {
                c.drawCircle(cx, cy, 15f * esc, p)
                c.drawCircle(cx, cy, 9f * esc, p)
                p.style = Paint.Style.FILL
                c.drawCircle(cx, cy, 3f * esc, p)
            }
            3 -> {
                caminhoPainel.reset()
                caminhoPainel.moveTo(cx - 11f * esc, cy - 14f * esc)
                caminhoPainel.lineTo(cx + 11f * esc, cy - 14f * esc)
                caminhoPainel.lineTo(cx + 8f * esc, cy + 3f * esc)
                caminhoPainel.lineTo(cx - 8f * esc, cy + 3f * esc)
                caminhoPainel.close(); c.drawPath(caminhoPainel, p)
                retTemp.set(cx - 18f * esc, cy - 13f * esc,
                    cx - 6f * esc, cy + 1f * esc)
                c.drawArc(retTemp, 90f, 180f, false, p)
                retTemp.set(cx + 6f * esc, cy - 13f * esc,
                    cx + 18f * esc, cy + 1f * esc)
                c.drawArc(retTemp, 270f, 180f, false, p)
                c.drawLine(cx, cy + 3f * esc, cx, cy + 10f * esc, p)
                c.drawLine(cx - 9f * esc, cy + 15f * esc,
                    cx + 9f * esc, cy + 15f * esc, p)
            }
            4 -> {
                for (k in 0 until 8) {
                    val ang = k * 0.7854f
                    c.drawLine(cx + cos(ang) * 10f * esc,
                        cy + sin(ang) * 10f * esc,
                        cx + cos(ang) * 16f * esc,
                        cy + sin(ang) * 16f * esc, p)
                }
                c.drawCircle(cx, cy, 11f * esc, p)
                p.style = Paint.Style.FILL
                c.drawCircle(cx, cy, 4f * esc, p)
            }
            5 -> {
                c.drawCircle(cx - 9f * esc, cy - 8f * esc, 6f * esc, p)
                c.drawCircle(cx + 9f * esc, cy - 8f * esc, 6f * esc, p)
                c.drawCircle(cx, cy - 10f * esc, 7f * esc, p)
                retTemp.set(cx - 17f * esc, cy - 2f * esc,
                    cx + 17f * esc, cy + 22f * esc)
                c.drawArc(retTemp, 180f, 180f, false, p)
            }
            6 -> {
                c.drawLine(cx, cy - 16f * esc, cx, cy + 16f * esc, p)
                caminhoPainel.reset()
                caminhoPainel.moveTo(cx, cy - 16f * esc)
                caminhoPainel.lineTo(cx + 11f * esc, cy - 8f * esc)
                caminhoPainel.lineTo(cx, cy)
                caminhoPainel.lineTo(cx + 11f * esc, cy + 8f * esc)
                caminhoPainel.lineTo(cx, cy + 16f * esc)
                c.drawPath(caminhoPainel, p)
                c.drawLine(cx - 9f * esc, cy - 9f * esc,
                    cx + 11f * esc, cy + 8f * esc, p)
                c.drawLine(cx - 9f * esc, cy + 9f * esc,
                    cx + 11f * esc, cy - 8f * esc, p)
            }
            7 -> {
                for (k in 0..2) {
                    val rr = 16f - k * 5f
                    retTemp.set(cx - rr * esc, cy - rr * esc + 6f * esc,
                        cx + rr * esc, cy + rr * esc + 6f * esc)
                    c.drawArc(retTemp, 205f, 130f, false, p)
                }
                p.style = Paint.Style.FILL
                c.drawCircle(cx, cy + 12f * esc, 3f * esc, p)
            }
            else -> {
                c.drawCircle(cx, cy, 15f * esc, p)
                retTemp.set(cx - 7f * esc, cy - 15f * esc,
                    cx + 7f * esc, cy + 15f * esc)
                c.drawOval(retTemp, p)
                c.drawLine(cx - 15f * esc, cy, cx + 15f * esc, cy, p)
            }
        }
        p.style = Paint.Style.FILL
        p.strokeCap = Paint.Cap.BUTT
    }

    /** Cabecalho das telas internas: titulo grande inclinado,
     *  filete vermelho/dourado, subtitulo e logo no canto
     *  (logo sem alteracao). */
    private fun cabecalhoMenu(c: Canvas, titulo: String, sub: String) {
        desenharLogoEm(c, 828f, 58f, 84f)
        textoInclinado(c, titulo, 54f, 66f, 48f, Color.WHITE,
            Paint.Align.LEFT)
        caminhoPainel.reset()
        caminhoPainel.moveTo(56f, 82f); caminhoPainel.lineTo(300f, 82f)
        caminhoPainel.lineTo(286f, 92f); caminhoPainel.lineTo(48f, 92f)
        caminhoPainel.close()
        p.color = Color.rgb(220, 38, 38); c.drawPath(caminhoPainel, p)
        caminhoPainel.reset()
        caminhoPainel.moveTo(306f, 82f); caminhoPainel.lineTo(360f, 82f)
        caminhoPainel.lineTo(346f, 92f); caminhoPainel.lineTo(292f, 92f)
        caminhoPainel.close()
        p.color = Color.rgb(250, 204, 21); c.drawPath(caminhoPainel, p)
        texto(c, sub, 56f, 120f, 17f, Color.rgb(200, 180, 230),
            Paint.Align.LEFT, negrito = false)
    }

    /** Botao VOLTAR inclinado padrao dos menus. */
    private fun botaoVoltarMenu(c: Canvas, chave: String,
            cx: Float = 480f, cy: Float = 495f,
            largura: Float = 210f, rotulo: String = "◀  VOLTAR") {
        botoes[chave] = RectF(cx - largura / 2f, cy - 23f,
            cx + largura / 2f, cy + 23f)
        painelInclinado(c, cx - largura / 2f, cy - 23f,
            cx + largura / 2f, cy + 23f, false, 14f)
        textoInclinado(c, rotulo, cx, cy + 8f, 23f, Color.WHITE)
    }

    private fun desenharGrade(c: Canvas) {
        // Cenario de pratica: grade roxa escura (parede + chao)
        val grad = android.graphics.LinearGradient(0f, 0f, 0f, VH,
            Color.rgb(24, 10, 44), Color.rgb(8, 4, 18), android.graphics.Shader.TileMode.CLAMP)
        p.shader = grad
        c.drawRect(0f, 0f, VW, VH, p)
        p.shader = null
        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(90, 139, 92, 246)
        var x = 0f
        while (x <= VW) { c.drawLine(x, 0f, x, CHAO, p); x += 60f }
        var y = 0f
        while (y <= CHAO) { c.drawLine(0f, y, VW, y, p); y += 60f }
        // Chao com perspectiva
        p.color = Color.argb(140, 168, 85, 247)
        p.strokeWidth = 2.5f
        c.drawLine(0f, CHAO, VW, CHAO, p)
        var i = -8
        while (i <= 8) {
            c.drawLine(VW / 2 + i * 60f, CHAO, VW / 2 + i * 150f, VH, p)
            i++
        }
        var j = 1
        while (j <= 3) {
            val yy = CHAO + j * j * 9f
            c.drawLine(0f, yy, VW, yy, p)
            j++
        }
        p.style = Paint.Style.FILL
    }

    /** Logo oficial (asset logo.png 960x373 transparente, titulo
     *  da Opcao 1 aprovada: AQUELA branco brush, GALERA roxo
     *  grande, THE FIGHTING GAME branco, corte vermelho/roxo);
     *  reserva desenhada por codigo nas mesmas cores se faltar. */
    private fun obterLogo(): Bitmap? {
        if (!logoTentou) {
            logoTentou = true
            logoBmp = try {
                context.assets.open("logo.png").use {
                    BitmapFactory.decodeStream(it)
                }
            } catch (e: Throwable) { null } // 0.28.1: incl. OOM
        }
        return logoBmp
    }

    private fun desenharLogoEm(c: Canvas, centroX: Float,
            centroY: Float, altura: Float) {
        val bmp = obterLogo()
        if (bmp == null) {
            // Reserva sem asset: mesma hierarquia/cores da
            // Opcao 1 (AQUELA branco menor, GALERA roxo grande,
            // subtitulo branco, corte vermelho entre as linhas)
            textoInclinado(c, "AQUELA", centroX,
                centroY - altura * 0.18f, altura * 0.24f,
                Color.WHITE)
            p.color = Color.rgb(220, 38, 38)
            c.drawRect(centroX - altura * 0.55f,
                centroY - altura * 0.10f,
                centroX + altura * 0.55f,
                centroY - altura * 0.075f, p)
            textoInclinado(c, "GALERA", centroX,
                centroY + altura * 0.20f, altura * 0.36f,
                Color.rgb(168, 85, 247))
            texto(c, "THE FIGHTING GAME", centroX,
                centroY + altura * 0.38f, altura * 0.11f,
                Color.WHITE)
            return
        }
        // Logo larga (960x373): altura pedida, largura com teto
        // de 880 pra nunca sair da tela (intro/splash grandes)
        var alt = altura
        var largura = alt * bmp.width / bmp.height
        if (largura > 880f) { largura = 880f; alt = largura * bmp.height / bmp.width }
        // Brilho roxo suave atras, sem deformar a logo aprovada
        val pulso = 0.5f + 0.5f * sin(tempoGlobal * 2f)
        p.style = Paint.Style.FILL
        p.color = Color.argb((26 + 18 * pulso).toInt(), 139, 92, 246)
        c.drawOval(RectF(centroX - largura * 0.52f,
            centroY - alt * 0.52f, centroX + largura * 0.52f,
            centroY + alt * 0.52f), p)
        p.isFilterBitmap = true
        p.colorFilter = null
        c.drawBitmap(bmp, null, RectF(centroX - largura / 2f,
            centroY - alt / 2f, centroX + largura / 2f,
            centroY + alt / 2f), p)
    }

    private fun desenharLogo(c: Canvas, centroY: Float, altura: Float) =
        desenharLogoEm(c, 480f, centroY, altura)

    /** Fogo espalhado pela tela inteira: linguas de chama nas bordas
     *  (baixo e laterais) + brasas subindo. Desenhado por codigo,
     *  deterministico pelo tempoGlobal, leve (~90 formas). */
    private fun desenharChamas(c: Canvas, forca: Float = 1f) {
        val t = tempoGlobal
        p.style = Paint.Style.FILL
        // Linguas de chama ao longo da base
        for (i in 0 until 26) {
            val x = i * (VW / 25f)
            val onda = sin(t * 3.1f + i * 1.7f) * 0.5f + sin(t * 5.3f + i * 0.9f) * 0.5f
            val h = (52f + 34f * (0.5f + 0.5f * onda)) * forca
            val larg = 34f
            val caminho = Path()
            caminho.moveTo(x - larg, VH)
            caminho.quadTo(x - larg * 0.4f, VH - h * 0.55f,
                x + onda * 14f, VH - h)
            caminho.quadTo(x + larg * 0.4f, VH - h * 0.55f, x + larg, VH)
            caminho.close()
            p.color = Color.argb(120, 220, 38, 38)
            c.drawPath(caminho, p)
            val interno = Path()
            interno.moveTo(x - larg * 0.55f, VH)
            interno.quadTo(x - larg * 0.2f, VH - h * 0.34f,
                x + onda * 9f, VH - h * 0.62f)
            interno.quadTo(x + larg * 0.2f, VH - h * 0.34f, x + larg * 0.55f, VH)
            interno.close()
            p.color = Color.argb(150, 249, 115, 22)
            c.drawPath(interno, p)
        }
        // Linguas de chama penduradas no topo (bordas todas mexendo)
        for (i in 0 until 26) {
            val x = i * (VW / 25f) + 18f
            val onda = sin(t * 3.6f + i * 2.2f) * 0.5f +
                sin(t * 5.9f + i * 1.1f) * 0.5f
            val h = (30f + 22f * (0.5f + 0.5f * onda)) * forca
            val larg = 30f
            val caminho = Path()
            caminho.moveTo(x - larg, 0f)
            caminho.quadTo(x - larg * 0.4f, h * 0.55f,
                x + onda * 16f, h)
            caminho.quadTo(x + larg * 0.4f, h * 0.55f, x + larg, 0f)
            caminho.close()
            p.color = Color.argb(95, 220, 38, 38)
            c.drawPath(caminho, p)
            val interno = Path()
            interno.moveTo(x - larg * 0.55f, 0f)
            interno.quadTo(x - larg * 0.2f, h * 0.34f,
                x + onda * 10f, h * 0.62f)
            interno.quadTo(x + larg * 0.2f, h * 0.34f, x + larg * 0.55f, 0f)
            interno.close()
            p.color = Color.argb(120, 249, 115, 22)
            c.drawPath(interno, p)
        }
        // Chamas subindo pelas laterais
        for (lado in 0..1) {
            for (i in 0 until 9) {
                val y = VH - i * 62f
                val onda = sin(t * 2.7f + i * 1.3f + lado * 2.1f)
                val comp = (30f + 20f * (0.5f + 0.5f * onda)) * forca
                val x0 = if (lado == 0) 0f else VW
                val dir = if (lado == 0) 1f else -1f
                val caminho = Path()
                caminho.moveTo(x0, y - 30f)
                caminho.quadTo(x0 + dir * comp * 0.6f, y - 8f,
                    x0 + dir * comp, y - 26f + onda * 10f)
                caminho.quadTo(x0 + dir * comp * 0.5f, y + 12f, x0, y + 30f)
                caminho.close()
                p.color = Color.argb(100, 234, 88, 12)
                c.drawPath(caminho, p)
            }
        }
        // Brasas subindo pela tela toda
        for (i in 0 until 46) {
            val semente = i * 137.5f
            val velocidade = 34f + (i % 7) * 9f
            val y = VH - ((t * velocidade + semente) % (VH + 40f))
            val x = (semente * 7.3f) % VW + sin(t * 1.8f + i) * 16f
            val raio = 1.6f + (i % 4) * 0.9f
            val alfa = (90 + 120 * (0.5f + 0.5f * sin(t * 4f + i * 2.3f))).toInt()
            p.color = if (i % 5 == 0) Color.argb(alfa, 250, 204, 21)
                else Color.argb(alfa, 249, 115, 22)
            c.drawCircle(x, y, raio, p)
        }
    }

    // Cenario 0.9.33: ZOOM de 12% ancorado no chao (a linha do
    // piso da imagem cai em CHAO=468), parallax mais presente
    // contra o ponto medio dos lutadores, pocao de luz no piso
    // onde a luta acontece, brilho/reflexo no chao, grade de
    // perspectiva, vinheta e faixa escura atras do HUD. O fundo
    // maior + lutador de 330px dao a sensacao de camera perto,
    // tipo video de luta 2D. (0.9.32: parallax leve, zoom 3%.)
    private fun desenharCenario(c: Canvas) {
        val bmp = obterCenario()
        if (bmp != null) {
            p.isFilterBitmap = true // 0.25.0: cenario suave (sem pixel duro)
            p.colorFilter = null
            val meio = if (this::j1.isInitialized &&
                this::j2.isInitialized) (j1.x + j2.x) / 2f else 480f
            // Parallax base quantizado em 3px (pixel firme);
            // cada camada da Usina multiplica este dx (0.23.0)
            val dx = (((480f - meio) * 0.10f).coerceIn(-34f, 34f)
                / 3f).roundToInt() * 3f
            // Zoom 1,12x: 960x540 -> 1075x605, piso da imagem
            // (y=452) ancorado em CHAO=468: topo = 468-452*1,12
            retTemp.set(-58f + dx, -38f, VW + 58f + dx, VH + 27f)
            c.drawBitmap(bmp, null, retTemp, p)
            // Veu do palco (0.21.0): escurece o miolo atras dos
            // lutadores pra eles saltarem do fundo, igual video
            // de luta - o cenario vira moldura, nao concorrente
            // 0.23.0: veu LEVE (antes 96/18 lavava o pixel art
            // 320x180) -- so recua o miolo atras dos lutadores
            // Gradientes em cache (0.27.0): recriar por frame
            // pressionava o GC no meio da luta
            if (gradVeuPalco == null) gradVeuPalco =
                android.graphics.RadialGradient(
                    480f, 300f, 470f,
                    Color.argb(52, 5, 3, 14), Color.argb(8, 5, 3, 14),
                    android.graphics.Shader.TileMode.CLAMP)
            p.shader = gradVeuPalco
            c.drawRect(0f, 0f, VW, VH, p)
            p.shader = null
            // Luz da cena: feixe suave do alto + pocao de luz no
            // piso (cor por cenario), pra destacar os lutadores
            val corLuz = when (cenario) {
                2 -> intArrayOf(250, 180, 90)   // bar: quente
                3 -> intArrayOf(150, 190, 230)  // terror: frio
                else -> intArrayOf(190, 140, 255) // pratica: roxo
            }
            val chaveFeixe = cenario * 10000 + dx.toInt()
            if (gradFeixeCenario == null ||
                gradFeixeChave != chaveFeixe) {
                gradFeixeChave = chaveFeixe
                gradFeixeCenario = android.graphics.RadialGradient(
                    480f + dx * 0.5f, CHAO - 190f, 520f,
                    Color.argb(34, corLuz[0], corLuz[1], corLuz[2]),
                    Color.argb(0, corLuz[0], corLuz[1], corLuz[2]),
                    android.graphics.Shader.TileMode.CLAMP)
            }
            p.shader = gradFeixeCenario
            c.drawRect(0f, 0f, VW, VH, p)
            p.shader = null
            p.color = Color.argb(22, corLuz[0], corLuz[1], corLuz[2])
            retTemp.set(90f + dx, CHAO - 26f,
                VW - 90f + dx, CHAO + 58f)
            c.drawOval(retTemp, p)
            // Reflexo/brilho do piso: clareia logo abaixo do chao
            // e escurece ate a borda de baixo (profundidade)
            if (gradBrilhoPiso == null) gradBrilhoPiso =
                android.graphics.LinearGradient(
                    0f, CHAO, 0f, VH,
                    Color.argb(46, 255, 255, 255),
                    Color.argb(120, 0, 0, 0),
                    android.graphics.Shader.TileMode.CLAMP)
            p.shader = gradBrilhoPiso
            c.drawRect(0f, CHAO, VW, VH, p)
            p.shader = null
            p.isFilterBitmap = true // suave mantido (0.25.0)
            // (0.21.0: sem grade de perspectiva no piso -
            // palco de video de luta nao tem grade de treino)
            // Linha do chao marcada, onde os pes ancoram
            p.color = Color.argb(80, 0, 0, 0)
            c.drawRect(0f, CHAO + 8f, VW, CHAO + 11f, p)
            p.color = Color.argb(56, 255, 255, 255)
            c.drawRect(0f, CHAO + 6f, VW, CHAO + 8f, p)
            // Vida sobre o fundo: neblina no terror, brilho no treino/bar
            when (cenario) {
                3 -> for (i in 0 until 10) {
                    val x = ((i * 173f + tempoGlobal * 26f) % (VW + 240f)) - 120f
                    p.color = Color.argb(30, 180, 200, 230)
                    c.drawOval(RectF(x, CHAO - 52f - (i % 3) * 16f, x + 240f, CHAO + 8f), p)
                }
                2 -> desenharUsinaViva(c, dx) // plateia/neon/radiacao (0.15.0)
                else -> {
                    val pulso = (0.5f + 0.5f * sin(tempoGlobal * 2.2f))
                    p.color = Color.argb((18 + pulso * 22).toInt(), 168, 85, 247)
                    c.drawRect(0f, CHAO - 6f, VW, CHAO + 34f, p)
                }
            }
        } else {
            when (cenario) { 2 -> desenharBar(c); 3 -> desenharTerror(c); else -> desenharGrade(c) }
        }
        // Vinheta: bordas escurecem, centro da luta acende
        if (gradVinheta == null) gradVinheta =
            android.graphics.RadialGradient(480f, 285f, 560f,
                Color.argb(0, 0, 0, 0), Color.argb(118, 0, 0, 0),
                android.graphics.Shader.TileMode.CLAMP)
        p.shader = gradVinheta
        c.drawRect(0f, 0f, VW, VH, p)
        p.shader = null
        // Faixa escura atras do HUD (barras/nomes/timer legiveis)
        if (gradFaixaHud == null) gradFaixaHud =
            android.graphics.LinearGradient(0f, 0f, 0f, 150f,
                Color.argb(150, 4, 2, 12), Color.argb(0, 4, 2, 12),
                android.graphics.Shader.TileMode.CLAMP)
        p.shader = gradFaixaHud
        c.drawRect(0f, 0f, VW, 128f, p)
        p.shader = null
        // Nome do cenario discreto no canto (sem poluir a luta)
        val nome = when (cenario) { 2 -> "USINA DO METAL"; 3 -> "CORREDOR DO TERROR"; else -> "PRÁTICA" }
        texto(c, nome, 948f, 532f, 11f, Color.argb(120,255,255,255), Paint.Align.RIGHT, negrito=false)
    }
    /**
     * Usina do Metal viva PIXEL (0.23.0, sobre a 0.15.0): tudo em
     * blocos quantizados combinando com o cenario nativo 320x180
     * e os sprites 128px, em camadas de parallax de verdade --
     * feixes (dx*0,7) < letreiro neon (dx*1,3) < tubos neon
     * (dx*1,9) < placas de radiacao (dx*2,4) < plateia fundo
     * (dx*2,6) < plateia frente (dx*3,4) < faixa do piso
     * (dx*4,2); a camera so anda frente/tras por cima disso.
     * Plateia: sprites do proprio jogo em 2 fileiras, pulando/
     * bracos pra cima no ritmo, vibrando com plateiaAgitacao
     * (hit/K.O.), bob quantizado em degraus de 3px. Neon com
     * falha deterministica (segmento apaga de verdade), placa de
     * radiacao girando em degraus. Sem asset novo/copiado.
     */
    private fun desenharUsinaViva(c: Canvas, dx: Float) {
        p.style = Paint.Style.FILL
        val t = tempoGlobal
        val agit = plateiaAgitacao
        fun q3(v: Float) = (v / 3f).roundToInt() * 3f
        // Feixes de luz varrendo (camada mais funda) + lampadas
        // em bloco pixel no topo
        for ((i, corFeixe) in coresFeixeUsina.withIndex()) {
            val fx = 480f + dx * 0.7f +
                sin(t * (0.9f + i * 0.37f) + i * 2.4f) * 330f
            val feixe = caminhoTemp; feixe.reset()
            feixe.moveTo(fx - 24f, 0f); feixe.lineTo(fx + 24f, 0f)
            feixe.lineTo(fx + 144f, CHAO); feixe.lineTo(fx - 57f, CHAO)
            feixe.close()
            p.color = corFeixe
            c.drawPath(feixe, p)
            p.color = Color.argb(200, 255, 235, 190)
            c.drawRect(q3(fx - 12f), 0f, q3(fx + 12f), 12f, p)
        }
        // Letreiro neon "USINA" em fonte de blocos 3x5 (desenhada
        // por codigo), moldura segmentada piscando com falha
        run {
            val letras = letrasUsina // U S I N A em blocos 3x5
            val bloco = 9f
            val largTexto = letras.size * 4 * bloco - bloco
            val x0 = q3(480f - largTexto / 2f + dx * 1.3f)
            val y0 = 58f
            val falhaLetra = ((t * 2.3f) % 1f) > 0.94f
            // Moldura do letreiro em segmentos neon
            p.color = Color.argb(150, 255, 45, 149)
            var sx = x0 - 27f
            while (sx < x0 + largTexto + 18f) {
                if (((sx / 27f).toInt() + (t * 3f).toInt()) % 7 != 0) {
                    c.drawRect(sx, y0 - 18f, sx + 18f, y0 - 12f, p)
                    c.drawRect(sx, y0 + 5 * bloco + 6f,
                        sx + 18f, y0 + 5 * bloco + 12f, p)
                }
                sx += 27f
            }
            for ((li, letra) in letras.withIndex()) {
                val corLetra = if (falhaLetra && li == 1)
                    Color.argb(40, 255, 90, 180)
                else Color.argb(215, 255, 90, 180)
                p.color = corLetra
                for (linha in 0 until 5) for (col in 0 until 3) {
                    if (letra[linha][col] == '1')
                        c.drawRect(x0 + (li * 4 + col) * bloco,
                            y0 + linha * bloco,
                            x0 + (li * 4 + col) * bloco + bloco - 2f,
                            y0 + linha * bloco + bloco - 2f, p)
                }
            }
            // Brilho do neon sobre o fundo (leve, nao lava pixel)
            val neon = (60 + 45 * sin(t * 3.4f)).toInt()
                .coerceIn(15, 120)
            p.color = Color.argb(neon / 8, 255, 90, 40)
            c.drawRect(x0 - 60f, y0 - 36f,
                x0 + largTexto + 60f, y0 + 5 * bloco + 30f, p)
        }
        // Tubos neon laterais SEGMENTADOS (blocos com respiro),
        // piscando com falha deterministica por segmento
        for (lado in 0..1) {
            val xBase = q3((if (lado == 0) 54f else VW - 54f) +
                dx * 1.9f)
            val coresNeon = coresNeonUsina
            for (i in 0 until 3) {
                val cor = coresNeon[(i + lado) % 3]
                for (seg in 0 until 4) {
                    val falha = ((t * 7f + lado * 3.1f +
                        i * 1.7f + seg * 0.9f) % 1f) > 0.93f
                    val alfa = if (falha) 26 else
                        120 + (60 * sin(t * 5f + i * 2.1f +
                            seg + lado)).toInt()
                    p.color = Color.argb(alfa.coerceIn(0, 255),
                        Color.red(cor), Color.green(cor),
                        Color.blue(cor))
                    val ySeg = 150f + i * 54f + seg * 12f
                    c.drawRect(xBase - 3f, ySeg, xBase + 3f,
                        ySeg + 9f, p)
                }
            }
            // Placa de radiacao PIXEL: chapa quadrada + trevo de
            // blocos girando em degraus de 45 graus
            val cx = xBase + dx * 0.5f; val cy = 356f
            val pulsoRad = 0.5f + 0.5f * sin(t * 2.6f + lado * 1.7f)
            p.color = Color.argb((16 + pulsoRad * 22).toInt(),
                74, 222, 128)
            c.drawRect(cx - 33f, cy - 33f, cx + 33f, cy + 33f, p)
            p.color = Color.argb(220, 16, 34, 20)
            c.drawRect(cx - 24f, cy - 24f, cx + 24f, cy + 24f, p)
            p.color = Color.rgb(74, 222, 128)
            c.drawRect(cx - 24f, cy - 24f, cx + 24f, cy - 21f, p)
            c.drawRect(cx - 24f, cy + 21f, cx + 24f, cy + 24f, p)
            c.drawRect(cx - 24f, cy - 24f, cx - 21f, cy + 24f, p)
            c.drawRect(cx + 21f, cy - 24f, cx + 24f, cy + 24f, p)
            val passoGiro = (t * 1.2f + lado * 2f).toInt()
            for (i in 0 until 3) {
                val ang = (passoGiro + i * 2.67f) * 0.785f
                val px = q3(cx + cos(ang) * 12f)
                val py = q3(cy + sin(ang) * 12f)
                p.color = Color.argb(
                    (185 + pulsoRad * 70).toInt(), 74, 222, 128)
                c.drawRect(px - 6f, py - 6f, px + 6f, py + 6f, p)
            }
            p.color = Color.rgb(220, 252, 231)
            c.drawRect(cx - 3f, cy - 3f, cx + 3f, cy + 3f, p)
        }
        // Plateia em 2 fileiras (sprites do jogo, reutilizados):
        // fundo menor/mais escura e devagar, frente maior e mais
        // rapida no parallax; bob em degraus, agitacao no hit/K.O.
        if (plateiaLutadores.isEmpty()) {
            for (i in 0 until 22)
                plateiaLutadores.add(Lutador(LUTADORES[i % 6],
                    0f, 0, 1 + (i % 5)))
        }
        for (fileira in 0..1) {
            val n = if (fileira == 0) 11 else 9
            val escalaPlateia = if (fileira == 0) 0.20f else 0.29f
            val baseY = if (fileira == 0) VH + 16f else VH + 36f
            val parPlateia = if (fileira == 0) 2.6f else 3.4f
            for (i in 0 until n) {
                val lut = plateiaLutadores[fileira * 11 + i]
                val px = (if (fileira == 0) 40f + i * 88f
                    else 78f + i * 102f) + dx * parPlateia
                val ritmo = 3.2f + ((i + fileira * 2) % 4) * 0.6f
                val vibra = 1f + agit * (1.6f + fileira * 0.7f)
                val pulo = q3(abs(sin(t * ritmo +
                    i * 1.37f + fileira * 0.8f)) *
                    (if (fileira == 0) 7f else 10f) * vibra)
                lut.x = px
                lut.virado = if (px < 480f) 1 else -1
                // Um em cada cinco de bracos pra cima (taunt
                // animado), o resto pulando na guarda
                if ((i + fileira) % 5 == 1) {
                    lut.ataque = 4; lut.ataqueDur = 1f
                    lut.ataqueT = 1f - ((t * 0.55f +
                        i * 0.37f) % 1f)
                } else lut.ataque = 0
                desenharLutador(c, lut, px, baseY - pulo,
                    lut.virado, escalaPlateia)
            }
            // Veu entre fileiras / sobre a frente: plateia fica
            // atras da luta sem sumir (leve, pixel aparece)
            p.color = Color.argb(if (fileira == 0) 105 else 128,
                6, 4, 16)
            c.drawRect(0f, if (fileira == 0) 408f else 424f,
                VW, VH, p)
        }
        // Faixa neon do piso (camada mais da frente): segmentos
        // correndo no parallax maximo, refletindo o letreiro
        var fx = -60f + (dx * 4.2f % 72f)
        while (fx < VW + 60f) {
            val aceso = ((fx / 72f).toInt() + (t * 2f).toInt()) % 3
            p.color = when (aceso) {
                0 -> Color.argb(120, 255, 45, 149)
                1 -> Color.argb(90, 34, 211, 238)
                else -> Color.argb(70, 250, 204, 21)
            }
            c.drawRect(q3(fx), CHAO + 30f, q3(fx) + 42f,
                CHAO + 36f, p)
            fx += 72f
        }
    }

    private fun desenharBar(c: Canvas) {
        c.drawColor(Color.rgb(26,14,20))
        p.color=Color.rgb(52,28,34); c.drawRect(0f,70f,VW,CHAO,p)
        // prateleiras com garrafas
        for (prat in 0..1) { val y=150f+prat*90f; p.color=Color.rgb(90,55,30); c.drawRect(40f,y,920f,y+10f,p)
            for (i in 0 until 22) { val x=60f+i*40f; p.color=Color.rgb(40+(i*37)%120,120+(i*53)%100,60+(i*29)%140); c.drawRect(x,y-42f,x+16f,y,p); c.drawRect(x+5f,y-54f,x+11f,y-42f,p) } }
        val pisca = if ((tempoGlobal*2f)%1f<0.85f) 255 else 90
        texto(c,"USINA DO METAL",480f,112f,44f,Color.argb(pisca,250,80,180))
        texto(c,"METAL AO VIVO",480f,140f,20f,Color.rgb(56,189,248),negrito=false)
        // luzes do palco
        for (i in 0 until 7) { val x=90f+i*130f; p.color=Color.argb(70,250,204,21); val feixe=Path(); feixe.moveTo(x,70f); feixe.lineTo(x-70f,CHAO); feixe.lineTo(x+70f,CHAO); feixe.close(); c.drawPath(feixe,p); p.color=Color.rgb(250,204,21); c.drawCircle(x,66f,10f,p) }
        p.color=Color.rgb(38,22,26); c.drawRect(0f,CHAO,VW,VH,p)
        p.style=Paint.Style.STROKE; p.color=Color.argb(120,180,120,80); p.strokeWidth=2f
        var x=0f; while(x<=VW){c.drawLine(x,CHAO,x-80f,VH,p);x+=90f}; p.style=Paint.Style.FILL
        // 0.21.0: sem lavaredas nas pontas nem no cenario reserva
    }
    private fun desenharTerror(c: Canvas) {
        c.drawColor(Color.rgb(6,8,14))
        val luz = if ((tempoGlobal*7f)%1f<0.12f) 40 else 150
        // corredor em perspectiva
        p.color=Color.rgb(28,32,42); val fundo=Path(); fundo.moveTo(330f,90f);fundo.lineTo(630f,90f);fundo.lineTo(630f,360f);fundo.lineTo(330f,360f);fundo.close();c.drawPath(fundo,p)
        p.color=Color.rgb(18,22,32); val esq=Path();esq.moveTo(0f,0f);esq.lineTo(330f,90f);esq.lineTo(330f,360f);esq.lineTo(0f,CHAO);esq.close();c.drawPath(esq,p)
        val dir=Path();dir.moveTo(VW,0f);dir.lineTo(630f,90f);dir.lineTo(630f,360f);dir.lineTo(VW,CHAO);dir.close();c.drawPath(dir,p)
        p.color=Color.rgb(12,14,20);c.drawRect(0f,CHAO,VW,VH,p)
        // portas
        for(i in 0..2){p.color=Color.rgb(40,30,26);c.drawRect(50f+i*95f,150f+i*18f,125f+i*95f,CHAO-20f-i*10f,p);c.drawRect(835f-i*95f,150f+i*18f,910f-i*95f,CHAO-20f-i*10f,p)}
        // janela com lua no fundo
        p.color=Color.rgb(180,200,230);c.drawCircle(480f,170f,42f,p);p.color=Color.rgb(28,32,42);c.drawCircle(500f,158f,38f,p)
        p.color=Color.argb(luz,250,240,190);c.drawCircle(480f,84f,16f,p)
        p.color=Color.argb(luz/3,250,240,190);val cone=Path();cone.moveTo(480f,90f);cone.lineTo(300f,CHAO);cone.lineTo(660f,CHAO);cone.close();c.drawPath(cone,p)
        // neblina
        for(i in 0 until 12){val x=((i*173f+tempoGlobal*22f)%(VW+200f))-100f;p.color=Color.argb(28,180,200,220);c.drawOval(RectF(x,CHAO-46f-(i%3)*18f,x+220f,CHAO+6f),p)}
    }
    // ---------------- fluxo arcade 0.12.0 ----------------
    // Igual fliperama dos anos 90: SPLASH -> INTRO (abertura
    // animada) -> TITULO; sem tocar, entra a demonstracao
    // (ATTRACT, CPU x CPU com lutas aleatorias em loop),
    // depois a tabela de PONTUACOES e volta pro titulo.
    // Vencer o chefao no Arcade abre o ENDING do personagem
    // e a entrada de iniciais do recorde.

    /** Troca de tela do fluxo arcade, zerando os relogios. */
    private fun irPara(nova: Tela) {
        tela = nova
        tempoTela = 0f
        tempoSemToque = 0f
    }

    /** Relogios do fluxo: splash/intro avancam sozinhos,
     *  titulo/menu ocioso entra na demonstracao, a demo
     *  troca de luta e o loop fecha nas pontuacoes. */
    private fun atualizarFluxoArcade(dt: Float) {
        tempoTela += dt
        when (tela) {
            Tela.SPLASH -> if (tempoTela >= 2.4f) irPara(Tela.INTRO)
            Tela.INTRO -> if (tempoTela >= 10.6f) irPara(Tela.TITULO)
            Tela.TITULO -> {
                tempoSemToque += dt
                if (tempoSemToque >= 12f) comecarAttract()
            }
            Tela.MENU, Tela.FORMATO -> {
                tempoSemToque += dt
                if (tempoSemToque >= 45f) irPara(Tela.TITULO)
            }
            Tela.ATTRACT -> {
                attractT += dt
                if (fase == 3) attractFimT += dt
                else attractFimT = 0f
                // Demo corta em 28s ou 3,2s depois do fim da
                // luta; depois de 2 demos, tabela de pontos
                if (attractT >= 28f || attractFimT >= 3.2f) {
                    attractDemos++
                    if (attractDemos >= 2)
                        sairAttract(Tela.PONTUACOES, automatica = true)
                    else comecarAttract()
                }
            }
            Tela.PONTUACOES -> if (pontuacoesAutomatica &&
                tempoTela >= 9f) irPara(Tela.TITULO)
            else -> { }
        }
    }

    /** Comeca (ou troca) a demonstracao: dois amigos
     *  sorteados, cenario sorteado, CPU dos dois
     *  lados no motor de luta de sempre. Guarda modo,
     *  selecao, skin e dificuldade do jogador pra demo nao
     *  baguncar nada dele. O Assombrado fica de fora da
     *  demo: quem aparece e a turma de amigos. */
    private fun comecarAttract() {
        if (!attractAtivo) {
            salvoModo = modo
            salvoSelJogador = selJogador
            salvoSelCpu = selCpu
            salvoChefe = chefeAtivo
            salvoDificuldade = dificuldade
            salvoFormatoN = formatoN
            attractDemos = 0
        } else {
            // Devolve a selecao da demo anterior (roupa unica: 1)
            skinEscolhida[salvoSkinIdx] = salvoSkin
        }
        attractAtivo = true
        attractT = 0f; attractFimT = 0f; attractCpuT = 0f
        modo = Modo.VERSUS
        formatoN = 1 // demo sempre 1 VS 1, como sempre foi
        chefeAtivo = false
        dificuldade = 1 // demo viva, sem ser impossivel
        selJogador = Random.nextInt(6)
        do { selCpu = Random.nextInt(6) } while (selCpu == selJogador)
        equipeJogador.clear(); equipeJogador.add(selJogador)
        equipeSkinsJogador.clear()
        equipeCpu.clear(); equipeCpu.add(selCpu)
        equipeSkinsCpu.clear()
        equipeSkinsCpu.add(1)
        salvoSkinIdx = selJogador
        salvoSkin = skinEscolhida[selJogador]
        skinEscolhida[selJogador] = 1
        equipeSkinsJogador.add(skinEscolhida[selJogador])
        val opcaoCenarioSalva = cenarioOpcao
        cenarioOpcao = 0 // cenario sorteado na demo
        comecarPartida(comVs = true)
        cenarioOpcao = opcaoCenarioSalva
        pausado = false
        mostrandoComandos = false
        irPara(Tela.ATTRACT)
    }

    /** Sai da demonstracao devolvendo tudo do jogador. */
    private fun sairAttract(destino: Tela,
            automatica: Boolean = false) {
        if (attractAtivo) {
            skinEscolhida[salvoSkinIdx] = salvoSkin
            modo = salvoModo
            selJogador = salvoSelJogador
            selCpu = salvoSelCpu
            chefeAtivo = salvoChefe
            dificuldade = salvoDificuldade
            formatoN = salvoFormatoN
        }
        attractAtivo = false
        pausado = false
        mostrandoComandos = false
        if (destino == Tela.PONTUACOES) {
            pontuacoesAutomatica = automatica
            pontuacoesDestino = Tela.TITULO
            entradaRecordePendente = false
            recordeNovoIdx = -1
        }
        irPara(destino)
    }

    /** CPU simples do lado esquerdo na demonstracao (a do
     *  lado direito e a entradaCpu de sempre): aproxima,
     *  corre, pula, defende e ataca conforme a distancia,
     *  com os mesmos golpes/custos do jogador. */
    private fun entradaCpuAttract(dt: Float) {
        if (fase != 1) {
            j1.andando = 0; j1.correndo = false
            return
        }
        attractCpuT -= dt
        val dist = abs(j2.x - j1.x)
        val direcao = if (j2.x > j1.x) 1 else -1
        if (attractCpuT <= 0f) {
            attractCpuT = 0.16f + Random.nextFloat() * 0.20f
            attractCpuAcao = when {
                dist > 300f -> listOf(1, 1, 8, 4).random()
                dist > 170f -> listOf(1, 8, 2, 3, 9).random()
                dist > 115f -> listOf(1, 2, 3, 4, 6).random()
                else -> listOf(2, 2, 3, 5, 7, 10).random()
            }
            if ((attractCpuAcao == 9 || attractCpuAcao == 10) &&
                j1.energia < 20f) attractCpuAcao = 1
            if (attractCpuAcao == 4 && j1.energia < 30f)
                attractCpuAcao = 1
            if (j1.energia >= 30f && dist > 260f &&
                Random.nextFloat() < 0.4f) attractCpuAcao = 4
            // Garras no attract (0.29.0): sem projetil, de longe
            // aproxima/avanca rasgando igual a CPU da luta
            if (j1.def.nome == "DARKNESS" &&
                attractCpuAcao == 4 && dist > 330f)
                attractCpuAcao = if (j1.energia >= 20f) 9 else 8
            // Batuta no attract solta o Punho Sismico de longe
            if (j1.def.nome == "BATUTA" && j1.energia >= 30f &&
                dist > 300f && Random.nextFloat() < 0.4f)
                attractCpuAcao = 4
        }
        j1.andando = 0
        j1.agachado = false
        j1.defendendo = false
        // Sequencia de garras no attract: rasgo que conectou
        // continua (cruzado, gancho, proximo rasgo da rekka)
        if (j1.def.nome == "DARKNESS" && j1.garraEtapa > 0 &&
            j1.ataqueConectou &&
            Random.nextFloat() < 0.85f) {
            val proximoAttract = when {
                j1.ataque in listOf(3, 5) &&
                    j1.garraEtapa in 1..2 -> j1.ataque
                j1.ataque == 1 && j1.garraEtapa == 1 -> 1
                j1.garraEtapa == 2 -> 2
                j1.ataque == 7 -> 1
                else -> 0
            }
            if (proximoAttract > 0 &&
                podeCancelar(j1, proximoAttract)) {
                atacar(j1, proximoAttract, forcado = true)
                attractCpuAcao = 1
                return
            }
        }
        if (j1.ocupado()) return
        if (!j1.noChao() && j1.puloCorrida) j1.andando = direcao
        when (attractCpuAcao) {
            1 -> j1.andando = direcao
            2 -> if (dist > 168f) j1.andando = direcao
                else atacar(j1, 1)
            3 -> if (dist > 168f) j1.andando = direcao else {
                if (dist < 140f && Random.nextFloat() < 0.3f)
                    j1.agachado = true
                atacar(j1, 2)
            }
            4 -> { if (j1.noChao()) atacar(j1, 3)
                attractCpuAcao = 1 }
            5 -> { j1.defendendo = true; j1.andando = -direcao }
            6 -> if (j1.noChao() && j1.puloPreT <= 0f) {
                iniciarPulo(j1,
                    j1.def.puloVy *
                        estiloMecanica(j1.def).hopFator,
                    direcao * j1.def.velocidade * 1.6f,
                    corrida = true, cortado = true)
                attractCpuAcao = 1
            }
            7 -> if (j1.noChao()) atacar(j1, 6)
                else j1.andando = direcao
            8 -> if (j1.noChao()) {
                if (j1.dashT <= 0f && !j1.correndo && dist > 170f) {
                    j1.dashDir = direcao
                    j1.dashT = estiloMecanica(j1.def).dashFrenteT
                }
                j1.andando = direcao
                j1.correndo = dist > 170f
            }
            9 -> { if (j1.noChao()) atacar(j1, 7)
                attractCpuAcao = 1 }
            10 -> { if (j1.noChao()) atacar(j1, 8)
                attractCpuAcao = 1 }
        }
    }

    // ---- recordes (tabela de pontuacoes salva no aparelho) ----

    private fun recordesPadrao(): List<Recorde> = listOf(
        Recorde("DAR", 30000, "DARKNESS"),
        Recorde("BAT", 26400, "BATUTA"),
        Recorde("NUS", 22800, "NUSCAS"),
        Recorde("PIU", 19200, "PIU"),
        Recorde("MUS", 15600, "MUSHI"),
        Recorde("ALE", 12000, "ALEX"),
        Recorde("DAR", 9000, "DARKNESS"),
        Recorde("BAT", 6600, "BATUTA"),
        Recorde("NUS", 4200, "NUSCAS"),
        Recorde("PIU", 2400, "PIU"))

    private fun carregarRecordes() {
        recordes.clear()
        try {
            val salvo = context.getSharedPreferences(
                "real_fighters", Context.MODE_PRIVATE)
                .getString("recordes_v1", null)
            if (!salvo.isNullOrEmpty()) {
                for (parte in salvo.split(";")) {
                    val campos = parte.split("|")
                    if (campos.size == 3) {
                        val pontos = campos[1].toIntOrNull()
                        if (pontos != null && campos[0].isNotEmpty())
                            recordes.add(Recorde(
                                campos[0].take(3), pontos,
                                campos[2]))
                    }
                }
            }
        } catch (e: Exception) { recordes.clear() }
        if (recordes.isEmpty()) recordes.addAll(recordesPadrao())
        recordes.sortByDescending { it.pontos }
        while (recordes.size > 10) recordes.removeAt(recordes.size - 1)
    }

    private fun salvarRecordes() {
        try {
            context.getSharedPreferences(
                "real_fighters", Context.MODE_PRIVATE).edit()
                .putString("recordes_v1",
                    recordes.joinToString(";") {
                        "${it.iniciais}|${it.pontos}|${it.lutador}"
                    }).apply()
        } catch (e: Exception) { }
    }

    private fun pontuacaoQualifica(pontos: Int): Boolean =
        pontos > 0 && (recordes.size < 10 ||
            pontos > recordes.last().pontos)

    /** Abre a tabela; com entrada, pede as iniciais do
     *  recorde novo (comecando pelas do personagem). */
    private fun abrirPontuacoes(comEntrada: Boolean,
            automatica: Boolean, destino: Tela) {
        pontuacoesAutomatica = automatica
        pontuacoesDestino = destino
        entradaRecordePendente = comEntrada
        recordeNovoIdx = -1
        if (comEntrada) {
            val nome = LUTADORES[selJogador].nome
            for (i in 0..2) {
                val letra = if (i < nome.length) nome[i] else 'A'
                val idx = letrasIniciais.indexOf(letra)
                iniciaisIdx[i] = if (idx >= 0) idx else 0
            }
            inicialSlot = 0
        }
        irPara(Tela.PONTUACOES)
    }

    private fun confirmarRecorde() {
        val iniciais = iniciaisIdx.joinToString("") {
            letrasIniciais[it].toString()
        }
        val novo = Recorde(iniciais, pontuacaoArcade,
            LUTADORES[selJogador].nome)
        recordes.add(novo)
        recordes.sortByDescending { it.pontos }
        recordeNovoIdx = recordes.indexOf(novo)
        while (recordes.size > 10) recordes.removeAt(recordes.size - 1)
        if (recordeNovoIdx >= 10) recordeNovoIdx = -1
        salvarRecordes()
        entradaRecordePendente = false
        pontuacaoRegistrada = true
        somMenu("confirmar")
    }

    /** Final do personagem campeao (depois do chefao). */
    private fun iniciarEnding() {
        // Final do lider do seu time (1o escolhido)
        endingIdx = equipeJogador.firstOrNull() ?: selJogador
        selJogador = endingIdx
        irPara(Tela.ENDING)
    }

    /** Texto do final de cada personagem, fiel a cada amigo
     *  (caracteristicas ensinadas pelo Guigo). */
    private fun textosEnding(idx: Int): List<String> = when (idx) {
        1 -> listOf(
            "O riff final ecoou pela Usina do Metal.",
            "Batuta, o Barbudo, tank death metal e punk,",
            "levantou o punho e a galera foi ao delírio.",
            "Depois da luta, bar, amigos e som pesado:",
            "porque vitória boa se comemora junto.")
        2 -> listOf(
            "Nuscas Samambaia venceu girando,",
            "trocando de lado até ninguém saber",
            "de onde vinha o próximo chute rodado.",
            "Rápido do jeito dele, sem se prender:",
            "o giro final fechou a luta.")
        3 -> listOf(
            "Piu Pói Pangua se esforçou até o fim:",
            "chute rodado, tropeço e crítico do nada.",
            "Preguiçoso de mordomia, mas esforçado",
            "quando importa — ninguém segurou ele.",
            "No fim, um quack de pato. Qua-qua!")
        4 -> listOf(
            "Mushi Sales Mushimba falou, fez birra,",
            "dramatizou... e projetou todo mundo.",
            "Judô, talento e contra-ataque na hora",
            "certa: quem bateu, caiu pesado.",
            "O drama passa, o talento fica, amigo!")
        5 -> listOf(
            "Alex Freire venceu e já contou a história:",
            "\"Foi fácil, juro! Podem concordar!\"",
            "Os amigos concordaram, pra ele ficar",
            "de boa — dramático como sempre.",
            "História verídica. Confia. (Ele jura.)")
        6 -> listOf(
            "A sombra copiou todos os estilos...",
            "e no fim, quem venceu foi a própria sombra.",
            "Olhos brilhando no corredor escuro,",
            "o Assombrado some sem dizer nada.",
            "Quem ele vai copiar da próxima vez?")
        else -> listOf(
            "Darkness Of The Moon, garras das trevas,",
            "cabelão cacheado roxo ao vento da arena.",
            "Estalou os dedos, ansioso até o fim,",
            "e venceu pelo sonho de dez anos atrás:",
            "os amigos todos juntos, no mesmo jogo.")
    }

    // ---- desenhos do fluxo arcade ----

    /** Splash da DarknessMetal7: fade in/out em silencio. */
    private fun desenharSplash(c: Canvas) {
        desenharFundoMenu(c)
        botoes["pularIntro"] = RectF(0f, 0f, VW, VH)
        val alfa = when {
            tempoTela < 0.6f -> tempoTela / 0.6f
            tempoTela > 1.9f -> (2.4f - tempoTela) / 0.5f
            else -> 1f
        }.coerceIn(0f, 1f)
        val a = (alfa * 255f).toInt()
        texto(c, "DARKNESSMETAL7", 480f, 252f, 72f,
            Color.argb(a, 216, 180, 254))
        // Filete roxo crescendo sob o nome
        p.color = Color.argb(a, 139, 92, 246)
        val meiaLargura = 260f * alfa
        c.drawRect(480f - meiaLargura, 272f,
            480f + meiaLargura, 276f, p)
        texto(c, "A P R E S E N T A", 480f, 318f, 30f,
            Color.argb(a, 255, 255, 255))
        texto(c, "um jogo de amigos, pra amigos", 480f, 356f,
            20f, Color.argb(a, 230, 220, 250), negrito = false)
        texto(c, "toque para pular", 480f, 512f, 15f,
            Color.argb((a * 0.7f).toInt(), 180, 160, 210),
            negrito = false)
    }

    /** Praca a noite com show de metal (0.16.0, cena do
     *  Guigo): ceu, estrelas, lua cheia, palco SHOW DE METAL
     *  com truss/refletores/caixas, arvores, postes e chao de
     *  praca. camY>0 = camera subindo: a praca desce e o ceu
     *  ao luar toma a tela (intro e titulo). */
    private fun desenharPracaNoite(c: Canvas, camY: Float) {
        val oy = camY
        for (i in 0 until 18) {
            val f = i / 18f
            p.color = Color.rgb(6 + (14 * f).toInt(),
                8 + (10 * f).toInt(), 34 - (16 * f).toInt())
            c.drawRect(0f, i * 30f, VW, i * 30f + 31f, p)
        }
        for (i in 0 until 90) {
            val sx = (i * 173.3f) % 960f
            val sy = (i * 97.7f) % 330f - oy * 0.25f
            if (sy < -4f) continue
            val tw = (120 + 90 * sin(tempoGlobal * 2.4f + i))
                .toInt().coerceIn(30, 230)
            p.color = Color.argb(tw, 230, 235, 255)
            c.drawCircle(sx, sy, if (i % 7 == 0) 2.2f else 1.3f, p)
        }
        p.color = Color.argb(30, 168, 85, 247)
        c.drawCircle(748f, 118f, 104f, p)
        p.color = Color.argb(46, 168, 85, 247)
        c.drawCircle(748f, 118f, 78f, p)
        p.color = Color.argb(66, 168, 85, 247)
        c.drawCircle(748f, 118f, 60f, p)
        p.color = Color.rgb(232, 224, 252)
        c.drawCircle(748f, 118f, 46f, p)
        p.color = Color.rgb(202, 188, 238)
        c.drawCircle(732f, 108f, 9f, p)
        c.drawCircle(762f, 134f, 7f, p)
        c.drawCircle(770f, 98f, 5f, p)
        val palcoY = 150f + oy
        if (palcoY < 620f) {
            painelInclinado(c, 258f, palcoY, 702f, palcoY + 62f,
                true, 20f)
            textoInclinado(c, "SHOW DE METAL", 480f, palcoY + 44f,
                38f, Color.rgb(250, 204, 21))
            p.style = Paint.Style.STROKE; p.strokeWidth = 2f
            p.color = Color.rgb(90, 95, 115)
            for (i in 0..10) c.drawLine(220f + i * 52f,
                palcoY - 16f, 246f + i * 52f, palcoY + 2f, p)
            c.drawLine(220f, palcoY - 16f, 740f, palcoY - 16f, p)
            p.style = Paint.Style.FILL
            for (i in 0 until 5) {
                val fx = 290f + i * 95f
                val varre = sin(tempoGlobal * 1.3f + i * 1.7f) * 90f
                val feixe = Path()
                feixe.moveTo(fx - 12f, palcoY - 12f)
                feixe.lineTo(fx + 12f, palcoY - 12f)
                feixe.lineTo(fx + varre + 80f, 468f + oy)
                feixe.lineTo(fx + varre - 80f, 468f + oy)
                feixe.close()
                p.color = if (i % 2 == 0)
                    Color.argb(20, 255, 220, 160)
                else Color.argb(22, 168, 85, 247)
                c.drawPath(feixe, p)
                p.color = Color.rgb(255, 235, 190)
                c.drawCircle(fx, palcoY - 14f, 8f, p)
            }
            for (bx in listOf(150f, 742f)) {
                for (j in 0 until 3) {
                    val by = palcoY + 66f + j * 62f
                    caixa(c, RectF(bx, by, bx + 68f, by + 56f),
                        Color.rgb(18, 18, 26), Color.rgb(70, 70, 90),
                        5f)
                    p.color = Color.rgb(52, 52, 68)
                    c.drawCircle(bx + 34f, by + 28f, 17f, p)
                    p.color = Color.rgb(28, 28, 38)
                    c.drawCircle(bx + 34f, by + 28f, 9f, p)
                }
            }
            p.color = Color.argb(120, 5, 3, 12)
            c.drawRect(258f, palcoY + 62f, 702f, palcoY + 150f, p)
        }
        for (lado in 0..1) {
            val tx = if (lado == 1) 898f else 62f
            p.color = Color.rgb(16, 26, 20)
            c.drawRect(tx - 7f, 300f + oy, tx + 7f, 468f + oy, p)
            c.drawCircle(tx, 262f + oy, 58f, p)
            c.drawCircle(tx - 40f, 292f + oy, 40f, p)
            c.drawCircle(tx + 40f, 292f + oy, 40f, p)
            val px = if (lado == 1) 832f else 128f
            p.color = Color.rgb(40, 42, 54)
            c.drawRect(px - 3f, 252f + oy, px + 3f, 468f + oy, p)
            p.color = Color.argb(60, 255, 220, 150)
            c.drawCircle(px, 244f + oy, 34f, p)
            p.color = Color.rgb(255, 226, 160)
            c.drawCircle(px, 244f + oy, 10f, p)
        }
        p.color = Color.rgb(30, 32, 46)
        c.drawRect(0f, 468f + oy, VW, 540f + oy, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 1.5f
        p.color = Color.argb(70, 170, 185, 220)
        for (gx in -7..7) c.drawLine(480f + gx * 64f, 468f + oy,
            480f + gx * 160f, 540f + oy, p)
        for (gy in listOf(482f, 502f, 526f))
            c.drawLine(0f, gy + oy, VW, gy + oy, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(36, 220, 232, 255)
        c.drawOval(RectF(300f, 460f + oy, 660f, 512f + oy), p)
    }

    /** Sprite numa pose/altura direto (intro): pes em baseY. */
    private fun desenharPoseIntro(c: Canvas, idx: Int,
            pose: String, cx: Float, baseY: Float,
            altura: Float, flip: Boolean) {
        val bmp = obterSprite(LUTADORES[idx], 1, pose) ?: return
        val largura = altura * bmp.width / bmp.height *
            LUTADORES[idx].larguraEscala // proporcao do Darkness
        c.save()
        c.translate(cx, baseY)
        if (flip) c.scale(-1f, 1f)
        p.isFilterBitmap = false
        p.colorFilter = null
        c.drawBitmap(bmp, null,
            RectF(-largura / 2f, -altura, largura / 2f, 0f), p)
        c.restore()
    }

    private fun desenharBalao(c: Canvas, x: Float, y: Float,
            fala: String) {
        caixa(c, RectF(x - 62f, y - 26f, x + 62f, y + 8f),
            Color.argb(232, 245, 245, 250), Color.rgb(30, 27, 45),
            10f)
        val rabo = Path()
        rabo.moveTo(x - 8f, y + 8f); rabo.lineTo(x + 10f, y + 8f)
        rabo.lineTo(x, y + 24f); rabo.close()
        p.color = Color.argb(232, 245, 245, 250)
        c.drawPath(rabo, p)
        texto(c, fala, x, y - 2f, 17f, Color.rgb(30, 27, 45))
    }

    /** Abertura (0.16.0, cena do Guigo): noite numa praca com
     *  show de metal, Alex da um soco no Mushi, os outros
     *  olham preocupados (baloes), camera sobe ate o ceu ao
     *  luar com o nome do jogo e TOQUE PARA COMECAR. */
    private fun desenharIntro(c: Canvas) {
        botoes["pularIntro"] = RectF(0f, 0f, VW, VH)
        val t = tempoTela
        fun suavizar(u: Float): Float {
            val x = u.coerceIn(0f, 1f)
            return 1f - (1f - x) * (1f - x) * (1f - x)
        }
        val camY = suavizar((t - 3.9f) / 3.2f) * 400f
        desenharPracaNoite(c, camY)
        val chao = 468f + camY
        if (camY < 330f) {
            val amigos = listOf(0, 1, 2, 3)
            val posicoes = listOf(118f, 232f, 730f, 848f)
            val falas = listOf("Alex, calma!", "Eita!",
                "Girei!", "Qua?!")
            for (k in 0 until 4) {
                val ax = posicoes[k]
                p.color = Color.argb(130, 0, 0, 0)
                c.drawOval(RectF(ax - 52f, chao - 5f, ax + 52f,
                    chao + 9f), p)
                // 0.20.0 amigos vivos quadro a quadro: idle
                // respirando (idle/idle2/idle3) e, depois do
                // soco, preocupados cada um no seu jeito com os
                // quadros desenhados novos (Darkness bracos
                // cruzados, Batuta guarda, Nuscas processando
                // mao no queixo, Piu rimando assustado)
                val cicloIdle = listOf("idle", "idle2", "idle3",
                    "idle2")[(t * 3f + k).toInt() % 4]
                val poseAmigo = if (t <= 2.55f) cicloIdle else
                    when (k) {
                        0 -> if ((t * 2f).toInt() % 2 == 0)
                            "idle2" else "idle3"
                        1 -> if ((t * 3f).toInt() % 2 == 0)
                            "bloquear2" else "bloquear"
                        2 -> if ((t * 1.5f).toInt() % 2 == 0)
                            "taunt2" else "idle2"
                        else -> if ((t * 4f).toInt() % 2 == 0)
                            "hit2" else "taunt2"
                    }
                desenharPoseIntro(c, amigos[k], poseAmigo,
                    ax, chao + 4f, 196f, ax > 480f)
                if (t > 2.7f && t < 5.6f)
                    desenharBalao(c, ax,
                        chao - 238f - (k % 2) * 34f, falas[k])
            }
            val alexX = 356f + suavizar((t - 1.1f) / 1.1f) * 62f
            val mushiX = 566f + suavizar((t - 2.55f) / 0.45f) * 46f
            // 0.20.0 Alex anda em ciclo desenhado (contato/
            // passagem/contato), antecipa o soco (soco2),
            // soca e recupera; Mushi respira no idle, apanha
            // em 2 quadros desenhados e se recupera
            val poseAlex = when {
                t < 1.1f -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
                t < 2.2f -> listOf("andar", "andar3", "andar2",
                    "andar3")[((t - 1.1f) * 7f).toInt() % 4]
                t < 2.5f -> "soco2"
                t < 2.95f -> "soco"
                t < 3.4f -> "idle2"
                else -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
            }
            val poseMushi = when {
                t < 2.5f -> listOf("idle3", "idle2", "idle")[(t * 3f).toInt() % 3]
                t < 2.8f -> "hit2"
                t < 3.4f -> "hit"
                t < 4.0f -> "idle2"
                else -> listOf("idle", "idle2", "idle3")[(t * 3f).toInt() % 3]
            }
            p.color = Color.argb(145, 0, 0, 0)
            c.drawOval(RectF(alexX - 62f, chao - 6f, alexX + 62f,
                chao + 11f), p)
            c.drawOval(RectF(mushiX - 62f, chao - 6f,
                mushiX + 62f, chao + 11f), p)
            desenharPoseIntro(c, 5, poseAlex, alexX, chao + 4f,
                242f, false)
            desenharPoseIntro(c, 4, poseMushi, mushiX, chao + 4f,
                242f, true)
            if (t > 2.5f && t < 3.15f) {
                val k = 1f - (t - 2.5f) / 0.65f
                val ix = mushiX - 58f; val iy = chao - 218f
                p.style = Paint.Style.STROKE; p.strokeWidth = 5f
                p.color = Color.argb((k * 255f).toInt(),
                    255, 236, 150)
                for (i in 0 until 8) {
                    val ang = i * 0.7854f + 0.4f
                    c.drawLine(ix + cos(ang) * 14f,
                        iy + sin(ang) * 14f,
                        ix + cos(ang) * (14f + 44f * k),
                        iy + sin(ang) * (14f + 44f * k), p)
                }
                p.style = Paint.Style.FILL
                c.drawCircle(ix, iy, 13f * k + 4f, p)
                textoInclinado(c, "POW!", ix - 62f, iy - 14f,
                    34f, Color.rgb(250, 204, 21))
            }
            // Plateia do show em silhueta na frente (cabecas e
            // bracos pra cima), sem cobrir os amigos
            p.color = Color.rgb(5, 4, 14)
            for (i in 0 until 22) {
                val cx = 16f + i * 44f + (i % 3) * 6f
                val cy = 530f + (i % 4) * 3f + camY
                if (cy > VH + 40f) continue
                val pula = sin(tempoGlobal * 5f + i * 1.3f) * 3f
                c.drawCircle(cx, cy - 9f + pula, 17f, p)
                c.drawOval(RectF(cx - 26f, cy + 2f + pula,
                    cx + 26f, cy + 36f + pula), p)
                if (i % 5 == 2) {
                    p.strokeWidth = 9f
                    p.strokeCap = Paint.Cap.ROUND
                    c.drawLine(cx + 14f, cy + 8f + pula,
                        cx + 30f, cy - 34f + pula, p)
                    p.strokeCap = Paint.Cap.BUTT
                }
            }
        }
        val pl = suavizar((t - 5.6f) / 1.5f)
        if (pl > 0f) {
            desenharLogo(c, 228f - (1f - pl) * 120f,
                340f * (0.6f + 0.4f * pl))
            texto(c, "By DarknessMetal7", 480f, 442f, 21f,
                Color.rgb(216, 180, 254), negrito = false)
        }
        if (t > 7.4f) {
            painelInclinado(c, 280f, 462f, 680f, 514f, true, 22f)
            val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
            textoInclinado(c, "TOQUE PARA COMEÇAR", 480f, 500f,
                33f, if (aceso) Color.rgb(250, 204, 21)
                else Color.rgb(255, 240, 190))
        }
        texto(c, "toque pula a abertura", 480f, 24f, 14f,
            Color.argb(170, 200, 180, 230), negrito = false)
    }

    /** Tabela de pontuacoes estilo fliperama + entrada de
     *  iniciais quando tem recorde novo. */
    private fun desenharPontuacoes(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        cabecalhoMenu(c, "PONTUAÇÕES", "melhores pontuações do arcade")
        painelInclinado(c, 232f, 128f, 728f,
            if (entradaRecordePendente) 418f else 478f, false, 20f)
        if (pontuacoesAutomatica)
            botoes["pontuacoesToque"] = RectF(0f, 0f, VW, VH)
        val passo = if (entradaRecordePendente) 26f else 30f
        val y0 = 160f
        for ((i, recorde) in recordes.withIndex()) {
            val y = y0 + i * passo
            val destaque = i == recordeNovoIdx
            if (destaque || i == 0) {
                p.color = if (destaque)
                    Color.argb(120, 250, 204, 21)
                else Color.argb(55, 139, 92, 246)
                c.drawRoundRect(RectF(252f, y - 21f, 708f,
                    y + 7f), 8f, 8f, p)
            }
            val cor = when {
                destaque -> Color.rgb(250, 204, 21)
                i == 0 -> Color.rgb(255, 236, 170)
                else -> Color.WHITE
            }
            texto(c, "${i + 1}º", 292f, y, 22f, cor,
                Paint.Align.RIGHT)
            texto(c, recorde.iniciais, 330f, y, 24f, cor,
                Paint.Align.LEFT)
            texto(c, recorde.lutador, 448f, y, 19f,
                Color.rgb(216, 180, 254), Paint.Align.LEFT,
                negrito = false)
            texto(c, String.format("%06d", recorde.pontos),
                692f, y, 24f, cor, Paint.Align.RIGHT)
        }
        if (entradaRecordePendente) {
            // Entrada de iniciais estilo arcade: 3 letras,
            // setas pra cima/baixo em cada uma
            val painel = RectF(196f, 424f, 764f, 530f)
            caixa(c, painel, Color.argb(232, 14, 7, 30),
                Color.rgb(250, 204, 21), 14f)
            texto(c, "NOVO RECORDE! " +
                String.format("%06d", pontuacaoArcade) +
                " PTS · SUAS INICIAIS", 480f, 450f, 21f,
                Color.rgb(250, 204, 21))
            for (i in 0..2) {
                val cx = 352f + i * 72f
                val selecionado = i == inicialSlot
                val rCima = RectF(cx - 28f, 456f, cx + 28f, 482f)
                val rBaixo = RectF(cx - 28f, 508f, cx + 28f, 530f)
                val rLetra = RectF(cx - 30f, 480f, cx + 30f, 510f)
                botoes["iniCima$i"] = rCima
                botoes["iniBaixo$i"] = rBaixo
                botoes["iniSlot$i"] = rLetra
                caixa(c, rLetra,
                    if (selecionado) Color.rgb(109, 40, 217)
                    else Color.argb(220, 20, 10, 38),
                    if (selecionado) Color.rgb(250, 204, 21)
                    else Color.rgb(139, 92, 246), 8f)
                texto(c, "▲", cx, 478f, 20f,
                    Color.rgb(250, 204, 21))
                texto(c, letrasIniciais[iniciaisIdx[i]]
                    .toString(), cx, 504f, 30f, Color.WHITE)
                texto(c, "▼", cx, 528f, 18f,
                    Color.rgb(250, 204, 21))
            }
            val rConfirmar = RectF(580f, 462f, 756f, 512f)
            botoes["confirmarRecorde"] = rConfirmar
            caixa(c, rConfirmar, Color.rgb(109, 40, 217),
                Color.rgb(250, 204, 21), 12f)
            texto(c, "CONFIRMAR", 668f, 495f, 21f, Color.WHITE)
            val rPular = RectF(212f, 462f, 300f, 512f)
            botoes["pularRecorde"] = rPular
            caixa(c, rPular, Color.argb(220, 20, 10, 38),
                Color.rgb(139, 92, 246), 12f)
            texto(c, "PULAR", 256f, 496f, 20f, Color.WHITE)
        } else if (pontuacoesAutomatica) {
            if ((tempoGlobal * 1.4f) % 1f < 0.72f)
                texto(c, "TOQUE PARA JOGAR", 480f, 512f, 28f,
                    Color.rgb(250, 204, 21))
        } else {
            if (recordeNovoIdx >= 0)
                texto(c, "recorde salvo na tabela!", 480f, 484f,
                    19f, Color.rgb(134, 239, 172), negrito = false)
            botaoVoltarMenu(c, "voltar", 480f, 510f)
        }
    }

    /** Final do personagem: pose de vitoria de verdade,
     *  texto revelando linha a linha, cenario atras. */
    private fun desenharEnding(c: Canvas) {
        val bmp = obterCenario()
        if (bmp != null) {
            p.isFilterBitmap = false // cenario pixel: nearest
            p.colorFilter = null
            c.drawBitmap(bmp, null, RectF(0f, 0f, VW, VH), p)
            p.color = Color.argb(150, 5, 3, 12)
            c.drawRect(0f, 0f, VW, VH, p)
        } else desenharFundoMenu(c)
        botoes["endingContinuar"] = RectF(0f, 0f, VW, VH)
        val def = LUTADORES[endingIdx]
        // Campeao em pose de vitoria (mesma pose da tela de
        // vitoria: fase/vencedor temporarios so pro desenho)
        val lut = Lutador(def, 238f, 0, skinEscolhida[endingIdx])
        if (endingIdx == ASSOMBRADO_IDX) lut.assombrado = true
        p.color = Color.argb(140, 0, 0, 0)
        c.drawOval(RectF(150f, CHAO - 4f, 326f, CHAO + 14f), p)
        val faseAntiga = fase
        val vencedorAntigo = vencedorRound
        fase = 3
        vencedorRound = lut
        desenharLutador(c, lut, 238f, CHAO + 6f, 1, 0.96f)
        fase = faseAntiga
        vencedorRound = vencedorAntigo
        // Painel do texto do final
        painelInclinado(c, 416f, 44f, 932f, 438f, false, 22f)
        texto(c, "FINAL", 674f, 96f, 42f,
            Color.rgb(250, 204, 21))
        texto(c, if (endingIdx == ASSOMBRADO_IDX)
            "ASSOMBRADO · O CHEFÃO" else def.nomeCompleto,
            674f, 134f, 27f, Color.WHITE)
        texto(c, def.titulo, 674f, 162f, 18f,
            Color.rgb(216, 180, 254), negrito = false)
        val linhas = textosEnding(endingIdx)
        for ((i, linha) in linhas.withIndex()) {
            // Linha a linha, com fade, igual final de arcade
            val alfa = ((tempoTela - i * 0.85f) / 0.6f)
                .coerceIn(0f, 1f)
            if (alfa <= 0f) continue
            texto(c, linha, 452f, 208f + i * 36f, 21f,
                Color.argb((alfa * 255f).toInt(), 255, 255, 255),
                Paint.Align.LEFT, negrito = false)
        }
        texto(c, "PONTOS DO ARCADE: " +
            String.format("%06d", pontuacaoArcade),
            674f, 414f, 20f, Color.rgb(250, 204, 21))
        texto(c, "OBRIGADO POR JOGAR!", 480f, 492f, 30f,
            Color.WHITE)
        painelInclinado(c, 352f, 502f, 608f, 536f, true, 16f)
        textoInclinado(c, "CONTINUAR ▶", 480f, 528f, 22f,
            Color.WHITE)
    }

    private fun desenharCreditos(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        cabecalhoMenu(c, "CRÉDITOS", "quem fez o jogo")
        // Amigos nas laterais, painel com os nomes no meio
        desenharLutador(c, lutadorMenu(0), 104f, 540f, 1, 0.72f,
            idleForcado = true)
        desenharLutador(c, lutadorMenu(5), 856f, 540f, -1, 0.72f,
            idleForcado = true)
        val deslize = (1f - entradaMenu(0f)) * 36f
        painelInclinado(c, 196f, 140f + deslize, 764f, 452f + deslize,
            false, 22f)
        desenharLogo(c, 208f + deslize, 150f)
        textoInclinado(c, "Aquela Galera The Fighting Game", 480f,
            310f + deslize, 27f, Color.WHITE)
        texto(c, "By DarknessMetal7", 480f, 344f + deslize, 26f,
            Color.rgb(216, 180, 254))
        texto(c, "Darkness Of The Moon · Batuta, O Barbudo " +
            "(death metal/punk)", 480f, 378f + deslize, 17f,
            Color.rgb(216, 180, 254), negrito = false)
        texto(c, "Nuscas Samambaia (programação, no tempo dele) · " +
            "Piu Pói Pangua (rap · mordomia · quack!)", 480f,
            402f + deslize, 17f, Color.rgb(216, 180, 254),
            negrito = false)
        texto(c, "Mushi Sales Mushimba (talento · drama · " +
            "programação) · Alex Freire (dramático)", 480f,
            426f + deslize, 17f, Color.rgb(216, 180, 254),
            negrito = false)
        botaoVoltarMenu(c, "voltar", 480f, 495f)
    }

    /** Titulo mais legal (0.16.0): mesma praca a noite da
     *  intro ja no ceu ao luar, logo grande moderno, fileira
     *  dos amigos embaixo (sprites do jogo) e placa inclinada
     *  TOQUE PARA COMECAR piscando. */
    private fun desenharTitulo(c: Canvas) {
        // Mesmo ceu ao luar do fim da intro (camera ja subiu),
        // logo grande intacta, amigos fieis emoldurando dos
        // lados e placa inclinada pulsante (0.18.0, sem chamas)
        desenharPracaNoite(c, 400f)
        botoes["comecar"] = RectF(0f, 0f, VW, VH)
        desenharLogo(c, 178f, 300f)
        texto(c, "By DarknessMetal7", 480f, 366f, 20f,
            Color.rgb(216, 180, 254), negrito = false)
        for (i in 0..5) {
            val ax = posicoesTitulo[i]
            val sobe = (1f - entradaMenu(i * 0.06f)) * 30f
            p.color = Color.argb(140, 0, 0, 0)
            c.drawOval(RectF(ax - 46f, 538f, ax + 46f, 552f), p)
            desenharLutador(c, lutadorMenu(i), ax, 552f + sobe,
                if (ax < 480f) 1 else -1, 0.48f, idleForcado = true)
        }
        painelInclinado(c, 330f, 392f, 630f, 444f, true, 22f)
        val aceso = (tempoGlobal * 1.4f) % 1f < 0.72f
        textoInclinado(c, "TOQUE PARA COMEÇAR", 480f, 428f, 30f,
            if (aceso) Color.rgb(250, 204, 21)
            else Color.rgb(255, 240, 190))
        retTemp.set(292f, 452f, 668f, 478f)
        p.color = Color.argb(190, 10, 8, 24)
        c.drawRoundRect(retTemp, 8f, 8f, p)
        texto(c, "sem tocar, a demonstração começa sozinha", 480f,
            471f, 15f, Color.rgb(200, 180, 230), negrito = false)
        texto(c, "versão 0.30.7", 36f, 34f, 15f,
            Color.rgb(200, 180, 230), Paint.Align.LEFT,
            negrito = false)
    }

    private fun desenharMenu(c: Canvas) {
        // Menu moderno (0.18.0) combinando com a logo opcao 1:
        // logo a esquerda, opcoes em paineis inclinados com
        // icone e descricao, amigos fieis grandes a direita
        // (Batuta, Darkness magrinho de cabelao roxo e Alex),
        // fundo luar/praca/show metal, sem chamas nas pontas.
        // Itens entram deslizando um apos o outro.
        desenharFundoMenu(c)
        val deslizeDir = (1f - entradaMenu(0.08f)) * 70f
        desenharLutador(c, lutadorMenu(1), 618f + deslizeDir, 530f,
            1, 0.74f, idleForcado = true)
        desenharLutador(c, lutadorMenu(5), 884f + deslizeDir, 530f,
            -1, 0.78f, idleForcado = true)
        desenharLutador(c, lutadorMenu(0), 752f + deslizeDir, 540f,
            -1, 1.0f, idleForcado = true)
        desenharLogoEm(c, 288f, 104f, 196f)
        for ((i, nome) in opcoesMenu.withIndex()) {
            val y = 214f + i * 50f
            val deslize = (1f - entradaMenu(i * 0.07f)) * -52f
            botoes["menu$i"] = RectF(48f, y, 528f, y + 43f)
            painelInclinado(c, 48f + deslize, y, 528f + deslize,
                y + 43f, i == 0, 18f)
            iconeMenu(c, i, 94f + deslize, y + 21f,
                if (i == 0) Color.rgb(250, 204, 21)
                else Color.rgb(216, 180, 254), 0.95f)
            textoInclinado(c, nome, 128f + deslize, y + 31f, 27f,
                Color.WHITE, Paint.Align.LEFT)
            texto(c, descricoesMenu[i], 488f + deslize, y + 28f,
                14f, if (i == 0) Color.rgb(255, 236, 170)
                else Color.rgb(200, 180, 230), Paint.Align.RIGHT,
                negrito = false)
        }
        texto(c, "versão 0.30.7 · toque numa opção", 52f, 532f,
            14f, Color.rgb(200, 180, 230), Paint.Align.LEFT,
            negrito = false)
    }

    /**
     * Escolha do formato (0.17.0), tela do ARCADE e do VS:
     * tres cartoes grandes 1 VS 1 SOLO / 2 VS 2 DUPLA /
     * 3 VS 3 TEAM com os lutadores em fileira. No VS, a barra
     * de baixo alterna VS CPU / VS JOGADOR tocando nas setas
     * dos lados (esquerda/direita) ou no meio; escolhendo o
     * formato com VS JOGADOR, abre as conexoes (Bluetooth /
     * Wireless sem internet / Wi-Fi com internet).
     */
    private val lutadoresFormato = mutableListOf<Lutador>()

    private fun desenharFormato(c: Canvas) {
        // Cartoes inclinados grandes (0.18.0): o formato
        // escolhido levanta e ganha borda dourada pulsante;
        // no VS a barra de baixo alterna VS CPU / VS JOGADOR
        // nas setas dos lados (mesma logica da 0.17.0)
        desenharFundoMenu(c, comLua = false)
        cabecalhoMenu(c, if (formatoParaArcade) "ARCADE" else "VS",
            if (formatoParaArcade)
                "escolha o formato da escada até o chefão"
            else "escolha o formato da luta")
        for (i in 0..2) {
            val n = i + 1
            val nome = nomeFormato(n)
            val descricao = when (n) {
                1 -> "você sozinho contra um"
                2 -> "dois de cada lado, na ordem"
                else -> "time de três, estilo KOF"
            }
            val x0 = 52f + i * 296f
            val destaque = n == formatoN
            val sobe = (1f - entradaMenu(i * 0.09f)) * 30f
            val topo = 130f - (if (destaque) 7f else 0f) + sobe
            botoes["formato$n"] = RectF(x0, 123f, x0 + 272f, 386f)
            if (destaque) {
                p.color = Color.argb(60, 250, 204, 21)
                c.drawOval(RectF(x0 + 26f, 368f + sobe,
                    x0 + 246f, 402f + sobe), p)
            }
            painelInclinado(c, x0, topo, x0 + 272f, 386f + sobe,
                destaque, 22f)
            textoInclinado(c, "$n VS $n", x0 + 136f, topo + 54f,
                42f, Color.WHITE)
            texto(c, nome, x0 + 136f, topo + 86f, 23f,
                Color.rgb(250, 204, 21))
            for (k in 0 until n) {
                val ax = x0 + 136f + (k - (n - 1) / 2f) * 84f
                val idx = (i * 2 + k) % 6
                val respiro = if (destaque)
                    sin(tempoGlobal * 3.2f + k) * 3f else 0f
                desenharLutador(c, lutadorMenu(idx), ax,
                    362f + sobe + respiro, 1, 0.38f,
                    idleForcado = true)
            }
            texto(c, descricao, x0 + 136f, 380f + sobe, 14f,
                Color.rgb(200, 180, 230), negrito = false)
        }
        if (!formatoParaArcade) {
            val barra = RectF(202f, 402f, 758f, 458f)
            botoes["vsTipo"] = barra
            botoes["vsTipoEsq"] = RectF(barra.left, barra.top,
                barra.left + 84f, barra.bottom)
            botoes["vsTipoDir"] = RectF(barra.right - 84f, barra.top,
                barra.right, barra.bottom)
            painelInclinado(c, barra.left, barra.top, barra.right,
                barra.bottom, true, 18f)
            for (lado in 0..1) {
                val cx = if (lado == 0) 244f else 716f
                caminhoPainel.reset()
                caminhoPainel.moveTo(cx - 26f, 408f)
                caminhoPainel.lineTo(cx + 26f, 408f)
                caminhoPainel.lineTo(cx + 18f, 452f)
                caminhoPainel.lineTo(cx - 34f, 452f)
                caminhoPainel.close()
                p.color = Color.rgb(109, 40, 217)
                c.drawPath(caminhoPainel, p)
                texto(c, if (lado == 0) "◀" else "▶", cx - 4f,
                    440f, 26f, Color.WHITE)
            }
            textoInclinado(c, if (vsContraJogador) "VS JOGADOR"
                else "VS CPU", 480f, 436f, 31f, Color.WHITE)
            texto(c, if (vsContraJogador)
                "contra um amigo, cada um no seu aparelho"
                else "você monta os dois times",
                480f, 454f, 14f, Color.rgb(200, 180, 230),
                negrito = false)
        } else {
            painelInclinado(c, 202f, 402f, 758f, 458f, false, 18f)
            texto(c, "eliminação estilo KOF: quem vence fica " +
                "em campo com a vida restante +15%",
                480f, 438f, 16f, Color.rgb(200, 180, 230),
                negrito = false)
        }
        botaoVoltarMenu(c, "voltar", 480f, 495f)
    }

    /** Quebra texto longo em linhas pra caber na tela PvP. */
    private fun quebrarTexto(textoLongo: String,
            maxChars: Int): List<String> {
        val linhas = mutableListOf<String>()
        for (paragrafo in textoLongo.split("\n")) {
            var resto = paragrafo.trim()
            while (resto.length > maxChars) {
                var corte = resto.lastIndexOf(' ', maxChars)
                if (corte <= 0) corte = maxChars
                linhas.add(resto.substring(0, corte).trim())
                resto = resto.substring(corte).trim()
            }
            if (resto.isNotEmpty()) linhas.add(resto)
        }
        return linhas
    }

    private fun botaoPvp(c: Canvas, chave: String, y: Float,
            titulo: String, descricao: String,
            destaque: Boolean = false, icone: Int = -1) {
        val r = RectF(196f, y, 764f, y + 64f)
        botoes[chave] = r
        painelInclinado(c, r.left, r.top, r.right, r.bottom,
            destaque, 20f)
        if (icone >= 0) iconeMenu(c, icone, 252f, y + 32f,
            if (destaque) Color.rgb(250, 204, 21)
            else Color.rgb(216, 180, 254), 1.15f)
        if (descricao.isEmpty()) {
            textoInclinado(c, titulo, 480f, y + 41f, 26f,
                Color.WHITE)
        } else {
            textoInclinado(c, titulo, 292f, y + 32f, 26f,
                Color.WHITE, Paint.Align.LEFT)
            texto(c, descricao, 294f, y + 55f, 15f,
                Color.rgb(200, 180, 230), Paint.Align.LEFT,
                negrito = false)
            texto(c, "›", 724f, y + 44f, 34f,
                if (destaque) Color.rgb(250, 204, 21)
                else Color.rgb(216, 180, 254))
        }
    }

    /** Tela VS JOGADOR (0.18.0): conexoes em paineis
     *  inclinados com icone (Bluetooth local, Wireless/
     *  Wi-Fi Direct sem internet, Wi-Fi com internet pelo
     *  IP), depois CRIAR SALA / ENTRAR NA SALA e o status.
     *  Amigos fieis nas laterais. Logica igual a 0.17.0. */
    private fun desenharPvp(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        desenharLutador(c, lutadorMenu(0), 92f, 540f, 1, 0.72f,
            idleForcado = true)
        desenharLutador(c, lutadorMenu(5), 868f, 540f, -1, 0.72f,
            idleForcado = true)
        cabecalhoMenu(c, "VS JOGADOR",
            rotuloFormato() + " — jogue contra um amigo, " +
                "cada um no seu celular")
        when (pvpEtapa) {
            0 -> {
                botaoPvp(c, "pvpBluetooth", 132f,
                    "BLUETOOTH (LOCAL)",
                    "lado a lado pelo Bluetooth, sem internet",
                    icone = 6)
                botaoPvp(c, "pvpLocal", 208f,
                    "WIRELESS / WI-FI DIRECT",
                    "sem internet, lado a lado, sem roteador",
                    destaque = true, icone = 7)
                botaoPvp(c, "pvpOnline", 284f,
                    "WI-FI COM INTERNET",
                    "online pelo IP do amigo (porta $PVP_PORTA)",
                    icone = 8)
                botaoPvp(c, "pvpVoltar", 360f, "◀  VOLTAR", "")
                retTemp.set(252f, 438f, 708f, 466f)
                p.color = Color.argb(190, 10, 8, 24)
                c.drawRoundRect(retTemp, 8f, 8f, p)
                texto(c, "um cria a sala e o outro entra — " +
                    "os dois na mesma versão", 480f, 458f, 15f,
                    Color.rgb(200, 180, 230), negrito = false)
            }
            1 -> {
                texto(c, when {
                    pvpBluetooth -> "BLUETOOTH: um cria a sala e " +
                        "o outro entra, celulares lado a lado"
                    pvpLocal -> "WIRELESS SEM INTERNET: um cria " +
                        "a sala e o outro entra, por perto"
                    else -> "WI-FI COM INTERNET: um cria a sala " +
                        "e passa o IP pro outro"
                }, 480f, 148f, 17f, Color.rgb(200, 180, 230),
                    negrito = false)
                botaoPvp(c, "pvpCriar", 168f, "CRIAR SALA",
                    "você é o JOGADOR 1 e escolhe cenário e tempo",
                    destaque = true, icone = 5)
                botaoPvp(c, "pvpEntrar", 252f, "ENTRAR NA SALA",
                    "você é o JOGADOR 2", icone = 1)
                botaoPvp(c, "pvpVoltar", 336f, "◀  VOLTAR", "")
            }
            else -> {
                textoInclinado(c, when {
                    pvpBluetooth -> "BLUETOOTH (LOCAL)"
                    pvpLocal -> "WIRELESS / WI-FI DIRECT"
                    else -> "WI-FI COM INTERNET"
                }, 480f, 152f, 26f, Color.rgb(250, 204, 21))
                painelInclinado(c, 226f, 172f, 734f, 416f,
                    false, 20f)
                // Status claro em pt-BR + detalhe (IP, aparelho...)
                var y = 224f
                for (linhaTxt in quebrarTexto(pvpStatus, 40)) {
                    texto(c, linhaTxt, 480f, y, 25f, Color.WHITE)
                    y += 33f
                }
                if (pvpDetalhe.isNotEmpty()) {
                    y += 8f
                    for (linhaTxt in quebrarTexto(pvpDetalhe, 50)) {
                        texto(c, linhaTxt, 480f, y, 17f,
                            Color.rgb(200, 180, 230), negrito = false)
                        y += 24f
                    }
                }
                if (!pvpConectado) {
                    // Pontinhos de espera animados
                    for (i in 0..2) {
                        val aceso = ((tempoGlobal * 2.2f).toInt() % 3) == i
                        p.color = if (aceso)
                            Color.rgb(250, 204, 21)
                        else Color.argb(90, 250, 204, 21)
                        c.drawCircle(456f + i * 24f, 392f, 6f, p)
                    }
                }
                botaoPvp(c, "pvpCancelar", 436f, "CANCELAR",
                    "encerra a conexão e volta ao menu")
            }
        }
    }

    /** Aviso de conexao perdida (pausa a luta/selecao). */
    private fun desenharConexaoPerdida(c: Canvas) {
        p.color = Color.argb(185, 0, 0, 0)
        c.drawRect(0f, 0f, VW, VH, p)
        painelInclinado(c, 190f, 150f, 770f, 400f, true, 22f)
        textoInclinado(c, "CONEXÃO PERDIDA", 480f, 212f, 42f,
            Color.rgb(248, 113, 113))
        var y = 254f
        for (linhaTxt in quebrarTexto(pvpMotivoPerda, 44)) {
            texto(c, linhaTxt, 480f, y, 22f, Color.WHITE,
                negrito = false)
            y += 30f
        }
        botoes["pvpMenuPerda"] = RectF(310f, 318f, 650f, 374f)
        painelInclinado(c, 310f, 318f, 650f, 374f, true, 16f)
        textoInclinado(c, "VOLTAR AO MENU", 480f, 355f, 27f,
            Color.WHITE)
    }


    /** ASSOMBRADO forma padrao (0.9.32): silhueta de PESSOA em
     *  proporcao KOF, reaproveitando o sprite idle do Darkness
     *  escurecido (preto solido + contorno roxo fino + olhos em
     *  fenda na cor da skin). Antes era um boneco vetorial de
     *  poligonos, fora de proporcao e feio; agora e o mesmo corpo,
     *  altura e pixel-art dos outros lutadores. Usado no retrato,
     *  na celula da grade e na reserva sem sprite; na luta/selecao
     *  grande quem desenha e o desenharSprite (silhueta do estilo
     *  copiado, na pose do momento). Origem = pes, olhando pra
     *  direita (quem chama espelha se precisar). */
    private fun desenharAssombradoForma(c: Canvas, altura: Float,
            corOlhos: Int, piscando: Boolean = false,
            alfa: Int = 255, aura: Boolean = true) {
        val bmp = obterSprite(LUTADORES[0], 1, "idle") ?: return
        val largura = altura * bmp.width / bmp.height
        val destino = RectF(-largura / 2f, -altura, largura / 2f, 0f)
        p.colorFilter = null; p.style = Paint.Style.FILL
        if (aura) {
            val pulso = 0.5f + 0.5f * sin(tempoGlobal * 6f)
            p.color = Color.argb((alfa * (70 + pulso * 45) / 255f).toInt(),
                46, 8, 78)
            c.drawOval(RectF(destino.left - altura * 0.10f,
                destino.top - altura * 0.03f,
                destino.right + altura * 0.10f, altura * 0.02f), p)
        }
        p.isFilterBitmap = false // nearest, igual aos lutadores
        // Contorno roxo fino integrado (silhueta deslocada)
        p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
            0f, 0f, 0f, 0f, 92f, 0f, 0f, 0f, 0f, 40f,
            0f, 0f, 0f, 0f, 150f, 0f, 0f, 0f,
            0.75f * alfa / 255f, 0f)))
        val contorno = max(1.2f, altura * 0.007f)
        for ((ox, oy) in listOf(-contorno to 0f, contorno to 0f,
                0f to -contorno, 0f to contorno)) {
            c.drawBitmap(bmp, null, RectF(destino.left + ox,
                destino.top + oy, destino.right + ox,
                destino.bottom + oy), p)
        }
        // Corpo preto solido (piscando = roxo no impacto)
        p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
            0f, 0f, 0f, 0f, if (piscando) 110f else 4f,
            0f, 0f, 0f, 0f, if (piscando) 36f else 2f,
            0f, 0f, 0f, 0f, if (piscando) 160f else 12f,
            0f, 0f, 0f, alfa / 255f, 0f)))
        c.drawBitmap(bmp, null, destino, p)
        p.colorFilter = null
        // Olhos em fenda na altura do rosto (idle do Darkness:
        // rosto a direita do centro), brilhando na cor da skin
        val olhoY = -altura * 0.918f
        val olhoX = largura * 0.13f
        val sep = largura * 0.055f
        val raio = max(1.2f, altura * 0.008f)
        p.color = Color.argb(alfa * 110 / 255, Color.red(corOlhos),
            Color.green(corOlhos), Color.blue(corOlhos))
        c.drawCircle(olhoX - sep, olhoY, raio * 1.5f, p)
        c.drawCircle(olhoX + sep, olhoY, raio * 1.5f, p)
        p.style = Paint.Style.STROKE; p.strokeCap = Paint.Cap.ROUND
        p.strokeWidth = raio * 1.15f
        p.color = Color.argb(alfa, Color.red(corOlhos),
            Color.green(corOlhos), Color.blue(corOlhos))
        c.drawLine(olhoX - sep - raio * 1.8f, olhoY - raio * 0.7f,
            olhoX - sep + raio * 1.8f, olhoY + raio * 0.4f, p)
        c.drawLine(olhoX + sep + raio * 1.8f, olhoY - raio * 0.7f,
            olhoX + sep - raio * 1.8f, olhoY + raio * 0.4f, p)
        p.style = Paint.Style.FILL
    }

    /** Recorte do rosto no retrato (0.30.4, HUD retrato Opcao A
     *  escolhida pelo Guigo 2026-12-17): fracoes (x0,x1) da
     *  largura do sprite idle, quadrado a partir do topo --
     *  rosto/ombros limpos, sem esticar. Assombrado usa a pasta
     *  "guigo" (recorte do Darkness .32-.76) na selecao/chips e
     *  o recorte do estilo copiado na luta (def = estilo),
     *  sempre em silhueta com olhos na cor da skin. */
    private fun recorteRosto(pasta: String): Pair<Float, Float> =
        when (pasta) {
            "rodolpho" -> 0.50f to 0.88f
            "nuscas" -> 0.42f to 0.82f
            "piu" -> 0.42f to 0.90f
            "mushi" -> 0.44f to 0.86f
            "alex" -> 0.54f to 0.96f
            else -> 0.32f to 0.76f // guigo / Assombrado
        }

    /** Centro dos olhos dentro do recorte do rosto (fracao do
     *  quadrado), medido nos sprites idle: so pra silhueta do
     *  Assombrado/time oculto acender os olhos no lugar certo. */
    private fun olhosNoRecorte(pasta: String): Pair<Float, Float> =
        when (pasta) {
            "rodolpho" -> 0.52f to 0.34f
            "nuscas" -> 0.78f to 0.40f
            "piu" -> 0.62f to 0.44f
            "mushi" -> 0.66f to 0.52f
            "alex" -> 0.60f to 0.42f
            else -> 0.68f to 0.36f // guigo / Assombrado
        }

    /** Retrato FIXO (foto, sem animacao): recorte quadrado do
     *  rosto/ombros do sprite idle da skin (Opcao A, 0.30.4),
     *  proporcao preservada em qualquer caixa (encaixa o
     *  quadrado no meio, sem esticar), fundo roxo escuro
     *  (26,12,48) e espelho do lado direito pra olhar pro
     *  centro da tela. Com corMoldura (HUD da luta): moldura
     *  quadrada estilo KOF classico -- amarela jogador da
     *  esquerda, vermelha o da direita -- com filete escuro
     *  por dentro. Sem corMoldura (chips/VS): caixa roxa
     *  arredondada de sempre. Em silhueta/chefao: preto solido
     *  com contorno roxo e olhos em fenda brilhantes. */
    private fun desenharRetrato(c: Canvas, def: LutadorDef, skin: Int,
            r: RectF, silhueta: Boolean = false,
            chefe: Boolean = false, corMoldura: Int? = null) {
        if (corMoldura != null) {
            p.style = Paint.Style.FILL
            p.color = Color.rgb(26, 12, 48)
            c.drawRect(r, p)
        } else {
            caixa(c, r, Color.rgb(26, 12, 48),
                Color.rgb(139, 92, 246), 10f)
        }
        val bmp = obterSprite(def, skin, "idle")
        if (bmp != null) {
            val (fx0, fx1) = recorteRosto(def.pasta)
            val srcX0 = (bmp.width * fx0).toInt()
            val srcX1 = (bmp.width * fx1).toInt()
            val srcLado = min(srcX1 - srcX0, bmp.height)
            val src = Rect(srcX0, 0, srcX0 + srcLado, srcLado)
            // Quadrado encaixado no meio da caixa: nunca estica
            val margem = if (corMoldura != null) 3f else 4f
            val lado = min(r.width(), r.height()) - margem * 2f
            val dst = RectF(r.centerX() - lado / 2f,
                r.centerY() - lado / 2f,
                r.centerX() + lado / 2f,
                r.centerY() + lado / 2f)
            val emSilhueta = silhueta || chefe ||
                def.nome == "ASSOMBRADO"
            c.save()
            c.clipRect(dst)
            // Lado direito espelha: rosto olhando pro centro
            if (r.centerX() > 480f) {
                c.translate(dst.centerX() * 2f, 0f)
                c.scale(-1f, 1f)
            }
            // Foto fixa: filtro ligado pra reduzir sem picotar
            // nem borrar (o recorte e maior que o destino)
            p.isFilterBitmap = true
            if (emSilhueta) {
                // Contorno roxo fino (silhueta deslocada)
                p.colorFilter = ColorMatrixColorFilter(
                    ColorMatrix(floatArrayOf(
                        0f, 0f, 0f, 0f, 92f,
                        0f, 0f, 0f, 0f, 40f,
                        0f, 0f, 0f, 0f, 150f,
                        0f, 0f, 0f, 0.8f, 0f)))
                val contorno = max(1.2f, lado * 0.02f)
                for ((ox, oy) in listOf(-contorno to 0f,
                        contorno to 0f, 0f to -contorno,
                        0f to contorno)) {
                    c.drawBitmap(bmp, src, RectF(dst.left + ox,
                        dst.top + oy, dst.right + ox,
                        dst.bottom + oy), p)
                }
                // Corpo preto solido
                p.colorFilter = ColorMatrixColorFilter(
                    ColorMatrix(floatArrayOf(
                        0f, 0f, 0f, 0f, 4f,
                        0f, 0f, 0f, 0f, 2f,
                        0f, 0f, 0f, 0f, 12f,
                        0f, 0f, 0f, 1f, 0f)))
            }
            c.drawBitmap(bmp, src, dst, p)
            p.colorFilter = null
            p.isFilterBitmap = false
            if (emSilhueta) {
                val corOlhos = if (chefe ||
                        def.nome == "ASSOMBRADO")
                    corOlhosAssombrado(skin)
                    else Color.rgb(255, 60, 60)
                val (fox, foy) = olhosNoRecorte(def.pasta)
                val olhoX = dst.left + dst.width() * fox
                val olhoY = dst.top + dst.height() * foy
                val sep = dst.width() * 0.055f
                val raio = max(1.2f, lado * 0.028f)
                p.color = Color.argb(110, Color.red(corOlhos),
                    Color.green(corOlhos), Color.blue(corOlhos))
                c.drawCircle(olhoX - sep, olhoY, raio * 1.6f, p)
                c.drawCircle(olhoX + sep, olhoY, raio * 1.6f, p)
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                p.strokeWidth = raio * 1.15f
                p.color = corOlhos
                c.drawLine(olhoX - sep - raio * 1.8f,
                    olhoY - raio * 0.7f,
                    olhoX - sep + raio * 1.8f,
                    olhoY + raio * 0.4f, p)
                c.drawLine(olhoX + sep + raio * 1.8f,
                    olhoY - raio * 0.7f,
                    olhoX + sep - raio * 1.8f,
                    olhoY + raio * 0.4f, p)
                p.style = Paint.Style.FILL
            }
            c.restore()
        }
        if (corMoldura != null) {
            // Moldura quadrada KOF: cor do jogador + filete
            // escuro por dentro, igual ao render aprovado
            p.style = Paint.Style.STROKE
            p.strokeWidth = 4f; p.color = corMoldura
            c.drawRect(RectF(r.left + 2f, r.top + 2f,
                r.right - 2f, r.bottom - 2f), p)
            p.strokeWidth = 2f; p.color = Color.rgb(10, 5, 24)
            c.drawRect(RectF(r.left + 5f, r.top + 5f,
                r.right - 5f, r.bottom - 5f), p)
            p.style = Paint.Style.FILL
        }
    }

    /** Fundo de arena da selecao: trelica, holofotes e brilho
     *  roxo/azul, so os efeitos/iluminacao/cores sao nossos. */
    private fun desenharFundoSelecao(c: Canvas) {
        // Mesmo fundo luar/praca dos menus (0.18.0) com os
        // holofotes da arena por cima, sem chamas
        desenharFundoMenu(c)
        p.color = Color.argb(70, 5, 3, 16)
        c.drawRect(0f, 0f, VW, VH, p)
        for (i in 0..2) {
            val hx = 300f + i * 180f
            caminhoPainel.reset()
            caminhoPainel.moveTo(hx, 66f)
            caminhoPainel.lineTo(hx - 115f, 435f)
            caminhoPainel.lineTo(hx + 115f, 435f)
            caminhoPainel.close()
            p.color = Color.argb(26, 125, 211, 252)
            c.drawPath(caminhoPainel, p)
            p.color = Color.argb(70, 125, 211, 252)
            c.drawCircle(hx, 82f, 30f, p)
            p.color = Color.argb(205, 205, 242, 255)
            c.drawCircle(hx, 82f, 15f, p)
        }
    }

    /** Quadrinho da grade: rosto/ombros do sprite idle preenchendo
     *  a celula alta, igual aos retratos da referencia. */
    private fun desenharCelulaSelecao(c: Canvas, def: LutadorDef, skin: Int, r: RectF) {
        p.color = Color.rgb(24, 10, 46)
        c.drawRect(r, p)
        if (def.nome == "ASSOMBRADO") {
            // Celula: a mesma silhueta de pessoa em guarda,
            // corpo inteiro, olhos na cor da skin
            c.save(); c.clipRect(r)
            c.translate(r.centerX(), r.bottom - 1f)
            desenharAssombradoForma(c, r.height() * 0.98f,
                corOlhosAssombrado(skin))
            c.restore()
            p.style = Paint.Style.STROKE
            p.strokeWidth = 1.5f
            p.color = Color.argb(220, 220, 228, 255)
            c.drawRect(r, p)
            p.style = Paint.Style.FILL
            return
        }
        val bmp = obterSprite(def, skin, "idle")
        if (bmp != null) {
            val src = Rect((bmp.width * 0.16f).toInt(), 0,
                (bmp.width * 0.84f).toInt(), (bmp.height * 0.38f).toInt())
            val dst = RectF(r.left + 1f, r.top + 1f, r.right - 1f, r.bottom - 1f)
            c.save()
            c.clipRect(dst)
            p.isFilterBitmap = false
            c.drawBitmap(bmp, src, dst, p)
            c.restore()
        }
        p.style = Paint.Style.STROKE
        p.strokeWidth = 1.5f
        p.color = Color.argb(220, 220, 228, 255)
        c.drawRect(r, p)
        p.style = Paint.Style.FILL
    }

    /** Nome grande com contorno colorido, como na referencia. */
    private fun textoContornoSelecao(c: Canvas, s: String, x: Float, y: Float,
                                     tam: Float, cor: Int, contorno: Int) {
        for ((dx, dy) in listOf(-2f to 0f, 2f to 0f, 0f to -2f, 0f to 2f,
                -2f to -2f, 2f to -2f, -2f to 2f, 2f to 2f)) {
            texto(c, s, x + dx, y + dy, tam, contorno)
        }
        texto(c, s, x, y, tam, cor)
    }

    /** "?" preto com vermelho e efeito de chamas (centro da grade):
     *  tocar gira a roleta e sorteia o personagem. */
    private fun desenharInterrogacao(c: Canvas, r: RectF) {
        // "?" dourado sobre cortes diagonais roxo/vermelho
        // limpos (0.18.0, sem chamas): tocar gira a roleta
        p.color = Color.argb(70, 220, 38, 38)
        c.drawOval(RectF(r.left - 14f, r.top - 14f,
            r.right + 14f, r.bottom + 14f), p)
        caixa(c, r, Color.rgb(8, 5, 20),
            if (roletaAtiva) Color.rgb(250, 204, 21)
            else Color.rgb(220, 38, 38), 6f)
        c.save()
        c.clipRect(RectF(r.left + 2f, r.top + 2f,
            r.right - 2f, r.bottom - 2f))
        val deslize = (tempoGlobal * 26f) % 30f
        for (k in -1..4) {
            val yy = r.top + 18f + k * 30f + deslize
            caminhoPainel.reset()
            caminhoPainel.moveTo(r.left + 4f, yy + 16f)
            caminhoPainel.lineTo(r.right - 4f, yy - 14f)
            caminhoPainel.lineTo(r.right - 4f, yy - 4f)
            caminhoPainel.lineTo(r.left + 4f, yy + 26f)
            caminhoPainel.close()
            p.color = if (k % 2 == 0)
                Color.argb(110, 124, 58, 237)
            else Color.argb(96, 220, 38, 38)
            c.drawPath(caminhoPainel, p)
        }
        c.restore()
        textoInclinado(c, "?", r.centerX(), r.centerY() + 24f,
            76f, Color.rgb(250, 204, 21))
        texto(c, if (roletaAtiva) "ROLETA..." else "ALEATÓRIO",
            r.centerX(), r.bottom - 8f, 12f, Color.WHITE)
    }

    /**
     * Selecao igualzinha ao layout da referencia que ele mandou, so
     * mudam efeitos/iluminacao/cores (preto/roxo metal): grade
     * grande de quadrinhos no centro, so os primeiros quadros com
     * os 6 personagens existentes e os outros com "?", um "?"
     * preto/vermelho com chamas no centro da grade (roleta do modo
     * aleatorio), imagem
     * grande de cada selecionado dos lados, nome grande, costume
     * no topo e Player 1/2 embaixo. Personagens sem alteracao.
     */
    private fun desenharSelecao(c: Canvas) {
        desenharFundoSelecao(c)
        val defJogador = LUTADORES[selJogador]
        val defCpu = LUTADORES[selCpu]
        // Uma roupa so (0.30.6): selecao sempre skin 1
        val skin = 1
        val skinCpu = 1
        // PvP: esquerda e sempre o host (PLAYER 1) e direita o
        // convidado (PLAYER 2), igual nos dois aparelhos. Cada
        // um edita o seu lado (selJogador = minha escolha,
        // selCpu = escolha do amigo vinda da rede).
        val euEsquerda = !ehPvp() || pvpHost
        val silhuetaDir = modo == Modo.ARCADE ||
            (modo == Modo.VERSUS && selFase == 0)
        val timeOutro = when {
            ehPvp() -> pvpTimeAmigo
            modo == Modo.VERSUS -> equipeCpu
            else -> emptyList()
        }
        fun listaTime(time: List<Int>): String =
            (time.map { LUTADORES[it].nome } +
                List(max(0, formatoN - time.size)) { "?" })
                .joinToString(" → ")
        val defEsq = if (euEsquerda) defJogador else defCpu
        val defDir = if (euEsquerda) defCpu else defJogador
        val skinEsqValor = if (euEsquerda) skin else skinCpu
        val skinDirValor = if (euEsquerda) skinCpu else skin

        // Imagem grande dos selecionados dos lados, atras da grade
        p.color = Color.argb(76, 168, 85, 247)
        c.drawOval(RectF(16f, 66f, 260f, 524f), p)
        p.color = Color.argb(64, 239, 68, 68)
        c.drawOval(RectF(700f, 66f, 944f, 524f), p)
        p.color = Color.argb(150, 0, 0, 0)
        c.drawOval(RectF(52f, 516f, 224f, 538f), p)
        c.drawOval(RectF(736f, 516f, 908f, 538f), p)
        // De frente um pro outro, se olhando, em qualquer combinacao:
        // esquerda olha pra direita (virado=1), direita pra esquerda
        // (virado=-1). A correcao do idle que nasce pra esquerda
        // (Darkness skin 1) fica centralizada em desenharSprite.
        val lutadorEsq = Lutador(defEsq, 138f, 0, skinEsqValor)
        if (defEsq.nome == "ASSOMBRADO") lutadorEsq.assombrado = true
        desenharLutador(c, lutadorEsq,
            138f, 542f, 1, 1.466f / defEsq.alturaEscala,
            idleForcado = true)
        // No 3 contra 3 o lado direito e o time da CPU ainda nao
        // sorteado: silhueta misteriosa, sem revelar quem vem
        val lutadorDir = Lutador(defDir, 822f, 1, skinDirValor)
        if (silhuetaDir) lutadorDir.silhuetaVisual = true
        if (defDir.nome == "ASSOMBRADO" && !silhuetaDir)
            lutadorDir.assombrado = true
        desenharLutador(c, lutadorDir,
            822f, 542f, -1, 1.466f / defDir.alturaEscala,
            idleForcado = true)

        // Topo centro: menu/voltar e o infinito, como na referencia
        val rVoltar = RectF(424f, 8f, 536f, 38f)
        botoes["voltar"] = rVoltar
        painelInclinado(c, rVoltar.left, rVoltar.top, rVoltar.right,
            rVoltar.bottom, false, 10f)
        texto(c, "≡ VOLTAR", 480f, 29f, 17f, Color.WHITE)
        // Infinito desenhado (dois aneis), igual ao da referencia
        p.style = Paint.Style.STROKE; p.strokeWidth = 4f
        p.color = Color.rgb(165, 220, 255)
        c.drawOval(RectF(456f, 56f, 480f, 76f), p)
        c.drawOval(RectF(480f, 56f, 504f, 76f), p)
        p.style = Paint.Style.FILL
        texto(c, when (modo) {
            Modo.ARCADE -> "ARCADE " + rotuloFormato() +
                " · ESCOLHA O " +
                "${min(formatoN, equipeJogador.size + 1)}º DO SEU TIME"
            Modo.VERSUS -> "VS CPU " + rotuloFormato() +
                if (selFase == 0) " · ESCOLHA O " +
                    "${min(formatoN, equipeJogador.size + 1)}º DO SEU TIME"
                else " · ESCOLHA O " +
                    "${min(formatoN, equipeCpu.size + 1)}º DA CPU"
            Modo.TREINO -> "MODO TREINO"
            Modo.PVP -> "VS JOGADOR " + rotuloFormato() +
                if (pvpHost) " · VOCÊ É O JOGADOR 1"
                else " · VOCÊ É O JOGADOR 2"
        }, 480f, 102f, 15f, Color.rgb(216, 180, 254), negrito = false)

        // Placas do topo: nome da roupa unica de cada lado
        // (0.30.6: sem troca de skin, sem botao, sem setas)
        texto(c, "1P", 14f, 24f, 15f, Color.rgb(250, 204, 21),
            Paint.Align.LEFT)
        texto(c, defEsq.skins[0], 250f, 24f, 13f,
            Color.rgb(216, 180, 254), Paint.Align.RIGHT, negrito = false)
        p.color = Color.rgb(250, 204, 21)
        c.drawRect(14f, 30f, 250f, 52f, p)
        texto(c, defEsq.nome, 132f, 47f, 16f, Color.rgb(30, 16, 8))
        texto(c, if (silhuetaDir) "sorteada" else defDir.skins[0],
            710f, 24f, 13f, Color.rgb(216, 180, 254),
            Paint.Align.LEFT, negrito = false)
        texto(c, "2P", 946f, 24f, 15f, Color.rgb(248, 113, 113),
            Paint.Align.RIGHT)
        p.color = Color.rgb(220, 38, 38)
        c.drawRect(710f, 30f, 946f, 52f, p)
        texto(c, if (silhuetaDir) "TIME DA CPU" else defDir.nome,
            828f, 47f, 16f, Color.WHITE)

        // Nome grande embaixo, na direcao da canela de cada selecionado
        painelInclinado(c, 6f, 408f, 270f, 452f, true, 16f)
        painelInclinado(c, 690f, 408f, 954f, 452f, false, 16f)
        textoInclinado(c, defEsq.nome, 138f, 442f, 36f,
            Color.WHITE)
        textoInclinado(c, if (silhuetaDir) "TIME DA CPU"
            else defDir.nome, 822f, 442f,
            if (silhuetaDir) 30f else 36f, Color.WHITE)
        texto(c, "${defEsq.apelido} · ${defEsq.titulo}", 138f, 470f,
            if ("${defEsq.apelido} · ${defEsq.titulo}".length > 34) 11.5f else 14f,
            Color.rgb(216, 180, 254), negrito = false)
        texto(c, if (silhuetaDir)
            if (modo == Modo.ARCADE)
                "times da escada + chefão no final"
            else "você monta o time da CPU depois"
            else "${defDir.apelido} · ${defDir.titulo}", 822f, 470f,
            if ("${defDir.apelido} · ${defDir.titulo}".length > 34) 11.5f else 14f,
            Color.rgb(216, 180, 254), negrito = false)

        // Grade grande no centro: 6 + 10 + 10 + 6 quadrinhos; so os
        // primeiros 6 tem personagem, todos os outros ficam vazios
        val celulaW = 38f
        val celulaH = 64f
        val linhas = listOf(6, 10, 10, 6)
        var indice = 0
        for ((linha, colunas) in linhas.withIndex()) {
            val larguraGrade = colunas * celulaW + (colunas - 1) * 2f
            val x0 = 480f - larguraGrade / 2f
            val y0 = 150f + linha * 66f
            for (coluna in 0 until colunas) {
                val r = RectF(x0 + coluna * 40f, y0,
                    x0 + coluna * 40f + celulaW, y0 + celulaH)
                if (indice < LUTADORES.size) {
                    val def = LUTADORES[indice]
                    botoes["lutador$indice"] = r
                    desenharCelulaSelecao(c, def, skinEscolhida[indice], r)
                    if (ehEliminacao() && indice in equipeJogador) {
                        // Ja esta no seu time: apagado, com o selo
                        // da ordem em que vai lutar (1º, 2º, 3º)
                        p.color = Color.argb(110, 0, 0, 0)
                        c.drawRect(r, p)
                        p.color = Color.rgb(250, 204, 21)
                        c.drawRect(r.left, r.top, r.left + 22f,
                            r.top + 17f, p)
                        texto(c, "${equipeJogador.indexOf(indice) + 1}º",
                            r.left + 11f, r.top + 14f, 12f,
                            Color.rgb(30, 16, 8))
                    }
                    if (ehEliminacao() && indice in timeOutro) {
                        p.color = Color.rgb(220, 38, 38)
                        c.drawRect(r.right - 22f, r.bottom - 17f,
                            r.right, r.bottom, p)
                        texto(c, "${timeOutro.indexOf(indice) + 1}º",
                            r.right - 11f, r.bottom - 4f, 12f,
                            Color.WHITE)
                    }
                    if (!silhuetaDir &&
                        (indice == selCpu && indice != selJogador ||
                        ehPvp() && indice == selCpu ||
                        escolhendoCpu() && indice == selCpu)) {
                        // Amigo/CPU: contorno vermelho por fora
                        // (no PvP pode ser o mesmo lutador que o meu)
                        val margem = if (indice == selJogador) 5f else 2f
                        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
                        p.color = Color.rgb(248, 113, 113)
                        c.drawRect(RectF(r.left - margem, r.top - margem,
                            r.right + margem, r.bottom + margem), p)
                        p.style = Paint.Style.FILL
                        p.color = Color.rgb(220, 38, 38)
                        c.drawRect(r.right - 20f, r.top, r.right, r.top + 16f, p)
                        texto(c, if (ehPvp() && pvpHost) "2P"
                            else if (ehPvp()) "1P" else "2P",
                            r.right - 10f, r.top + 13f, 11f, Color.WHITE)
                    }
                    if (indice == selJogador && !escolhendoCpu()) {
                        val aceso = (tempoGlobal * 2.5f) % 1f < 0.65f
                        p.style = Paint.Style.STROKE; p.strokeWidth = 4f
                        p.color = if (aceso) Color.rgb(250, 204, 21)
                            else Color.argb(100, 250, 204, 21)
                        c.drawRect(RectF(r.left - 2f, r.top - 2f,
                            r.right + 2f, r.bottom + 2f), p)
                        p.style = Paint.Style.FILL
                        p.color = Color.rgb(250, 204, 21)
                        c.drawRect(r.left, r.top, r.left + 20f, r.top + 16f, p)
                        texto(c, if (ehPvp() && !pvpHost) "2P" else "1P",
                            r.left + 10f, r.top + 13f, 11f,
                            Color.rgb(30, 16, 8))
                    }
                } else {
                    // Quadrinho vazio, esperando personagem futuro
                    p.color = Color.argb(205, 10, 8, 30)
                    c.drawRect(r, p)
                    p.style = Paint.Style.STROKE; p.strokeWidth = 1.5f
                    p.color = Color.argb(140, 180, 190, 255)
                    c.drawRect(r, p)
                    p.color = Color.argb(45, 139, 92, 246)
                    c.drawRect(RectF(r.left + 4f, r.top + 4f,
                        r.right - 4f, r.bottom - 4f), p)
                    p.style = Paint.Style.FILL
                    texto(c, "?", r.centerX(), r.centerY() + 11f, 30f,
                        Color.argb(165, 167, 139, 250))
                }
                indice++
            }
        }

        // "?" preto/vermelho com chamas no centro da grade: celula
        // 2x2 preenchendo exatamente os quatro quadrinhos atras dela
        // (colunas centrais das duas linhas do meio, incluindo o
        // respiro de 2px entre eles); tocar entra na roleta
        val rCentro = RectF(441f, 216f, 519f, 346f)
        botoes["aleatorio"] = rCentro
        desenharInterrogacao(c, rCentro)

        // Caixa larga do canto esquerdo so no Versus/Treino (trocar
        // oponente); no Arcade ela nao existe, sem quadrado vazio.
        if (modo == Modo.TREINO) {
            val rEsquerda = RectF(281f, 348f, 353f, 412f)
            caixa(c, rEsquerda, Color.argb(235, 12, 6, 28),
                Color.rgb(139, 92, 246), 4f)
            botoes["trocarCpu"] = rEsquerda
            texto(c, "OPONENTE", rEsquerda.centerX(), 368f, 12f,
                Color.rgb(248, 113, 113))
            texto(c, defCpu.nome, rEsquerda.centerX(), 388f, 14f, Color.WHITE)
            texto(c, "▶ TROCAR", rEsquerda.centerX(), 405f, 11f,
                Color.rgb(216, 180, 254), negrito = false)
        }
        // 3 contra 3: desfazer a ultima escolha do time
        if (ehEliminacao() && (timeEmMontagem().isNotEmpty() ||
            escolhendoCpu())) {
            val rDesfazer = RectF(281f, 348f, 353f, 412f)
            caixa(c, rDesfazer, Color.argb(235, 12, 6, 28),
                Color.rgb(250, 204, 21), 4f)
            botoes["desfazerEquipe"] = rDesfazer
            texto(c, "DESFAZER", rDesfazer.centerX(), 368f, 12f,
                Color.rgb(250, 204, 21))
            texto(c, timeEmMontagem().lastOrNull()
                ?.let { LUTADORES[it].nome } ?: "SEU TIME",
                rDesfazer.centerX(), 388f, 14f, Color.WHITE)
            texto(c, "◀ TIRAR", rDesfazer.centerX(), 405f, 11f,
                Color.rgb(216, 180, 254), negrito = false)
        }
        // Centro embaixo da grade: VS, oponentes/instrucao e o
        // botao LUTAR bem no centro (sem quadro no canto)
        textoContornoSelecao(c, "VS", 480f, 442f, 36f,
            Color.rgb(250, 204, 21), Color.rgb(109, 40, 217))
        texto(c, when {
            roletaAtiva -> "ROLETA GIRANDO..."
            ehPvp() && pvpProntoEu && pvpProntoAmigo ->
                "os dois prontos, começando..."
            ehPvp() && pvpProntoEu ->
                "você está pronto! aguardando o amigo..."
            ehPvp() && pvpProntoAmigo ->
                "o amigo está pronto! escolha e aperte PRONTO"
            ehPvp() && equipeJogador.size < formatoN ->
                "Seu time: " + listaTime(equipeJogador) +
                " · amigo: " + listaTime(pvpTimeAmigo)
            ehPvp() -> "time cheio! aperte PRONTO · amigo: " +
                listaTime(pvpTimeAmigo)
            modo == Modo.ARCADE -> "Seu time: " +
                listaTime(equipeJogador) +
                " · escada até o chefão"
            modo == Modo.VERSUS && selFase == 0 ->
                "Seu time: " + listaTime(equipeJogador)
            modo == Modo.VERSUS -> "CPU: " +
                listaTime(equipeCpu) + " · seu time: " +
                listaTime(equipeJogador)
            else -> "oponente parado, aprenda os golpes"
        }, 480f, 460f, 15f, Color.rgb(200, 180, 230), negrito = false)
        val rLutar = RectF(350f, 468f, 610f, 520f)
        botoes["lutar"] = rLutar
        painelInclinado(c, rLutar.left, rLutar.top, rLutar.right,
            rLutar.bottom, true, 18f)
        if (ehPvp() && pvpProntoEu) {
            p.color = Color.argb(120, 22, 101, 52)
            c.drawRect(rLutar.left + 24f, rLutar.top + 4f,
                rLutar.right - 24f, rLutar.bottom - 4f, p)
        }
        textoInclinado(c, when {
            ehPvp() && pvpProntoEu -> "PRONTO ✓"
            ehPvp() && equipeJogador.size >= formatoN ->
                "PRONTO! ▶"
            ehPvp() -> "CONFIRMAR " +
                "${min(formatoN, equipeJogador.size + 1)}º ▶"
            modo == Modo.TREINO -> "LUTAR! ▶"
            escolhendoCpu() &&
                equipeCpu.size >= formatoN - 1 -> "LUTAR! ▶"
            escolhendoCpu() -> "CONFIRMAR CPU " +
                "${min(formatoN, equipeCpu.size + 1)}º ▶"
            modo == Modo.VERSUS &&
                equipeJogador.size >= formatoN - 1 ->
                "TIME DA CPU ▶"
            else -> "CONFIRMAR " +
                "${min(formatoN, equipeJogador.size + 1)}º ▶"
        }, rLutar.centerX(), 503f,
            if (ehEliminacao()) 21f else 24f, Color.WHITE)
        texto(c, "versão 0.30.7", 480f, 533f, 12f,
            Color.rgb(150, 130, 185), negrito = false)

        // Player 1 / Player 2 nos cantos de baixo, como na referencia
        val p1 = RectF(10f, 490f, 196f, 534f)
        val p2 = RectF(764f, 490f, 950f, 534f)
        painelInclinado(c, p1.left, p1.top, p1.right, p1.bottom,
            true, 12f)
        painelInclinado(c, p2.left, p2.top, p2.right, p2.bottom,
            false, 12f)
        texto(c, "JOGADOR", 20f, 508f, 13f, Color.WHITE, Paint.Align.LEFT)
        texto(c, "1", 30f, 531f, 30f, Color.rgb(250, 204, 21), Paint.Align.LEFT)
        desenharRetrato(c, defEsq, skinEsqValor, RectF(78f, 495f, 118f, 529f))
        texto(c, if (!ehPvp() || pvpHost) "VOCÊ" else "AMIGO" +
            if (ehPvp() && pvpProntoAmigo) " ✓" else "",
            126f, 522f, 15f, Color.rgb(250, 204, 21), Paint.Align.LEFT)
        texto(c, "JOGADOR", 940f, 508f, 13f, Color.WHITE, Paint.Align.RIGHT)
        texto(c, "2", 930f, 531f, 30f, Color.rgb(248, 113, 113), Paint.Align.RIGHT)
        desenharRetrato(c, defDir, skinDirValor, RectF(842f, 495f, 882f, 529f),
            silhueta = silhuetaDir)
        texto(c, when {
            ehPvp() && !pvpHost -> "VOCÊ"
            ehPvp() -> "AMIGO" + if (pvpProntoAmigo) " ✓" else ""
            modo == Modo.TREINO -> "OPONENTE"
            else -> "CPU"
        }, 834f, 522f, 15f, Color.rgb(248, 113, 113), Paint.Align.RIGHT)
        if (ehPvp() && pvpConexaoPerdida) desenharConexaoPerdida(c)
    }

    private fun desenharOpcoes(c: Canvas) {
        desenharFundoMenu(c, comLua = false)
        cabecalhoMenu(c, "OPÇÕES", "toque num valor pra trocar")
        // valores calculados no loop, sem array por frame
        for (i in 0..6) {
            val y = 118f + i * 48f
            val deslize = (1f - entradaMenu(i * 0.06f)) * -40f
            botoes["opcao$i"] = RectF(170f, y, 790f, y + 42f)
            painelInclinado(c, 170f + deslize, y, 790f + deslize,
                y + 42f, i == 0, 16f)
            texto(c, nomesOpcoes[i], 214f + deslize, y + 29f, 23f,
                Color.WHITE, Paint.Align.LEFT)
            val valor = when (i) {
                0 -> if (opcoesDeLuta && modo == Modo.TREINO)
                        "Infinito"
                    else if (tempoRound >= TEMPO_INFINITO)
                        "Infinito"
                    else tempoRound.toString()
                1 -> when (dificuldade) {
                    0 -> "Fácil"; 2 -> "Difícil"; else -> "Normal" }
                2 -> if (somLigado) "Ligado" else "Desligado"
                3 -> if (musicaLigada) "Ligada" else "Desligada"
                4 -> when (cenarioOpcao) {
                    1 -> "Prática"; 2 -> "Usina do Metal"
                    3 -> "Terror"; else -> "Aleatório" }
                5 -> if (hitboxTreino) "Ligada" else "Desligada"
                else -> when (bonecoTreino) {
                    1 -> "Defende"; 2 -> "CPU"; else -> "Parado" }
            }
            texto(c, valor, 690f + deslize, y + 29f, 23f,
                Color.rgb(250, 204, 21), Paint.Align.RIGHT)
            texto(c, "‹ ›", 736f + deslize, y + 29f, 22f,
                Color.rgb(216, 180, 254))
        }
        texto(c, if (opcoesDeLuta && modo == Modo.TREINO)
                "no TREINO o tempo é infinito automático"
            else "hitbox e boneco valem no TREINO", 480f, 468f, 15f,
            Color.rgb(200, 180, 230), negrito = false)
        botaoVoltarMenu(c, "voltar", 480f, 510f)
    }

    // Efeitos (0.9.24): camada 0 = chao (poeira/anel do pouso),
    // camada 1 = impacto (anel/faísca/linha de velocidade)
    private fun desenharEfeitos(c: Canvas, camada: Int) {
        for (e in efeitos) {
            val doChao = e.tipo == 0 || e.tipo == 3
            if ((camada == 0) != doChao) continue
            val frac = (e.vida / e.vidaMax).coerceIn(0f, 1f)
            val prog = 1f - frac
            when (e.tipo) {
                0 -> { // poeira: nuvem que cresce e some
                    p.style = Paint.Style.FILL
                    p.color = Color.argb((72 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor), Color.blue(e.cor))
                    c.drawCircle(e.x, e.y, e.tamanho * (1.7f - frac * 0.7f), p)
                }
                3 -> { // anel no chao (impulso/pouso/queda)
                    val rx = e.tamanho + prog * 110f
                    p.style = Paint.Style.STROKE; p.strokeWidth = 4.5f * frac + 0.5f
                    p.color = Color.argb((130 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor), Color.blue(e.cor))
                    c.drawOval(RectF(e.x - rx, e.y - rx * 0.20f,
                        e.x + rx, e.y + rx * 0.20f), p)
                    p.style = Paint.Style.FILL
                }
                1 -> { // anel de choque FINO (0.25.0): elipse
                    // achatada na direcao do golpe expandindo e
                    // apagando, traco fino -- sem alvo/octogono
                    val dir = if (e.vx >= 0f) 1f else -1f
                    val r = e.tamanho + prog * 62f
                    p.style = Paint.Style.STROKE
                    p.strokeWidth = (2.6f * frac + 0.5f)
                    p.color = Color.argb((130 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.save()
                    c.translate(e.x, e.y)
                    c.scale(1f, 0.78f)
                    c.rotate(dir * -8f)
                    c.drawOval(RectF(-r, -r, r, r), p)
                    c.restore()
                    p.style = Paint.Style.FILL
                }
                2 -> { // speedline curta AFILADA (0.25.0):
                    // cunha fina que nasce atras do contato,
                    // risca pra frente e some -- sem retangulo
                    val dir = if (e.vx >= 0f) 1f else -1f
                    val comp = (abs(e.vx) * 0.11f).coerceIn(34f, 118f)
                    val grossura = e.tamanho * frac + 0.7f
                    val cunha = Path()
                    cunha.moveTo(e.x, e.y)
                    cunha.lineTo(e.x - dir * comp, e.y - grossura)
                    cunha.lineTo(e.x - dir * comp * 0.82f, e.y)
                    cunha.lineTo(e.x - dir * comp, e.y + grossura)
                    cunha.close()
                    p.style = Paint.Style.FILL
                    p.color = Color.argb((150 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.drawPath(cunha, p)
                }
                5 -> { // nucleo branco ALONGADO + lascas (0.25.0):
                    // lente fina apontando na direcao do golpe,
                    // maior no 1o frame e encolhendo; lascas
                    // triangulares assimetricas ao redor (semente
                    // deterministica da posicao, sem simetria)
                    val dir = if (e.vx >= 0f) 1f else -1f
                    val esc = e.tamanho * (1.15f - prog * 0.75f)
                    val semente = (e.x * 0.37f + e.y * 0.91f)
                    p.style = Paint.Style.FILL
                    for (i in 0 until 7) {
                        val ang = -0.95f + i * 0.30f +
                            sin(semente + i * 2.39f) * 0.16f
                        val comp = esc * (1.5f +
                            0.9f * abs(sin(semente * 1.7f + i * 1.31f))) *
                            (0.55f + prog * 0.85f)
                        val larg = esc * 0.16f *
                            (1f - abs(i - 3) * 0.13f)
                        val px = cos(ang); val py = sin(ang)
                        val lasca = Path()
                        lasca.moveTo(e.x + dir * px * comp,
                            e.y + py * comp)
                        lasca.lineTo(e.x - dir * py * larg,
                            e.y + px * larg)
                        lasca.lineTo(e.x + dir * py * larg,
                            e.y - px * larg)
                        lasca.close()
                        p.color = Color.argb((225 * frac).toInt(),
                            Color.red(e.cor), Color.green(e.cor),
                            Color.blue(e.cor))
                        c.drawPath(lasca, p)
                    }
                    // Lente branca alongada (nucleo quente)
                    val lente = Path()
                    lente.moveTo(e.x + dir * esc * 1.55f, e.y)
                    lente.quadTo(e.x + dir * esc * 0.25f,
                        e.y - esc * 0.42f, e.x - dir * esc * 0.95f, e.y)
                    lente.quadTo(e.x + dir * esc * 0.25f,
                        e.y + esc * 0.42f, e.x + dir * esc * 1.55f, e.y)
                    lente.close()
                    p.color = Color.argb((250 * frac).toInt(),
                        255, 255, 255)
                    c.drawPath(lente, p)
                    val miolo = Path()
                    miolo.moveTo(e.x + dir * esc * 1.05f, e.y)
                    miolo.quadTo(e.x, e.y - esc * 0.20f,
                        e.x - dir * esc * 0.55f, e.y)
                    miolo.quadTo(e.x, e.y + esc * 0.20f,
                        e.x + dir * esc * 1.05f, e.y)
                    miolo.close()
                    p.color = Color.argb((235 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.drawPath(miolo, p)
                }
                else -> { // lasca triangular voando (0.25.0):
                    // triangulo alongado na direcao da velocidade,
                    // girando com a queda (gravidade no update)
                    val vel = kotlin.math.sqrt(e.vx * e.vx +
                        e.vy * e.vy).coerceAtLeast(1f)
                    val ux = e.vx / vel; val uy = e.vy / vel
                    val comp = e.tamanho * (2.6f + vel * 0.004f)
                    val larg = e.tamanho * 0.85f
                    val lasca = Path()
                    lasca.moveTo(e.x + ux * comp, e.y + uy * comp)
                    lasca.lineTo(e.x - uy * larg - ux * comp * 0.35f,
                        e.y + ux * larg - uy * comp * 0.35f)
                    lasca.lineTo(e.x + uy * larg - ux * comp * 0.35f,
                        e.y - ux * larg - uy * comp * 0.35f)
                    lasca.close()
                    p.style = Paint.Style.FILL
                    p.color = Color.argb((240 * frac).toInt(),
                        Color.red(e.cor), Color.green(e.cor),
                        Color.blue(e.cor))
                    c.drawPath(lasca, p)
                }
            }
        }
    }

    // Fantasmas translucidos do rastro da corrida/dash (0.9.24)
    private fun desenharRastros(c: Canvas) {
        for (r in rastros) {
            val bmp = obterSprite(r.def, r.skin, r.pose) ?: continue
            val frac = (r.vida / r.vidaMax).coerceIn(0f, 1f)
            val altura = ALTURA_LUTADOR * r.def.alturaEscala * fatorPose(r.pose)
            val largura = altura * bmp.width / bmp.height *
                r.def.larguraEscala // proporcao do Darkness
            p.isFilterBitmap = false
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, Color.red(r.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.green(r.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.blue(r.def.aura).toFloat(),
                0f, 0f, 0f, movimentoPers(r.def).rastroAlfa * frac, 0f)))
            c.save()
            c.translate(r.x, r.baseY)
            c.scale(r.virado.toFloat(), 1f)
            c.rotate(8f) // tronco inclinado pra frente, igual corrida
            c.drawBitmap(bmp, null,
                RectF(-largura / 2f, -altura, largura / 2f, 0f), p)
            c.restore()
        }
        p.colorFilter = null
    }

    /** Ambiente vivo em camadas (0.10.0): particulas do ar por
     *  cenario - brasas/poeira quente no bar, neblina fria e
     *  poeira no terror, motas roxas na pratica. Deterministico
     *  pelo tempoGlobal, leve (~36 pontos), atras ou na frente
     *  dos lutadores conforme [frente]. */
    private fun desenharAmbiente(c: Canvas, frente: Boolean) {
        val t = tempoGlobal
        val n = if (frente) 14 else 22
        for (i in 0 until n) {
            val semente = i * 173.3f + if (frente) 57f else 0f
            val vel = 12f + (i % 5) * 5f
            val x = (semente * 3.7f + t * vel *
                if (cenario == 3) 1.6f else 0.7f) % (VW + 60f) - 30f
            val yBase = (semente * 1.31f) % 430f + 40f
            val y = yBase + sin(t * (0.7f + (i % 4) * 0.23f) +
                semente) * 14f -
                if (cenario == 2) (t * 9f + semente) % 60f else 0f
            val alfa = (if (frente) 46 else 70) +
                (34 * (0.5f + 0.5f * sin(t * 2.1f + i * 1.7f))).toInt()
            p.color = when (cenario) {
                2 -> Color.argb(alfa, 255, 190, 110) // brasa quente
                3 -> Color.argb(alfa, 175, 200, 230) // poeira fria
                else -> Color.argb(alfa, 200, 160, 255) // mota roxa
            }
            val r = (if (frente) 2.6f else 1.8f) + (i % 3) * 0.8f
            c.drawCircle(x, y, r, p)
        }
        if (frente && cenario == 3) {
            // Neblina baixa na frente dos pes (profundidade)
            for (i in 0 until 6) {
                val x = ((i * 211f + t * 34f) % (VW + 320f)) - 160f
                p.color = Color.argb(26, 180, 200, 230)
                c.drawOval(RectF(x, CHAO - 30f - (i % 3) * 12f,
                    x + 300f, CHAO + 26f), p)
            }
        }
        if (frente && cenario == 2) {
            // Fumaca quente subindo nas bordas do bar
            for (lado in 0..1) for (i in 0 until 4) {
                val ciclo = (t * 0.10f + i * 0.27f + lado * 0.5f) % 1f
                val x = if (lado == 0) 40f + i * 26f
                    else VW - 40f - i * 26f
                p.color = Color.argb((40 * (1f - ciclo)).toInt(),
                    255, 200, 150)
                c.drawOval(RectF(x - 34f - ciclo * 30f,
                    CHAO - 60f - ciclo * 300f,
                    x + 34f + ciclo * 30f,
                    CHAO - ciclo * 300f), p)
            }
        }
    }

    private fun desenharLuta(c: Canvas) {
        // Camera so frente/tras (0.15.0, igual MUGEN/KOF): segue
        // o ponto medio dos lutadores na HORIZONTAL, sem zoom e
        // sem subir/descer; o parallax do cenario (fundo/neon/
        // plateia em velocidades diferentes) da a profundidade.
        // HUD/controles ficam fora da camera (depois do restore).
        // Suavizacao mora no atualizar() (0.23.0); aqui so o
        // offset horizontal quantizado em 3px (pixel firme)
        val camOffX = ((cameraMeio - 480f) * 0.62f / 3f)
            .roundToInt() * 3f
        c.save()
        c.translate(-camOffX, 0f)
        desenharCenario(c)
        desenharAmbiente(c, frente = false)
        // Sombras suaves (0.25.0): elipse com degrade radial
        // (centro escuro -> borda transparente, sem oval duro),
        // encolhendo e clareando conforme a altura do pulo;
        // pocao de luz da aura bem discreta por baixo.
        for (l in listOf(j1, j2)) {
            val alt = min(1f, l.y / 260f)
            val contato = if (l.puloPreT > 0f || l.pousoT > 0f) 1.12f else 1f
            val larg = 88f * (1f - alt * 0.52f) * contato *
                l.def.alturaEscala
            val alfaCentro = (168 - alt * 118).toInt()
            c.save()
            c.translate(l.x, CHAO + 3f)
            c.scale(1f, 0.16f)
            p.shader = android.graphics.RadialGradient(
                0f, 0f, larg,
                intArrayOf(
                    Color.argb(alfaCentro, 0, 0, 0),
                    Color.argb((alfaCentro * 0.55f).toInt(), 0, 0, 0),
                    Color.argb(0, 0, 0, 0)),
                floatArrayOf(0f, 0.55f, 1f),
                android.graphics.Shader.TileMode.CLAMP)
            c.drawCircle(0f, 0f, larg, p)
            c.restore()
            p.shader = null
            p.color = Color.argb((20 - alt * 14).toInt().coerceAtLeast(0),
                Color.red(l.def.aura), Color.green(l.def.aura),
                Color.blue(l.def.aura))
            c.drawOval(RectF(l.x - larg * 1.35f, CHAO - 10f,
                l.x + larg * 1.35f, CHAO + 16f), p)
        }
        desenharEfeitos(c, 0)
        desenharRastros(c)
        desenharLutador(c, j2, j2.x, CHAO - j2.y, j2.virado, 1f,
            reflexo = true)
        desenharLutador(c, j1, j1.x, CHAO - j1.y, j1.virado, 1f,
            reflexo = true)
        desenharEfeitos(c, 1)
        // Projeteis: so o Punho Sismico do Batuta (0.30.1);
        // os desenhos antigos ficam so pra snapshot de host
        // antigo em PvP
        for (pr in projeteis) {
            val cy = CHAO - pr.y
            if (pr.notaMusical) {
                val dir = if (pr.vx >= 0f) 1f else -1f
                p.color = Color.argb(90, 56, 189, 248)
                c.drawCircle(pr.x, cy, 39f, p)
                // Nota da rima/beat: cabeca oval, haste e bandeira
                p.color = Color.rgb(250, 204, 21)
                c.save(); c.rotate(-18f * dir, pr.x, cy)
                c.drawOval(RectF(pr.x - 20f, cy - 5f, pr.x + 17f, cy + 18f), p)
                c.restore()
                p.style = Paint.Style.STROKE; p.strokeWidth = 5f
                p.color = Color.rgb(56, 189, 248)
                c.drawLine(pr.x + dir * 11f, cy + 2f, pr.x + dir * 11f, cy - 34f, p)
                val bandeira = Path()
                bandeira.moveTo(pr.x + dir * 11f, cy - 34f)
                bandeira.quadTo(pr.x + dir * 30f, cy - 28f, pr.x + dir * 26f, cy - 12f)
                bandeira.quadTo(pr.x + dir * 20f, cy - 20f, pr.x + dir * 11f, cy - 20f)
                p.style = Paint.Style.FILL
                c.drawPath(bandeira, p)
            } else if (pr.raioCibernetico) {
                // Raio cibernetico: descarga eletrica em zigue-zague,
                // nucleo branco e halo azul/ciano (nada de janela/erro)
                val dir = if (pr.vx >= 0f) 1f else -1f
                val tremula = (Random.nextFloat() - 0.5f) * 10f
                p.color = Color.argb(90, 34, 211, 238)
                c.drawCircle(pr.x, cy, 44f, p)
                val raio = Path()
                raio.moveTo(pr.x - dir * 38f, cy + 14f + tremula)
                raio.lineTo(pr.x - dir * 12f, cy - 6f - tremula)
                raio.lineTo(pr.x + dir * 2f, cy + 8f)
                raio.lineTo(pr.x + dir * 20f, cy - 18f + tremula)
                raio.lineTo(pr.x + dir * 40f, cy - 2f)
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                p.strokeWidth = 11f; p.color = Color.rgb(37, 99, 235)
                c.drawPath(raio, p)
                p.strokeWidth = 6f; p.color = Color.rgb(34, 211, 238)
                c.drawPath(raio, p)
                p.strokeWidth = 2.5f; p.color = Color.WHITE
                c.drawPath(raio, p)
                // Raminhos eletricos pra cima/baixo
                p.strokeWidth = 3f; p.color = Color.rgb(125, 211, 252)
                c.drawLine(pr.x - dir * 6f, cy - 2f, pr.x + dir * 6f, cy - 26f, p)
                c.drawLine(pr.x + dir * 12f, cy - 8f, pr.x + dir * 24f, cy + 16f, p)
                p.style = Paint.Style.FILL
                p.color = Color.WHITE
                c.drawCircle(pr.x + dir * 40f, cy - 2f, 5f, p)
            } else if (pr.folhaTech) {
                // Janela de codigo/erro verde (computador hardware/software)
                p.color = Color.argb(90, 74, 222, 128)
                c.drawCircle(pr.x, cy, 44f, p)
                p.color = Color.rgb(8, 32, 20)
                c.drawRoundRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy + 26f), 6f, 6f, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 3f
                p.color = Color.rgb(74, 222, 128)
                c.drawRoundRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy + 26f), 6f, 6f, p)
                p.style = Paint.Style.FILL
                p.color = Color.rgb(22, 101, 52)
                c.drawRect(RectF(pr.x - 34f, cy - 26f, pr.x + 34f, cy - 13f), p)
                p.color = Color.rgb(220, 38, 38)
                c.drawCircle(pr.x - 25f, cy - 19.5f, 4f, p)
                p.color = Color.rgb(250, 204, 21)
                c.drawCircle(pr.x - 13f, cy - 19.5f, 4f, p)
                // Linhas de codigo
                p.color = Color.rgb(134, 239, 172)
                c.drawRect(RectF(pr.x - 26f, cy - 7f, pr.x + 8f, cy - 3f), p)
                c.drawRect(RectF(pr.x - 18f, cy + 2f, pr.x + 24f, cy + 6f), p)
                c.drawRect(RectF(pr.x - 26f, cy + 11f, pr.x - 2f, cy + 15f), p)
                // Selo de erro
                p.color = Color.rgb(220, 38, 38)
                c.drawRoundRect(RectF(pr.x + 2f, cy + 8f, pr.x + 38f, cy + 26f), 4f, 4f, p)
                texto(c, "ERRO", pr.x + 20f, cy + 21f, 13f, Color.WHITE)
            } else if (pr.chamaTrevas) {
                desenharChamaTrevas(c, pr.x, cy,
                    if (pr.vx >= 0f) 1f else -1f)
            } else {
                // Punho Sismico do Batuta: arcos de som laranja/
                // vermelho avancando (nunca bola roxa; o else
                // tambem cobre snapshot de host antigo). O
                // forte desenha maior, igual ao dano maior.
                val dir = if (pr.vx >= 0f) 1f else -1f
                val escProj = if (pr.forte) 1.35f else 1f
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                for (k in 0..2) {
                    val raio = (16f + k * 13f) * escProj
                    p.strokeWidth = (7f - k * 1.6f) * escProj
                    p.color = Color.argb(235 - k * 55,
                        249, 115 - k * 22, 22)
                    val arco = RectF(pr.x - raio, cy - raio,
                        pr.x + raio, cy + raio)
                    c.drawArc(arco, if (dir > 0) -58f else 122f,
                        116f, false, p)
                }
                p.style = Paint.Style.FILL
                p.color = Color.rgb(255, 220, 130)
                c.drawOval(RectF(pr.x - 13f * escProj,
                    cy - 7f * escProj, pr.x + 13f * escProj,
                    cy + 7f * escProj), p)
            }
        }
        // Particulas (0.25.0): riscos alongados na direcao da
        // velocidade com ponta fina, caindo com gravidade --
        // sem quadradinho solto de desenho infantil.
        p.style = Paint.Style.STROKE
        p.strokeCap = Paint.Cap.ROUND
        for (pt in particulas) {
            p.color = pt[5].toInt()
            p.strokeWidth = 3.4f
            c.drawLine(pt[0] - pt[2] * 0.028f, pt[1] - pt[3] * 0.028f,
                pt[0], pt[1], p)
            p.strokeWidth = 1.6f
            c.drawLine(pt[0], pt[1],
                pt[0] + pt[2] * 0.014f, pt[1] + pt[3] * 0.014f, p)
        }
        p.style = Paint.Style.FILL
        desenharAmbiente(c, frente = true)
        if (modo == Modo.TREINO && hitboxTreino) desenharHitboxes(c)
        c.restore() // fim da camera frente/tras
        // Flash de impacto (0.15.0): cobre a tela por instantes
        // na cor do golpe/defesa, junto do hitstop/shake/faisca
        if (impactoFlashT > 0f) {
            val alfaFlash = (impactoFlashT / impactoFlashDur)
                .coerceIn(0f, 1f) * impactoFlashForca
            p.color = Color.argb((alfaFlash * 52f).toInt(),
                Color.red(impactoFlashCor), Color.green(impactoFlashCor),
                Color.blue(impactoFlashCor))
            c.drawRect(0f, 0f, VW, VH, p)
        }
        // Vida baixa: vinheta vermelha pulsante nas bordas
        val meuLutador = if (ehConvidadoPvp()) j2 else j1
        if (!attractAtivo && fase == 1 && meuLutador.vida > 0f &&
            meuLutador.vida < meuLutador.vidaMaxAtual() * 0.25f) {
            val pulsoVida = 0.5f + 0.5f * sin(tempoGlobal * 5.2f)
            val vinhetaVida = android.graphics.RadialGradient(
                480f, 270f, 540f, Color.argb(0, 180, 0, 0),
                Color.argb((52 + pulsoVida * 46).toInt(), 180, 0, 0),
                android.graphics.Shader.TileMode.CLAMP)
            p.shader = vinhetaVida
            c.drawRect(0f, 0f, VW, VH, p)
            p.shader = null
        }
        desenharHud(c)
        if (fase == 4) desenharVs(c)
        else if (attractAtivo) {
            // Demonstracao (0.12.0): sem controles na tela, so
            // o aviso de fliperama piscando; tocar em qualquer
            // lugar sai da demo pro titulo
            botoes["attractToque"] = RectF(0f, 0f, VW, VH)
            caixa(c, RectF(290f, 476f, 670f, 524f),
                Color.argb(215, 12, 4, 28),
                Color.rgb(250, 204, 21), 12f)
            if ((tempoGlobal * 1.4f) % 1f < 0.72f)
                texto(c, "DEMO · TOQUE PARA JOGAR", 480f, 508f,
                    26f, Color.rgb(250, 204, 21))
            texto(c, "DEMONSTRAÇÃO", 480f, 128f, 16f,
                Color.rgb(216, 180, 254), negrito = false)
        } else desenharControles(c)
        if (anuncio.isNotEmpty()) {
            val tam = when {
                anuncio.length > 24 -> 40f
                anuncio.length > 10 -> 54f
                else -> 84f
            }
            // Anuncio entra com pop (escala estourando e assentando)
            val popAnuncio = if (fase == 0)
                1f + 0.35f * (faseT / 0.9f).coerceIn(0f, 1f)
                else 1f + 0.18f * (faseT / 0.4f).coerceIn(0f, 1f)
            textoContornoSelecao(c, anuncio, 480f, 250f,
                tam * popAnuncio, Color.rgb(250, 204, 21),
                Color.rgb(90, 40, 0))
            if (chefeAtivo && fase == 0) texto(c,
                "O Chefão — ele copia o estilo dos outros lutadores!",
                480f, 296f, 24f, Color.rgb(216, 180, 254))
        }
        if (contraT > 0f) {
            textoContornoSelecao(c, "CONTRA-ATAQUE!", 480f, 196f,
                34f + 8f * (contraT / 0.9f).coerceIn(0f, 1f),
                Color.rgb(248, 113, 113), Color.rgb(80, 0, 0))
        }
        if (avisoAssombradoT > 0f) {
            // Aviso breve de qual estilo o chefao acabou de copiar
            caixa(c, RectF(270f, 150f, 690f, 190f),
                Color.argb(225, 12, 4, 28), Color.rgb(239, 68, 68), 10f)
            texto(c, avisoAssombradoTexto, 480f, 178f, 24f,
                Color.rgb(250, 204, 21))
        }
        if (fase == 3 && !attractAtivo) {
            p.color = Color.argb(165,0,0,0); c.drawRect(0f,0f,VW,VH,p)
            if (ehEliminacao()) {
                // Vitoria do time: os N em pe, quem caiu
                // apagado com um X; no empate mostra a esquerda
                val timeVenc = if (equipeVencedora == 1)
                    equipeCpu else equipeJogador
                val skinsVenc = if (equipeVencedora == 1)
                    equipeSkinsCpu else equipeSkinsJogador
                val idxVenc = if (equipeVencedora == 1)
                    idxEquipeCpu else idxEquipeJogador
                texto(c, when {
                    campeao -> "🏆 CAMPEÃO!"
                    equipeVencedora == 2 -> "EMPATE!"
                    ehPvp() && ((equipeVencedora == 0) ==
                        pvpHost) -> "🏆 SEU TIME VENCEU!"
                    ehPvp() -> "TIME DO AMIGO VENCEU"
                    equipeVencedora == 0 ->
                        "🏆 SEU TIME VENCEU!"
                    else -> "TIME DA CPU VENCEU"
                }, 480f, 84f, 40f, Color.rgb(250,204,21))
                texto(c, rotuloFormato() + " · " +
                    timeVenc.joinToString(" → ") {
                        LUTADORES[it].nome } +
                    if (modo == Modo.ARCADE) " · " +
                        String.format("%06d", pontuacaoArcade) +
                        " PTS" else "",
                    480f, 118f, 21f, Color.WHITE)
                val espaco = when (timeVenc.size) {
                    1 -> 0f; 2 -> 260f; else -> 240f }
                for ((i, indice) in timeVenc.withIndex()) {
                    val x = 480f + (i - (timeVenc.size - 1) / 2f) *
                        espaco
                    p.color = Color.argb(140, 0, 0, 0)
                    c.drawOval(RectF(x - 78f, 426f, x + 78f, 446f), p)
                    desenharLutador(c,
                        criarLutador(indice, x, 0, skinsVenc[i]),
                        x, 438f, 1, 0.66f, idleForcado = true)
                    texto(c, LUTADORES[indice].nome, x, 464f, 19f,
                        if (i < idxVenc) Color.rgb(248, 113, 113)
                        else Color.rgb(250, 204, 21))
                    if (i < idxVenc || equipeVencedora == 2) {
                        p.color = Color.argb(150, 0, 0, 0)
                        c.drawRect(x - 70f, 220f, x + 70f, 438f, p)
                        texto(c, "✕", x, 342f, 64f,
                            Color.rgb(239, 68, 68))
                    }
                }
                if (modo == Modo.ARCADE && equipeVencedora == 0 &&
                    !chefeAtivo && !campeao &&
                    arcadeEtapa >= arcadeTimesCpu.size - 1) texto(c,
                    "⚠ PRÓXIMO: ASSOMBRADO, O Chefão ⚠",
                    480f, 152f, 23f, Color.rgb(248, 113, 113))
                if (ehPvp()) texto(c, when {
                    pvpDenovoEu && pvpDenovoAmigo ->
                        "os dois querem revanche, começando..."
                    pvpDenovoEu ->
                        "aguardando o amigo apertar DENOVO..."
                    pvpDenovoAmigo ->
                        "o amigo quer revanche! aperte DENOVO"
                    else -> "revanche só se os dois apertarem DENOVO"
                }, 480f, 152f, 18f, Color.rgb(200, 180, 230),
                    negrito = false)
            } else {
                // Treino: vencedor grande, como sempre
                val venc = if (j1.vitorias >= 2) j1 else j2
                p.color = Color.argb(48, Color.red(venc.def.aura),
                    Color.green(venc.def.aura), Color.blue(venc.def.aura))
                c.drawOval(RectF(96f, 120f, 404f, 492f), p)
                p.color = Color.argb(150, 0, 0, 0)
                c.drawOval(RectF(140f, 474f, 360f, 498f), p)
                desenharLutador(c, venc, 250f, 488f, 1, 0.98f)
                texto(c, "VITÓRIA", 655f, 112f, 46f,
                    Color.rgb(250,204,21))
                texto(c, when {
                    venc.assombrado -> "ASSOMBRADO"
                    else -> venc.def.nomeCompleto
                }, 655f, 158f, 34f, Color.WHITE)
                if (!venc.assombrado) texto(c, when (venc.def.nome) {
                    "BATUTA" -> "O Barbudo · Tank Death Metal Punk"
                    "PIU" -> "Preguiça e mordomia venceram! Alguém traz um lanche? Quack!"
                    "NUSCAS" -> "Inteligente se quiser · programação no meu tempo, sem me prender"
                    "MUSHI" -> "Inteligente e talentoso · hoje o drama não me fez desistir, amigo!"
                    "ALEX" -> "Dramático · história verídica, podem concordar que tá tudo bem!"
                    else -> "${venc.def.apelido} · ${venc.def.titulo}"
                }, 655f, 190f, 17f, Color.rgb(216, 180, 254),
                    negrito = false)
            }
            val proxima = modo == Modo.ARCADE &&
                equipeVencedora == 0 && !campeao
            val proximaChefao = proxima && !chefeAtivo &&
                arcadeEtapa >= arcadeTimesCpu.size - 1
            val r = if (ehEliminacao())
                RectF(280f, 478f, 680f, 528f)
                else RectF(430f, 356f, 880f, 420f)
            botoes["denovo"] = r
            painelInclinado(c, r.left, r.top, r.right, r.bottom,
                true, 18f)
            if (ehPvp() && pvpDenovoEu) {
                p.color = Color.argb(120, 22, 101, 52)
                c.drawRect(r.left + 24f, r.top + 4f,
                    r.right - 24f, r.bottom - 4f, p)
            }
            textoInclinado(c, when {
                campeao -> "FINAL ▶"
                proximaChefao -> "⚠ ENFRENTAR O CHEFÃO ▶"
                proxima -> "PRÓXIMO TIME ▶"
                modo == Modo.ARCADE -> "TENTAR DE NOVO ▶"
                ehPvp() && pvpDenovoEu -> "DENOVO ✓"
                ehPvp() -> "DENOVO ▶"
                else -> "REVANCHE"
            }, r.centerX(), r.centerY() + 11f, 29f, Color.WHITE)
            if (!ehEliminacao()) {
                val r2 = RectF(500f, 432f, 810f, 486f)
                botoes["menu"] = r2
                painelInclinado(c, r2.left, r2.top, r2.right,
                    r2.bottom, false, 16f)
                textoInclinado(c, "MENU", 655f, 468f, 30f, Color.WHITE)
            } else {
                val r2 = RectF(716f, 478f, 928f, 528f)
                botoes["menu"] = r2
                painelInclinado(c, r2.left, r2.top, r2.right,
                    r2.bottom, false, 16f)
                textoInclinado(c, "MENU", r2.centerX(),
                    r2.centerY() + 10f, 28f, Color.WHITE)
                val r3 = RectF(32f, 478f, 244f, 528f)
                botoes["trocarTimes"] = r3
                painelInclinado(c, r3.left, r3.top, r3.right,
                    r3.bottom, false, 16f)
                textoInclinado(c, if (ehPvp()) "SAIR"
                    else "TROCAR TIMES",
                    r3.centerX(), r3.centerY() + 9f, 22f,
                    Color.WHITE)
            }
        }
        if (pausado) {
            p.color = Color.argb(170, 0, 0, 0)
            c.drawRect(0f, 0f, VW, VH, p)
            if (mostrandoComandos) {
                desenharComandos(c)
            } else {
                painelInclinado(c, 250f, 52f, 710f, 506f, false, 24f)
                textoInclinado(c, "PAUSADO", 480f, 118f, 54f,
                    Color.WHITE)
                // PvP: sem reiniciar/opcoes (dessincroniza); sair
                // avisa o amigo antes de fechar a conexao
                val itens = if (ehPvp()) listOf(
                    "continuar" to "CONTINUAR",
                    "comandos" to "COMANDOS",
                    "sair" to "SAIR PRO MENU")
                else listOf("continuar" to "CONTINUAR", "comandos" to "COMANDOS", "reiniciar" to "REINICIAR LUTA", "opcoesPausa" to "OPÇÕES", "sair" to "SAIR PRO MENU")
                val y0 = if (ehPvp()) 190f else 140f
                for ((i, item) in itens.withIndex()) {
                    val r = RectF(320f, y0 + i * 62f, 640f, y0 + 54f + i * 62f)
                    botoes[item.first] = r
                    painelInclinado(c, r.left, r.top, r.right,
                        r.bottom, i == 0, 16f)
                    textoInclinado(c, item.second, 480f,
                        y0 + 36f + i * 62f, 27f, Color.WHITE)
                }
            }
        } else if (ehPvp() && pvpPausaAmigo && !pvpConexaoPerdida) {
            p.color = Color.argb(150, 0, 0, 0)
            c.drawRect(0f, 0f, VW, VH, p)
            texto(c, "PAUSADO PELO AMIGO", 480f, 230f, 44f, Color.WHITE)
            texto(c, "aguardando ele continuar...", 480f, 272f, 22f,
                Color.rgb(200, 180, 230), negrito = false)
            val r = RectF(330f, 310f, 630f, 364f)
            botoes["sair"] = r
            painelInclinado(c, r.left, r.top, r.right, r.bottom,
                false, 16f)
            textoInclinado(c, "SAIR PRO MENU", 480f, 346f, 26f,
                Color.WHITE)
        }
        if (ehPvp() && pvpConexaoPerdida) desenharConexaoPerdida(c)
    }

    /** Tela VS cheia (paridade 3DS): metades roxa/vermelha,
     *  os dois grandes frente a frente entrando dos lados,
     *  VS gigante, modo, cenario e pontos do Arcade. */
    private fun desenharVs(c: Canvas) {
        desenharFundoMenu(c)
        if (!attractAtivo) botoes["vsPular"] = RectF(0f, 0f, VW, VH)
        val metade = Path()
        metade.moveTo(0f, 0f); metade.lineTo(560f, 0f)
        metade.lineTo(400f, VH); metade.lineTo(0f, VH); metade.close()
        p.color = Color.argb(120, 88, 36, 150); c.drawPath(metade, p)
        val metade2 = Path()
        metade2.moveTo(560f, 0f); metade2.lineTo(VW, 0f)
        metade2.lineTo(VW, VH); metade2.lineTo(400f, VH); metade2.close()
        p.color = Color.argb(110, 120, 20, 30); c.drawPath(metade2, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.rgb(250, 204, 21)
        c.drawLine(560f, 0f, 400f, VH, p); p.style = Paint.Style.FILL
        val entra = ((1.9f - faseT) / 0.37f).coerceIn(0f, 1f)
        for ((i, l) in listOf(j1, j2).withIndex()) {
            val cx = if (i == 0) 250f - (1f - entra) * 260f
                else 710f + (1f - entra) * 260f
            p.color = Color.argb(44, Color.red(l.def.aura),
                Color.green(l.def.aura), Color.blue(l.def.aura))
            c.drawOval(RectF(cx - 130f, 84f, cx + 130f, 452f), p)
            p.color = Color.argb(140, 0, 0, 0)
            c.drawOval(RectF(cx - 92f, 440f, cx + 92f, 462f), p)
            desenharLutador(c, l, cx, 452f, if (i == 0) 1 else -1,
                1.121f / l.def.alturaEscala, idleForcado = true)
            p.color = Color.argb(205, 5, 3, 16)
            c.drawRect(cx - 190f, 452f, cx + 190f, 510f, p)
            val nomeVs = if (l.assombrado) "ASSOMBRADO"
                else l.def.nomeCompleto
            texto(c, nomeVs, cx, 486f,
                if (nomeVs.length > 18) 23f else 27f, Color.WHITE)
            texto(c, if (l.assombrado) "O CHEFÃO" else l.def.titulo,
                cx, 506f, 16f, Color.rgb(216, 180, 254),
                negrito = false)
        }
        textoContornoSelecao(c, "VS", 480f, 292f, 110f,
            Color.rgb(250, 204, 21), Color.rgb(90, 40, 0))
        when {
            chefeAtivo -> texto(c, "CHEFÃO FINAL · " +
                rotuloFormato(), 480f, 70f, 34f,
                Color.rgb(235, 60, 60))
            modo == Modo.ARCADE -> texto(c,
                "ARCADE " + rotuloFormato() +
                " - ETAPA ${arcadeEtapa + 1}/" +
                "${arcadeTimesCpu.size + 1}", 480f, 70f, 28f,
                Color.rgb(250, 204, 21))
            else -> texto(c, when {
                attractAtivo -> "DEMONSTRAÇÃO"
                modo == Modo.TREINO -> "TREINO"
                ehPvp() -> "VS JOGADOR · " + rotuloFormato()
                else -> "VS CPU · " + rotuloFormato()
            }, 480f, 70f, 32f, Color.rgb(250, 204, 21))
        }
        // Times na ordem, embaixo do nome de cada lado
        if (ehEliminacao() && formatoN > 1) {
            texto(c, equipeJogador.joinToString(" → ") {
                LUTADORES[it].nome }, 250f, 528f, 16f,
                Color.rgb(250, 204, 21))
            texto(c, equipeCpu.joinToString(" → ") {
                LUTADORES[it].nome }, 710f, 528f, 16f,
                Color.rgb(248, 113, 113))
        }
        texto(c, when (cenario) { 2 -> "USINA DO METAL"
            3 -> "CORREDOR DO TERROR"; else -> "PRÁTICA" },
            480f, 104f, 20f, Color.rgb(216, 180, 254),
            negrito = false)
        if (modo == Modo.ARCADE && !attractAtivo) texto(c,
            "PONTOS " + String.format("%06d", pontuacaoArcade),
            480f, 140f, 22f, Color.rgb(250, 204, 21))
        if (attractAtivo) {
            if ((tempoGlobal * 1.4f) % 1f < 0.72f)
                texto(c, "DEMO · TOQUE PARA JOGAR", 480f, 532f,
                    20f, Color.rgb(250, 204, 21))
        } else texto(c, "toque para pular", 480f, 532f, 15f,
            Color.argb(200, 200, 180, 230), negrito = false)
    }

    /** Ajuda de comandos (pausa > COMANDOS), pt-BR. */
    private fun desenharComandos(c: Canvas) {
        painelInclinado(c, 60f, 36f, 900f, 512f, false, 24f)
        textoInclinado(c, "COMANDOS", 480f, 70f, 40f, Color.rgb(250, 204, 21))
        val linhas = listOf(
            "Direcional arcade: ◀ ▶ andar · ▼ agachar · trás defende",
            "Toque duplo ▶▶ + segurar = corrida · ◀◀ = dash pra trás (KOF)",
            "Corrida + ▲ rápido = pulo baixo longo · segurar ▲ = pulo alto",
            "Pousar segurando ▶ retoma a corrida · dash + ▲ = pulo bem longo",
            "SOCO cancela em CHUTE/ESPECIAL · BAIXO+SOCO baixo · BAIXO+CHUTE rasteira derruba",
            "Defesa trava (blockstun) · combo perde dano a cada hit · no ar só SOCO/CHUTE",
            "Toque durante golpe/defesa/pouso fica no buffer e sai depois",
            "TREINO: OPÇÕES > Hitbox mostra quadros, tempos e o nome do golpe",
            "ESPECIAL (30) · forte BAIXO+ESPECIAL (50) · só o BATUTA solta projétil",
            "Punho Sísmico do BATUTA é o único projétil · TAUNT provoca (+6)",
            "FRENTE+ESPECIAL / TRÁS+ESPECIAL (20; frente = pro oponente):",
            "DARKNESS: GARRA rasgo pra baixo · GARRA de novo no acerto = rasgo cruzado",
            "CHUTE na sequência = gancho que LANÇA · BAIXO+CHUTE no fim = gancho que DERRUBA",
            "GARRAS avança rasgando: aperte de novo no acerto até 3x (só o 1º custa 30)",
            "BATUTA: SÍSMICO solta o Punho Sísmico (forte derruba) · frente OMBRADA c/ armadura",
            "NUSCAS giro rápido: chute rodado e GIRO trocam de lado no acerto · trás giro de recuo",
            "PIU esforçado atrapalhado: RODADO é chute rodado · de vez em quando CRÍTICO atrapalhado",
            "MUSHI judô: AGARRÃO projeta e derruba (ignora defesa) · forte = QUEDA PESADA",
            "ALEX preciso: AVANÇO baixo rápido · trás sumiço curto arma ataque pelas costas (+3)",
            "Frente: ombrada · giro · rodado curto · avanço de agarrão · avanço baixo",
            "CIMA + ESPECIAL = golpe único de cada personagem:",
            "DARKNESS Teleporte (20) · BATUTA Agarrão Forte (perto projeta, longe ombrada)",
            "NUSCAS Giro que Muda de Lado (20) · PIU Esforço com quack (20, recupera um pouco)",
            "MUSHI Contra-Ataque de Judô (25: apanhar de perto projeta quem bateu)",
            "ALEX Sumiço pelas Costas (20: surge baixo atrás, próximo golpe +3)",
            "FORMATOS 1v1 SOLO · 2v2 DUPLA · 3v3 TEAM (Arcade e VS):",
            "eliminação KOF, vencedor fica com a vida restante +15%",
            "ASSOMBRADO (7º): silhueta de pessoa em guarda; o ESPECIAL",
            "alterna a silhueta pro próximo lutador e usa o estilo dele;",
            "também troca a cada ~8s ou ao perder 1/3 da vida"
        )
        for ((i, linhaTxt) in linhas.withIndex()) {
            val cabecalho = i == 10 || i == 20
            val cor = when {
                cabecalho -> Color.rgb(250, 204, 21)
                i in 11..19 || i >= 21 -> Color.rgb(216, 180, 254)
                else -> Color.WHITE
            }
            texto(c, linhaTxt, 480f, 86f + i * 13.6f, if (cabecalho) 16.5f else 15f,
                cor, negrito = cabecalho)
        }
        val r = RectF(380f, 484f, 580f, 532f); botoes["voltarComandos"] = r
        painelInclinado(c, r.left, r.top, r.right, r.bottom, true, 16f)
        textoInclinado(c, "VOLTAR", 480f, 515f, 26f, Color.WHITE)
    }


    /**
     * Magia do Darkness (0.24.0): chama/garra das trevas ALONGADA
     * na direcao do voo -- corpo preto-roxo em ponta, tres garras
     * na frente, nucleo claro alongado e linguas de rastro atras.
     * Sem circulo/bola/orbe em nenhuma camada. Caixa de colisao
     * do projetil sem mudanca (balanceamento igual).
     */
    private fun desenharChamaTrevas(c: Canvas, x: Float, cy: Float,
                                    dir: Float, escala: Float = 1f) {
        val tremula = sin(tempoGlobal * 31f + x * 0.05f)
        val tremula2 = sin(tempoGlobal * 43f + x * 0.07f)
        fun px(v: Float) = x + dir * v * escala
        fun py(v: Float) = cy + v * escala
        // Rastro: linguas finas atras, tremulando em comprimentos
        // diferentes (nunca um halo redondo)
        val linguas = listOf(
            Triple(-86f - 10f * tremula, -13f, 7f),
            Triple(-98f - 12f * tremula2, 1f, 9f),
            Triple(-80f + 9f * tremula, 14f, 6f))
        for ((ponta, dy, grossura) in linguas) {
            val lingua = Path()
            lingua.moveTo(px(-18f), py(dy - grossura))
            lingua.quadTo(px(-52f), py(dy - grossura * 0.4f),
                px(ponta), py(dy + tremula * 3f))
            lingua.quadTo(px(-50f), py(dy + grossura * 0.7f),
                px(-16f), py(dy + grossura))
            lingua.close()
            p.style = Paint.Style.FILL
            p.color = Color.argb(120, 88, 28, 135)
            c.drawPath(lingua, p)
        }
        // Corpo da chama/garra: ponta na frente, dorso com dois
        // dentes de garra em cima e embaixo, cauda em ponta atras
        fun corpo(esc: Float, cor: Int) {
            val f = Path()
            f.moveTo(px(52f * esc), py(0f))
            f.quadTo(px(30f * esc), py(-11f * esc), px(16f * esc), py(-20f * esc))
            f.lineTo(px(6f * esc), py(-14f * esc))
            f.quadTo(px(-10f * esc), py(-20f * esc), px(-26f * esc), py(-23f * esc))
            f.lineTo(px(-22f * esc), py(-12f * esc))
            f.quadTo(px(-42f * esc), py(-8f * esc), px(-62f * esc), py(2f * esc))
            f.quadTo(px(-42f * esc), py(9f * esc), px(-24f * esc), py(12f * esc))
            f.lineTo(px(-28f * esc), py(22f * esc))
            f.quadTo(px(-10f * esc), py(17f * esc), px(4f * esc), py(13f * esc))
            f.lineTo(px(14f * esc), py(20f * esc))
            f.quadTo(px(30f * esc), py(10f * esc), px(52f * esc), py(0f))
            f.close()
            p.style = Paint.Style.FILL
            p.color = cor
            c.drawPath(f, p)
        }
        corpo(1f, Color.rgb(18, 4, 34))       // preto-roxo (silhueta)
        corpo(0.78f, Color.rgb(88, 28, 135))  // roxo escuro
        corpo(0.55f, Color.rgb(124, 58, 237)) // roxo vivo
        // Nucleo claro ALONGADO (lente fina apontando pra frente)
        val nucleo = Path()
        nucleo.moveTo(px(40f), py(0f))
        nucleo.quadTo(px(8f), py(-8f), px(-30f), py(1f))
        nucleo.quadTo(px(6f), py(7f), px(40f), py(0f))
        nucleo.close()
        p.color = Color.rgb(216, 180, 254)
        c.drawPath(nucleo, p)
        val nucleoQuente = Path()
        nucleoQuente.moveTo(px(38f), py(0f))
        nucleoQuente.quadTo(px(14f), py(-3.5f), px(-8f), py(0.5f))
        nucleoQuente.quadTo(px(14f), py(3f), px(38f), py(0f))
        nucleoQuente.close()
        p.color = Color.WHITE
        c.drawPath(nucleoQuente, p)
        // Tres garras claras rasgando na frente da chama
        p.style = Paint.Style.STROKE
        p.strokeCap = Paint.Cap.ROUND
        for ((dy, comp) in listOf(-15f to 27f, 0f to 34f, 15f to 27f)) {
            p.strokeWidth = 4.5f * escala
            p.color = Color.argb(220, 192, 132, 252)
            val garra = Path()
            garra.moveTo(px(12f), py(dy * 0.55f))
            garra.quadTo(px(12f + comp * 0.6f), py(dy),
                px(12f + comp), py(dy * 1.2f + tremula * 2f))
            c.drawPath(garra, p)
        }
        p.style = Paint.Style.FILL
    }

    /**
     * Quadros de hitbox do TREINO (0.15.0): desenha as MESMAS
     * caixas da colisao - hurtbox AZUL do quadro atual de cada
     * lutador, hitbox VERMELHA do quadro de golpe, pushbox verde
     * fino (empurrao entre corpos) e a caixa do projetil. Abaixo,
     * clip/quadro atual e frame data do golpe em andamento.
     */
    private fun desenharHitboxes(c: Canvas) {
        fun quadro(r: RectF, fundo: Int, borda: Int) {
            p.style = Paint.Style.FILL; p.color = fundo
            c.drawRect(r, p)
            p.style = Paint.Style.STROKE; p.strokeWidth = 2.5f; p.color = borda
            c.drawRect(r, p)
            p.style = Paint.Style.FILL
        }
        for (l in listOf(j1, j2)) {
            val esc = l.def.alturaEscala
            val base = CHAO - l.y
            // Hurtbox azul do quadro atual do clip
            quadro(caixaHurtMundo(l),
                Color.argb(70, 37, 99, 235), Color.rgb(59, 130, 246))
            // Pushbox VERDE (a mesma caixa que resolve o
            // empurrao entre corpos, 0.25.0)
            quadro(caixaPushMundo(l),
                Color.argb(45, 34, 197, 94), Color.rgb(74, 222, 128))
            // Hitbox vermelha do quadro de golpe (se houver)
            caixaHitMundo(l)?.let { hit ->
                quadro(hit, Color.argb(95, 220, 38, 38),
                    Color.rgb(239, 68, 68))
            }
            // Eixo dos pes (origem de todos os quadros/caixas)
            p.color = Color.rgb(250, 204, 21)
            c.drawCircle(l.x, base, 3.5f, p)
            c.drawCircle(l.x, base - 118f * esc, 3.5f, p)
        }
        for (pr in projeteis) {
            val cy = CHAO - pr.y
            quadro(RectF(pr.x - 18f, cy - 22f, pr.x + 18f, cy + 22f),
                Color.argb(95, 220, 38, 38), Color.rgb(239, 68, 68))
        }
        caixa(c, RectF(232f, 120f, 728f, 150f),
            Color.argb(205, 10, 5, 24), Color.rgb(59, 130, 246), 8f)
        texto(c, "HITBOX: azul hurtbox · vermelho hitbox · verde pushbox",
            480f, 140f, 16f, Color.WHITE, negrito = false)
        // Clip/quadro atual dos dois + frame data do golpe
        val (clip1, idx1) = quadroAtual(j1)
        val (clip2, idx2) = quadroAtual(j2)
        caixa(c, RectF(202f, 154f, 758f, 182f),
            Color.argb(205, 10, 5, 24), Color.rgb(250, 204, 21), 8f)
        texto(c, "${nomeExibido(j1)} ${clip1.nome} ${idx1 + 1}/" +
            "${clip1.quadros.size} · ${nomeExibido(j2)} ${clip2.nome} " +
            "${idx2 + 1}/${clip2.quadros.size}",
            480f, 173f, 15f, Color.WHITE, negrito = false)
        val golpeAtual = listOf(j1, j2).firstOrNull { it.ataque > 0 }
        if (golpeAtual != null) {
            val decorrido = golpeAtual.decorridoAtaque()
            val faseGolpe = when {
                decorrido < golpeAtual.ataqueStartup -> "ANTECIPAÇÃO"
                decorrido < golpeAtual.ataqueStartup +
                    golpeAtual.ataqueAtivoT -> "GOLPE (hitbox ativa)"
                else -> "RECUPERAÇÃO"
            }
            fun seg(v: Float) = String.format("%.2f", v)
                .replace(".", ",")
            caixa(c, RectF(182f, 186f, 778f, 214f),
                Color.argb(205, 10, 5, 24), Color.rgb(239, 68, 68), 8f)
            val nomeGolpe = golpeAtual.golpeRotulo.ifEmpty {
                golpeAtual.garraRotulo }
            val rotuloGarra = if (nomeGolpe.isNotEmpty())
                " · " + nomeGolpe else ""
            texto(c, "${nomeExibido(golpeAtual)} $faseGolpe" +
                "$rotuloGarra · startup " +
                "${seg(golpeAtual.ataqueStartup)}s · ativo " +
                "${seg(golpeAtual.ataqueAtivoT)}s · recuperação " +
                "${seg(golpeAtual.ataqueRecuperacao)}s",
                480f, 205f, 15f, Color.WHITE, negrito = false)
        }
    }

    private fun desenharHud(c: Canvas) {
        // HUD estilo KOF 2002 (0.9.32): barras inclinadas com
        // moldura metalica frente a frente, timer grande no meio,
        // rounds em losango e barra de energia com stocks
        // embaixo. Retrato do rosto Opcao A (0.30.4, escolha do
        // Guigo): foto fixa quadrada de 80px abaixo da ponta
        // externa da barra, nome ao lado. A faixa escura atras
        // vem do desenharCenario.
        barraVida(c, j1, esquerda = true)
        barraVida(c, j2, esquerda = false)
        // Timer central grande, moldura metalica dourada
        val rTimer = RectF(436f, 8f, 524f, 82f)
        p.color = Color.argb(150, 0, 0, 0)
        c.drawRoundRect(RectF(rTimer.left + 3f, rTimer.top + 4f,
            rTimer.right + 3f, rTimer.bottom + 4f), 10f, 10f, p)
        caixa(c, rTimer, Color.argb(235, 8, 6, 20),
            Color.rgb(250, 204, 21), 10f)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2f
        p.color = Color.rgb(120, 90, 30)
        c.drawRoundRect(RectF(rTimer.left + 5f, rTimer.top + 5f,
            rTimer.right - 5f, rTimer.bottom - 5f), 7f, 7f, p)
        p.style = Paint.Style.FILL
        val tempoTxt = if (tempoInfinito()) "∞"
            else max(0, ceil(timer).toInt()).toString() // 0.27.0: nao mostra 61
        textoContornoSelecao(c, tempoTxt, 480f, 66f, 50f,
            if (!tempoInfinito() && timer <= 10f)
                Color.rgb(248, 113, 113) else Color.WHITE,
            Color.rgb(60, 30, 0))
        if (modo == Modo.ARCADE) texto(c, "ARCADE ${arcadeEtapa+1}/${arcadeTimesCpu.size + 1}" +
            (if (chefeAtivo) " · CHEFÃO" else "") +
            " · " + String.format("%06d", pontuacaoArcade) + " PTS",
            114f, 124f, 17f, Color.rgb(250,204,21), Paint.Align.LEFT)
        if (j1.assombrado && modo != Modo.ARCADE &&
            modo != Modo.PVP) texto(c,
            "estilo ${j1.def.nome}", 114f, 124f, 16f,
            Color.rgb(216, 180, 254), Paint.Align.LEFT, negrito = false)
        if (j1.assombrado && (modo == Modo.ARCADE || ehPvp())) texto(c,
            "estilo ${j1.def.nome}", 340f, 124f, 16f,
            Color.rgb(216, 180, 254), Paint.Align.LEFT, negrito = false)
        if (ehEliminacao() && !attractAtivo) texto(c,
            rotuloFormato() + " · LUTA $round",
            480f, 96f, 17f, Color.rgb(250, 204, 21))
        if (ehPvp()) texto(c, if (pvpHost) "VS JOGADOR · JOGADOR 1"
            else "VS JOGADOR · JOGADOR 2", 114f, 124f, 18f,
            Color.rgb(250,204,21), Paint.Align.LEFT)
        if (comboHits >= 2 && comboT > 0f) textoContornoSelecao(c,
            "${comboHits} HITS!",
            if (comboLado == 0) 200f else 760f, // lado de quem bate
            if (ehEliminacao()) 216f else 172f,
            36f + 14f * (comboPopT / 0.18f).coerceIn(0f, 1f),
            Color.rgb(250, 204, 21), Color.rgb(120, 40, 0))
        if (comboTextoT > 0f) texto(c, "COMBO SOCO-SOCO-CHUTE +4!", 480f, 166f, 28f, Color.rgb(216,180,254))
        // Retrato Opcao A (0.30.4): foto fixa quadrada de 80px
        // abaixo da ponta externa da barra (KOF classico),
        // moldura amarela a esquerda e vermelha a direita,
        // nome ao lado do rosto
        desenharRetrato(c, j1.def, j1.skin,
            RectF(24f, 62f, 104f, 142f), chefe = j1.assombrado,
            corMoldura = Color.rgb(250, 204, 21))
        desenharRetrato(c, j2.def, j2.skin,
            RectF(856f, 62f, 936f, 142f),
            silhueta = j2.assombrado, chefe = j2.assombrado,
            corMoldura = Color.rgb(248, 113, 113))
        // Nome com contorno preto grosso, leitura de arcade
        for ((dx, dy) in listOf(-2f to 0f, 2f to 0f, 0f to -2f,
                0f to 2f, -2f to -2f, 2f to 2f)) {
            texto(c, nomeExibido(j1), 114f + dx, 100f + dy, 30f,
                Color.BLACK, Paint.Align.LEFT)
            texto(c, nomeExibido(j2), 846f + dx, 100f + dy, 30f,
                Color.BLACK, Paint.Align.RIGHT)
        }
        texto(c, nomeExibido(j1), 114f, 100f, 30f, Color.WHITE,
            Paint.Align.LEFT)
        texto(c, nomeExibido(j2),
            846f, 100f, 30f, Color.WHITE, Paint.Align.RIGHT)
        if (j2.assombrado) texto(c,
            if (j2.chefeForte) "O Chefão · estilo ${j2.def.nome}"
            else "estilo ${j2.def.nome}", 846f, 124f, 16f,
            Color.rgb(248, 113, 113), Paint.Align.RIGHT, negrito = false)
        if (ehEliminacao()) desenharTimesHud(c)
        // Rounds vencidos em losango dourado (so no treino);
        // na eliminacao valem os chips dos times acima
        for (i in 0 until (if (ehEliminacao()) 0 else 2)) {
            for ((cx, venceu) in listOf(398f + i * 28f to
                    (j1.vitorias > i),
                    562f - i * 28f to (j2.vitorias > i))) {
                val losango = Path()
                losango.moveTo(cx, 76f); losango.lineTo(cx + 11f, 88f)
                losango.lineTo(cx, 100f); losango.lineTo(cx - 11f, 88f)
                losango.close()
                p.color = if (venceu) Color.rgb(250, 204, 21)
                    else Color.argb(90, 20, 16, 36)
                c.drawPath(losango, p)
                p.style = Paint.Style.STROKE; p.strokeWidth = 2f
                p.color = if (venceu) Color.WHITE
                    else Color.argb(160, 255, 255, 255)
                c.drawPath(losango, p)
                p.style = Paint.Style.FILL
            }
        }
        // Barras de energia embaixo
        barraEnergia(c, j1, esquerda = true)
        barraEnergia(c, j2, esquerda = false)
        // Botao pausa no centro, embaixo do timer (0.30.4:
        // antes ficava em cima do retrato direito). Na
        // demonstracao nao tem pausa: tocar em qualquer lugar
        // sai da demo.
        if (!attractAtivo) {
            val r = RectF(456f, 104f, 504f, 140f)
            botoes["pausa"] = r
            caixa(c, r, Color.argb(170, 20, 10, 38),
                Color.rgb(139, 92, 246), 10f)
            texto(c, "II", 480f, 131f, 24f, Color.WHITE)
        }
    }

    /**
     * HUD dos times (formatos): retrato + nome dos N de cada
     * lado embaixo do nome de quem esta lutando. Quem ja caiu
     * fica apagado, riscado e com X; quem esta em campo tem a
     * borda acesa (amarela voce, vermelha CPU).
     */
    private fun desenharTimesHud(c: Canvas) {
        fun chip(indice: Int, skin: Int, x: Float, caiu: Boolean,
                emCampo: Boolean, corBorda: Int) {
            val r = RectF(x, 148f, x + 104f, 190f)
            caixa(c, r, Color.argb(205, 12, 6, 28),
                if (emCampo) corBorda else Color.rgb(90, 70, 130), 7f)
            desenharRetrato(c, LUTADORES[indice], skin,
                RectF(x + 3f, 151f, x + 37f, 187f))
            if (caiu) {
                p.color = Color.argb(150, 0, 0, 0)
                c.drawRect(r, p)
            }
            texto(c, LUTADORES[indice].nome, x + 40f, 174f,
                // ASSOMBRADO (10) e DARKNESS (8) cabendo no chip
                when { LUTADORES[indice].nome.length > 8 -> 8f
                    LUTADORES[indice].nome.length == 8 -> 10f
                    else -> 13f },
                if (caiu) Color.rgb(170, 160, 180) else Color.WHITE,
                Paint.Align.LEFT)
            if (caiu) {
                p.style = Paint.Style.STROKE; p.strokeWidth = 2.5f
                p.color = Color.rgb(239, 68, 68)
                c.drawLine(x + 39f, 169f, x + 101f, 169f, p)
                p.style = Paint.Style.FILL
                texto(c, "✕", x + 20f, 178f, 26f,
                    Color.rgb(239, 68, 68))
            }
        }
        // Caiu = ja saiu do time, ou perdeu a luta que acabou
        fun caiuJogador(i: Int) = i < idxEquipeJogador ||
            (i == idxEquipeJogador && fase == 2 &&
                vencedorRound !== j1)
        fun caiuCpu(i: Int) = i < idxEquipeCpu ||
            (i == idxEquipeCpu && fase == 2 &&
                vencedorRound !== j2)
        for ((i, indice) in equipeJogador.withIndex())
            chip(indice, equipeSkinsJogador
                .getOrElse(i) { 1 }, 28f + i * 108f,
                caiuJogador(i), i == idxEquipeJogador,
                Color.rgb(250, 204, 21))
        // Direita alinhada na borda, qualquer que seja o N
        val xDir0 = 932f - equipeCpu.size * 108f + 4f
        for ((i, indice) in equipeCpu.withIndex())
            chip(indice, equipeSkinsCpu.getOrElse(i) { 1 },
                xDir0 + i * 108f,
                caiuCpu(i), i == idxEquipeCpu,
                Color.rgb(248, 113, 113))
    }

    /** Barra de vida KOF 2002 (0.9.32): inclinada, moldura
     *  metalica (sombra + prata + filete interno), fundo vinho,
     *  dano branco/amarelo atrasado (vidaExibida) atras da vida
     *  verde/amarela/vermelha, brilho no topo e segmentos. */
    private fun barraVida(c: Canvas, l: Lutador, esquerda: Boolean) {
        val x0 = if (esquerda) 28f else 532f
        val larg = 400f
        val y0 = 16f; val y1 = 56f; val incl = 24f
        fun caminhoBarra(margem: Float): Path {
            val caminho = caminhoTemp; caminho.reset()
            if (esquerda) {
                caminho.moveTo(x0 - margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y0 - margem)
                caminho.lineTo(x0 + larg - incl + margem, y1 + margem)
                caminho.lineTo(x0 - margem, y1 + margem)
            } else {
                caminho.moveTo(x0 + incl - margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y1 + margem)
                caminho.lineTo(x0 - margem, y1 + margem)
            }
            caminho.close()
            return caminho
        }
        // Sombra + moldura metalica
        p.color = Color.argb(160, 0, 0, 0)
        c.save(); c.translate(0f, 4f)
        c.drawPath(caminhoBarra(4f), p); c.restore()
        p.color = Color.rgb(38, 40, 52)
        c.drawPath(caminhoBarra(4f), p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.rgb(210, 216, 232)
        c.drawPath(caminhoBarra(4f), p)
        p.strokeWidth = 1.5f; p.color = Color.rgb(110, 116, 140)
        c.drawPath(caminhoBarra(1f), p)
        p.style = Paint.Style.FILL
        // Fundo (vida perdida) vinho escuro
        p.color = Color.rgb(74, 12, 18)
        c.drawPath(caminhoBarra(0f), p)
        val frac = (l.vida / l.vidaMaxAtual()).coerceIn(0f, 1f)
        val fracAtraso = ((if (l.vidaExibida < 0f) l.vida
            else l.vidaExibida) / l.vidaMaxAtual()).coerceIn(0f, 1f)
        c.save(); c.clipPath(caminhoBarra(0f))
        // Dano atrasado: branco com filete amarelo
        if (fracAtraso > frac) {
            p.color = Color.rgb(250, 240, 200)
            if (esquerda) c.drawRect(x0 + larg * frac, y0,
                x0 + larg * fracAtraso, y1, p)
            else c.drawRect(x0 + larg * (1f - fracAtraso), y0,
                x0 + larg * (1f - frac), y1, p)
            p.color = Color.rgb(250, 204, 21)
            if (esquerda) c.drawRect(x0 + larg * fracAtraso - 3f, y0,
                x0 + larg * fracAtraso, y1, p)
            else c.drawRect(x0 + larg * (1f - fracAtraso), y0,
                x0 + larg * (1f - fracAtraso) + 3f, y1, p)
        }
        // Vida atual com gradiente vertical
        val corVida = when {
            frac > 0.5f -> Color.rgb(52, 220, 110)
            frac > 0.25f -> Color.rgb(250, 204, 21)
            else -> Color.rgb(239, 68, 68)
        }
        val corVidaPe = when {
            frac > 0.5f -> Color.rgb(16, 105, 52)
            frac > 0.25f -> Color.rgb(146, 96, 8)
            else -> Color.rgb(127, 20, 20)
        }
        if (gradVidaCache == null || gradVidaChave != corVida) {
            gradVidaChave = corVida
            gradVidaCache = android.graphics.LinearGradient(
                0f, y0, 0f, y1, corVida, corVidaPe,
                android.graphics.Shader.TileMode.CLAMP)
        }
        p.shader = gradVidaCache
        if (esquerda) c.drawRect(x0, y0, x0 + larg * frac, y1, p)
        else c.drawRect(x0 + larg * (1f - frac), y0, x0 + larg, y1, p)
        p.shader = null
        // Brilho superior + sombra inferior + segmentos
        p.color = Color.argb(80, 255, 255, 255)
        if (esquerda) c.drawRect(x0, y0, x0 + larg * fracAtraso, y0 + 7f, p)
        else c.drawRect(x0 + larg * (1f - fracAtraso), y0, x0 + larg, y0 + 7f, p)
        p.color = Color.argb(60, 0, 0, 0)
        c.drawRect(x0, y1 - 6f, x0 + larg, y1, p)
        var sx = x0 + 40f
        while (sx < x0 + larg) {
            c.drawRect(sx, y0, sx + 2f, y1, p); sx += 40f
        }
        c.restore()
    }

    /** Barra de energia KOF (0.9.32): inclinada igual a de vida,
     *  moldura metalica, 3 stocks marcados (30/60/90 = custo dos
     *  especiais), numero de stocks cheios e rotulo com contorno.
     *  So visual: energia continua 0-100 como sempre. */
    private fun barraEnergia(c: Canvas, l: Lutador, esquerda: Boolean) {
        val x0 = if (esquerda) 28f else 692f
        val larg = 240f
        val y0 = 500f; val y1 = 528f; val incl = 14f
        fun caminhoEnergia(margem: Float): Path {
            val caminho = caminhoTemp; caminho.reset()
            if (esquerda) {
                caminho.moveTo(x0 - margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y0 - margem)
                caminho.lineTo(x0 + larg - incl + margem, y1 + margem)
                caminho.lineTo(x0 - margem, y1 + margem)
            } else {
                caminho.moveTo(x0 + incl - margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y0 - margem)
                caminho.lineTo(x0 + larg + margem, y1 + margem)
                caminho.lineTo(x0 - margem, y1 + margem)
            }
            caminho.close()
            return caminho
        }
        p.color = Color.argb(150, 0, 0, 0)
        c.save(); c.translate(0f, 3f)
        c.drawPath(caminhoEnergia(3f), p); c.restore()
        p.color = Color.rgb(30, 34, 48)
        c.drawPath(caminhoEnergia(3f), p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 2.5f
        p.color = Color.rgb(190, 220, 245)
        c.drawPath(caminhoEnergia(3f), p)
        p.style = Paint.Style.FILL
        p.color = Color.rgb(8, 18, 34)
        c.drawPath(caminhoEnergia(0f), p)
        val frac = (l.energia / 100f).coerceIn(0f, 1f)
        c.save(); c.clipPath(caminhoEnergia(0f))
        val chaveEnergia = if (l.energia >= 30f) 1 else 0
        if (gradEnergiaCache == null ||
            gradEnergiaChave != chaveEnergia) {
            gradEnergiaChave = chaveEnergia
            gradEnergiaCache = android.graphics.LinearGradient(
                0f, y0, 0f, y1,
                if (chaveEnergia == 1) Color.rgb(125, 211, 252)
                else Color.rgb(56, 130, 190),
                Color.rgb(8, 60, 130),
                android.graphics.Shader.TileMode.CLAMP)
        }
        p.shader = gradEnergiaCache
        if (esquerda) c.drawRect(x0, y0, x0 + larg * frac, y1, p)
        else c.drawRect(x0 + larg * (1f - frac), y0, x0 + larg, y1, p)
        p.shader = null
        p.color = Color.argb(110, 255, 255, 255)
        c.drawRect(x0, y0, x0 + larg, y0 + 7f, p)
        // Divisorias dos stocks (30/60/90)
        p.color = Color.argb(200, 4, 10, 24)
        for (stock in listOf(0.3f, 0.6f, 0.9f)) {
            val sx = if (esquerda) x0 + larg * stock
                else x0 + larg * (1f - stock)
            c.drawRect(sx - 2f, y0, sx + 2f, y1, p)
        }
        c.restore()
        // Rotulo + stocks cheios (ex.: ENERGIA x2)
        val stocks = (l.energia / 30f).toInt().coerceIn(0, 3)
        val rotulo = "ENERGIA" + if (stocks > 0) "  x$stocks" else ""
        val rx = if (esquerda) x0 + 8f else x0 + larg - 8f
        val alinh = if (esquerda) Paint.Align.LEFT else Paint.Align.RIGHT
        texto(c, rotulo, rx + 1.5f, 521.5f, 15f, Color.BLACK, alinh)
        texto(c, rotulo, rx, 520f, 15f,
            Color.rgb(210, 240, 255), alinh)
    }

    /**
     * Layout pedido pelo Guigo (0.9.2): so direcional em cruz igual
     * manete de arcade a esquerda; a direita, em fileira, SOCO, CHUTE
     * e ESPECIAL redondos; TAUNT redondo no meio inferior.
     * O direcional aceita diagonal e deslizar o dedo entre direcoes,
     * sem atrapalhar o multi-toque com os botoes de acao.
     */
    private fun desenharControles(c: Canvas) {
        // 0.9.33: mesmo layout aprovado (D-pad esquerda, SOCO/
        // CHUTE/ESPECIAL em linha, TAUNT no meio), so menores e
        // mais translucidos pra nao cobrir o lutador grande.
        // A area de toque continua generosa (raio + 9).
        desenharDirecionalArcade(c)
        val defLocal = if (ehConvidadoPvp()) j2.def else j1.def
        // Darkness luta de GARRA, nunca soco (0.30.8): o botao
        // diz GARRA pra ele e pro Assombrado copiando o estilo
        botaoRedondo(c, "soco", 690f, 424f, 40f,
            if (defLocal.nome == "DARKNESS") "GARRA" else "SOCO",
            Color.rgb(239, 68, 68))
        botaoRedondo(c, "chute", 795f, 424f, 40f, "CHUTE", Color.rgb(56, 189, 248))
        botaoRedondo(c, "especial", 900f, 424f, 40f, defLocal.botaoEspecial, Color.rgb(168, 85, 247))
        botaoRedondo(c, "taunt", 480f, 472f, 34f, "TAUNT", Color.rgb(250, 204, 21))
    }

    private fun desenharDirecionalArcade(c: Canvas) {
        // Cruz unica menor/translucida (0.9.33): centro (120,404),
        // total visual 170x170; area de toque segue a antiga.
        botoes["direcional"] = RectF(21f, 295f, 219f, 493f)
        val cruz = Path().apply {
            moveTo(91f, 319f); lineTo(149f, 319f); lineTo(149f, 375f)
            lineTo(205f, 375f); lineTo(205f, 433f); lineTo(149f, 433f)
            lineTo(149f, 489f); lineTo(91f, 489f); lineTo(91f, 433f)
            lineTo(35f, 433f); lineTo(35f, 375f); lineTo(91f, 375f); close()
        }
        // Sombra + corpo da cruz
        c.save(); c.translate(0f, 4f)
        p.style = Paint.Style.FILL; p.color = Color.argb(100, 0, 0, 0)
        c.drawPath(cruz, p); c.restore()
        p.color = Color.argb(88, 20, 10, 38); c.drawPath(cruz, p)
        // Braco aceso conforme a direcao segurada (diagonal acende dois)
        p.color = Color.argb(200, 109, 40, 217)
        if (apertados.contains("cima")) c.drawRect(91f, 319f, 149f, 404f, p)
        if (apertados.contains("baixo")) c.drawRect(91f, 404f, 149f, 489f, p)
        if (apertados.contains("esq")) c.drawRect(35f, 375f, 120f, 433f, p)
        if (apertados.contains("dir")) c.drawRect(120f, 375f, 205f, 433f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(210, 168, 85, 247); c.drawPath(cruz, p)
        p.style = Paint.Style.FILL
        // Miolo da manete
        p.color = Color.argb(200, 46, 16, 101); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3f
        p.color = Color.argb(220, 216, 180, 254); c.drawCircle(120f, 404f, 24f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(160, 255, 255, 255); c.drawCircle(112f, 396f, 7f, p)
        texto(c, "▲", 120f, 356f, 30f, Color.WHITE)
        texto(c, "▼", 120f, 472f, 30f, Color.WHITE)
        texto(c, "◀", 63f, 416f, 30f, Color.WHITE)
        texto(c, "▶", 177f, 416f, 30f, Color.WHITE)
    }

    private fun botaoRedondo(c: Canvas, nome: String, cx: Float, cy: Float,
                             raio: Float, rotulo: String, cor: Int) {
        // Toque um pouco maior que o desenho (botao menor, dedo igual)
        botoes[nome] = RectF(cx - raio - 9f, cy - raio - 9f,
            cx + raio + 9f, cy + raio + 9f)
        val ativo = apertados.contains(nome) || ponteiros.containsValue(nome)
        // Sombra, aro colorido e miolo translucido (apertado acende)
        p.style = Paint.Style.FILL; p.color = Color.argb(100, 0, 0, 0)
        c.drawCircle(cx, cy + 4f, raio, p)
        p.color = if (ativo) cor else Color.argb(88, 20, 10, 38)
        c.drawCircle(cx, cy, raio, p)
        p.style = Paint.Style.STROKE; p.strokeWidth = 3.5f
        p.color = Color.argb(215, Color.red(cor), Color.green(cor),
            Color.blue(cor))
        c.drawCircle(cx, cy, raio - 2f, p)
        p.style = Paint.Style.FILL
        p.color = Color.argb(if (ativo) 90 else 55, 255, 255, 255)
        c.drawCircle(cx - raio * 0.32f, cy - raio * 0.36f, raio * 0.34f, p)
        texto(c, rotulo, cx, cy + 5f, if (rotulo.length > 5) 14f else 16f, Color.WHITE)
    }

    /** Ponto dentro da cruz do direcional (cantos vazios nao contam). */
    private fun pontoNoDirecional(x: Float, y: Float): Boolean =
        (x in 87f..153f && y in 295f..493f) || (x in 21f..219f && y in 361f..427f)

    /** Recalcula as direcoes seguradas a partir de todos os dedos no direcional. */
    private fun atualizarDirecional(id: Int, x: Float, y: Float) {
        val dirs = mutableSetOf<String>()
        // Fora da area expandida da manete, solta a direcao
        if (x in -10f..250f && y in 264f..524f) {
            val dx = x - 120f
            val dy = y - 404f
            if (dx < -26f) dirs.add("esq") else if (dx > 26f) dirs.add("dir")
            if (dy < -26f) dirs.add("cima") else if (dy > 26f) dirs.add("baixo")
        }
        direcoesPorPonteiro[id] = dirs
        apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
        for (d in direcoesPorPonteiro.values) apertados.addAll(d)
    }

    private fun soltarDirecional(id: Int) {
        if (direcoesPorPonteiro.remove(id) != null) {
            apertados.removeAll(listOf("esq", "dir", "cima", "baixo"))
            for (d in direcoesPorPonteiro.values) apertados.addAll(d)
        }
    }

    private fun linha(c: Canvas, x1: Float, y1: Float, x2: Float, y2: Float, larg: Float, cor: Int) {
        p.style = Paint.Style.STROKE
        p.strokeWidth = larg
        p.strokeCap = Paint.Cap.ROUND
        p.color = cor
        c.drawLine(x1, y1, x2, y2, p)
        p.style = Paint.Style.FILL
    }

    /**
     * Desenha o lutador por codigo. Guigo: magrinho normal (bracos finos,
     * sem musculo), cabelao cacheado roxo, bigode + cavanhaque, olhos com
     * lapis, colete metal preto aberto sobre camiseta Darkness Metal,
     * jeans rasgado e tenis. Idle de bracos cruzados com aura roxa fraca.
     */
    /** Pose conforme o estado do lutador. */
    private fun poseDoLutador(l: Lutador, idleForcado: Boolean): String {
        val (clip, idx) = quadroAtual(l, idleForcado)
        return clip.quadros[idx].pose
    }

    // Altura de cada pose em relacao ao idle (agachar/pular sao mais baixas)
    private fun fatorPose(pose: String): Float = when (pose) {
        "andar" -> 0.99f; "soco" -> 0.92f; "chute" -> 0.96f
        "especial" -> 0.97f; "taunt" -> 0.98f; "agachar" -> 0.72f
        "pular" -> 0.82f; "hit" -> 0.94f; "correr" -> 0.94f
        "bloquear" -> 0.97f; "cair" -> 0.34f; "levantar" -> 0.64f
        // 0.20.0 quadros desenhados novos (mesma altura visual)
        "andar2", "andar3" -> 0.99f; "correr2", "correr3" -> 0.94f
        "pular2" -> 0.82f; "soco2" -> 0.92f; "chute2" -> 0.96f
        "especial2" -> 0.97f; "hit2" -> 0.94f
        "bloquear2" -> 0.97f; "agachar2" -> 0.80f
        "cair2" -> 0.55f; "taunt2" -> 0.98f
        else -> 1f
    }

    /**
     * Desenha o sprite da skin escolhida (igual ao aprovado pelo Guigo),
     * espelhando quando virado pra esquerda. Retorna false
     * se o sprite nao carregou (ai usa o desenho por codigo de reserva).
     */
    private fun emSilhuetaRef(l: Lutador): Boolean =
        l.assombrado || l.silhuetaVisual


    // Expressoes: SEM overlay desenhado por codigo sobre o rosto
    // e SEM redesenho de boca no sprite (0.30.5, pedido do
    // Guigo: a boca redesenhada ficou com borrao/estranha e ele
    // mandou voltar pra BOCA ORIGINAL NITIDA dos 430 sprites,
    // restaurada de tools/sprites-antes-expressoes.zip). A
    // expressao limpa e a original desenhada de cada pose.
    // Nao reaplicar tools/corrigir_expressoes.py sem ele
    // aprovar em zoom. Rosto aprovado e likeness intocados.

    /**
     * Trilhas das GARRAS DAS TREVAS (0.29.0): 3 rasgos curvos
     * preto-roxo desenhados por codigo na direcao do golpe --
     * descendente desce, cruzado sobe cruzando, gancho varre
     * de baixo pra cima, baixo varre rente ao chao e o rasgo
     * de recuo risca na frente enquanto recua. A ponta da
     * trilha e a frente da hitbox da mao: sem encostar na
     * hurtbox, nao ha faisca (contato real, igual sempre).
     * Coordenadas locais do sprite (frente = +x).
     */

    /** Mao ABERTA em garra do Darkness (0.30.3, pedido do
     *  Guigo: sempre mao aberta em garra arranhando, nunca
     *  punho socando). Overlay desenhado por codigo sobre o
     *  punho do sprite nas poses de golpe: palma + 4 dedos
     *  abertos curvados + polegar, unhas roxas de garra na
     *  ponta. Coordenada local do sprite (origem nos pes,
     *  frente = +x); angulo em graus, 0 = pra frente,
     *  positivo = pra baixo (rasgo descendente), negativo =
     *  pra cima (gancho). Na silhueta do Assombrado copiando
     *  o Darkness, a mao e preta com contorno roxo. */
    private fun desenharMaoGarra(c: Canvas, x: Float, y: Float,
            s: Float, angulo: Float, tamanho: Float = 1f,
            silhueta: Boolean = false) {
        val pele = if (silhueta) Color.rgb(10, 5, 18)
            else Color.rgb(232, 190, 160)
        val sombra = if (silhueta) Color.rgb(24, 10, 40)
            else Color.rgb(198, 150, 118)
        val contorno = if (silhueta) Color.rgb(124, 58, 237)
            else Color.rgb(30, 16, 34)
        val unha = Color.rgb(168, 85, 247)
        c.save()
        c.translate(x, y)
        c.rotate(angulo)
        c.scale(tamanho, tamanho)
        // Dedos abertos e curvados em garra (vista de lado):
        // bases espalhadas na palma, pontas dobrando pra
        // baixo na direcao do rasgo -- (baseY, comprimento),
        // o ultimo e o polegar, mais curto e mais baixo
        val dedos = listOf(-9f to 23f, -3f to 28f,
            3f to 26f, 9f to 21f, 13f to 15f)
        for (passada in 0..1) {
            p.style = Paint.Style.STROKE
            p.strokeCap = Paint.Cap.ROUND
            for ((baseY, comp) in dedos) {
                val bx = 5f * s
                val by = baseY * s
                val mx = comp * 0.55f * s
                val my = (baseY * 1.15f + 3f) * s
                val tx = comp * s
                val ty = (baseY * 1.25f + 8f) * s
                caminhoPainel.reset()
                caminhoPainel.moveTo(bx, by)
                caminhoPainel.quadTo(mx, my, tx, ty)
                p.strokeWidth = (if (passada == 0) 7.2f
                    else 4.8f) * s
                p.color = if (passada == 0) contorno else pele
                c.drawPath(caminhoPainel, p)
                if (passada == 1) {
                    // Unha de garra roxa na ponta do dedo
                    val ux = tx + 7f * s
                    val uy = ty + 4f * s
                    p.strokeWidth = 2.8f * s
                    p.color = unha
                    c.drawLine(tx, ty, ux, uy, p)
                    p.strokeWidth = 1.4f * s
                    p.color = Color.rgb(216, 180, 254)
                    c.drawLine(tx, ty,
                        tx + (ux - tx) * 0.55f,
                        ty + (uy - ty) * 0.55f, p)
                }
            }
        }
        // Palma cobrindo o punho fechado do sprite
        p.style = Paint.Style.FILL
        p.color = contorno
        c.drawOval(RectF(-11.5f * s, -10f * s, 11.5f * s, 10f * s), p)
        p.color = pele
        c.drawOval(RectF(-9.5f * s, -8f * s,
            9.5f * s, 8f * s), p)
        p.color = sombra
        c.drawOval(RectF(-7f * s, 1f * s, 8f * s, 7.5f * s), p)
        c.restore()
        p.style = Paint.Style.FILL
    }

    private fun desenharTrilhasGarra(c: Canvas, l: Lutador,
                                     altura: Float, s: Float,
                                     intensidade: Float) {
        val alfa = (235f * intensidade).toInt().coerceIn(0, 255)
        if (alfa <= 4) return
        // (inicioX, inicioY, controleX, controleY, fimX, fimY)
        // x em px*s, y em fracao da altura a partir dos pes
        val geo = when {
            l.golpeBaixo -> floatArrayOf(38f, -0.28f, 120f,
                -0.32f, 156f, -0.16f)
            l.ataque == 8 -> floatArrayOf(92f, -0.86f, 146f,
                -0.68f, 108f, -0.46f)
            l.garraEtapa == 3 -> floatArrayOf(44f, -0.44f, 152f,
                -0.56f, 126f, -0.92f)
            l.garraEtapa == 2 -> floatArrayOf(38f, -0.54f, 108f,
                -0.68f, 156f, -0.86f)
            else -> floatArrayOf(38f, -0.88f, 145f, -0.84f,
                148f, -0.56f)
        }
        val x0 = geo[0]; val y0 = geo[1]; val xc = geo[2]
        val yc = geo[3]; val x1 = geo[4]; val y1 = geo[5]
        val deslocamentos = listOf(-13f to -0.038f, 0f to 0f,
            13f to 0.038f)
        p.style = Paint.Style.STROKE
        p.strokeCap = Paint.Cap.ROUND
        for ((dxG, dyG) in deslocamentos) {
            val caminho = Path()
            caminho.moveTo((x0 + dxG) * s,
                (y0 + dyG) * altura)
            caminho.quadTo((xc + dxG) * s,
                (yc + dyG) * altura,
                (x1 + dxG * 0.6f) * s,
                (y1 + dyG) * altura)
            // Camadas: silhueta preto-roxo, roxo vivo, nucleo
            // claro fino -- sem circulo/bola em nenhuma camada
            p.strokeWidth = 9f * s
            p.color = Color.argb(alfa, 18, 4, 34)
            c.drawPath(caminho, p)
            p.strokeWidth = 5f * s
            p.color = Color.argb(alfa, 124, 58, 237)
            c.drawPath(caminho, p)
            p.strokeWidth = 2.2f * s
            p.color = Color.argb(alfa, 216, 180, 254)
            c.drawPath(caminho, p)
        }
        p.style = Paint.Style.FILL
    }


    /** Rastro do pe (0.30.2): crescente afilado PREENCHIDO
     *  seguindo a trajetoria do pe no chute/chute rodado, no
     *  lugar do meio circulo grosso de drawArc (150 graus no
     *  rodado do Nuscas/Piu, arco generico no chute). O raio
     *  CRESCE da cauda pra ponta (a perna estende no giro, nao
     *  e um circulo), a largura afila nas duas pontas com o
     *  maximo perto do pe, os segmentos apagam em fade da
     *  cauda (baixa, perto da canela) pra ponta fina no pe, e
     *  speedlines finas tangentes correm por dentro. Coordenada
     *  local do sprite: origem nos pes, frente = +x. */
    private fun desenharRastroPe(c: Canvas, altura: Float,
            s: Float, intSmear: Float, cor: Int, rodado: Boolean) {
        val centroY = -altura * 0.50f
        val angIni = if (rodado) 64f else 46f
        val angFim = if (rodado) -56f else -44f
        val raioIni = if (rodado) 0.33f else 0.34f
        val raioFim = if (rodado) 0.48f else 0.50f
        val largMax = if (rodado) 0.098f else 0.084f
        fun ponto(tt: Float, recuo: Float): Pair<Float, Float> {
            val ang = (angIni + (angFim - angIni) * tt) *
                0.0174533f
            val raio = altura * (raioIni +
                (raioFim - raioIni) * tt - recuo)
            return cos(ang) * raio to centroY + sin(ang) * raio
        }
        fun largura(tt: Float): Float {
            // Afila na cauda e na ponta; maximo perto do pe
            val u = tt * tt * (0.55f + 0.45f * tt)
            return altura * largMax * sin(3.14159f * 0.92f * u)
        }
        val alfaBase = 195f * intSmear
        val segmentos = 16
        p.style = Paint.Style.FILL
        // Corpo do crescente: segmentos com fade cauda->ponta,
        // nucleo claro mais estreito por cima na metade final
        for (passada in 0..1) {
            for (i in 0 until segmentos) {
                val t0 = i.toFloat() / segmentos
                val t1 = (i + 1).toFloat() / segmentos
                if (passada == 1 && t1 < 0.30f) continue
                val tm = (t0 + t1) / 2f
                val fade = 0.08f + 0.92f * tm * tm
                val alfa = (alfaBase * fade *
                    if (passada == 0) 1f else 0.38f).toInt()
                    .coerceIn(0, 255)
                if (alfa <= 2) continue
                val recuo = if (passada == 0) 0f
                    else largura(tm) / altura * 0.30f
                val fracao = if (passada == 0) 1f else 0.42f
                val (ox0, oy0) = ponto(t0, recuo)
                val (ox1, oy1) = ponto(t1, recuo)
                val (ix1, iy1) = ponto(t1, recuo +
                    largura(t1) / altura * fracao)
                val (ix0, iy0) = ponto(t0, recuo +
                    largura(t0) / altura * fracao)
                caminhoPainel.reset()
                caminhoPainel.moveTo(ox0, oy0)
                caminhoPainel.lineTo(ox1, oy1)
                caminhoPainel.lineTo(ix1, iy1)
                caminhoPainel.lineTo(ix0, iy0)
                caminhoPainel.close()
                p.color = if (passada == 0) Color.argb(alfa,
                    Color.red(cor), Color.green(cor),
                    Color.blue(cor))
                    else Color.argb(alfa, 255, 255, 255)
                c.drawPath(caminhoPainel, p)
            }
        }
        // Fio de luz na borda externa, so no trecho do pe
        p.style = Paint.Style.STROKE
        p.strokeCap = Paint.Cap.ROUND
        p.strokeWidth = 2.4f * s
        p.color = Color.argb((alfaBase * 0.95f).toInt()
            .coerceIn(0, 255), 255, 255, 255)
        caminhoPainel.reset()
        for (i in 0..8) {
            val (px, py) = ponto(0.55f + i * 0.05625f, 0f)
            if (i == 0) caminhoPainel.moveTo(px, py)
            else caminhoPainel.lineTo(px, py)
        }
        c.drawPath(caminhoPainel, p)
        // Speedlines finas tangentes por dentro do crescente,
        // escalonadas e apagando pra tras
        for ((recuo, tIni, gross) in listOf(
                Triple(0.055f, 0.38f, 2.6f),
                Triple(0.105f, 0.50f, 2.0f),
                Triple(0.150f, 0.62f, 1.6f))) {
            p.strokeWidth = gross * s
            p.color = Color.argb((alfaBase * 0.62f).toInt()
                .coerceIn(0, 255), Color.red(cor),
                Color.green(cor), Color.blue(cor))
            caminhoPainel.reset()
            for (i in 0..6) {
                val tt = tIni + (0.97f - tIni) * i / 6f
                val (px, py) = ponto(tt, recuo)
                if (i == 0) caminhoPainel.moveTo(px, py)
                else caminhoPainel.lineTo(px, py)
            }
            c.drawPath(caminhoPainel, p)
        }
        // Ponta fina no pe: triangulo na direcao do movimento
        val (pontaX, pontaY) = ponto(1f, 0f)
        val (antesX, antesY) = ponto(0.93f, 0f)
        var tx = pontaX - antesX; var ty = pontaY - antesY
        val comp = kotlin.math.hypot(tx, ty).coerceAtLeast(1f)
        tx /= comp; ty /= comp
        p.style = Paint.Style.FILL
        p.color = Color.argb((alfaBase).toInt().coerceIn(0, 255),
            255, 255, 255)
        caminhoPainel.reset()
        caminhoPainel.moveTo(pontaX + tx * 15f * s,
            pontaY + ty * 15f * s)
        caminhoPainel.lineTo(pontaX - ty * 5f * s,
            pontaY + tx * 5f * s)
        caminhoPainel.lineTo(pontaX + ty * 5f * s,
            pontaY - tx * 5f * s)
        caminhoPainel.close()
        c.drawPath(caminhoPainel, p)
    }

    private fun desenharSprite(c: Canvas, l: Lutador, x: Float, baseY: Float,
                               virado: Int, s: Float, idleForcado: Boolean,
                               reflexo: Boolean = false): Boolean {
        val pers = movimentoPers(l.def)
        val poseBase = poseDoLutador(l, idleForcado)
        val correndoAgora = poseBase == "correr" && !idleForcado
        val recuando = poseBase == "andar" && l.andando != 0 &&
            l.andando != l.virado && !correndoAgora && !idleForcado
        // Quadro do clip MUGEN (0.15.0): offset/escala/rotacao/
        // smear/ghost proprios do quadro, ticks desiguais
        val (clipAtual, idxQuadro, fracQuadro) =
            quadroAtualFrac(l, idleForcado)
        val quadro = clipAtual.quadros[idxQuadro]
        // INBETWEEN visual (0.28.0): interpola SO as transformacoes
        // (dx/dy/escala/rotacao/ghost/smear) do quadro atual pro
        // proximo do MESMO clip, com hold+ease. A pose desenhada e
        // as caixas (hit/hurt/push) continuam discretas por quadro:
        // gameplay, contato e PvP nao mudam. Regras de contato:
        // golpe NAO interpola atravessando startup->ativo (snap do
        // impacto KOF, punho/pe nunca passa da hitbox) e nos
        // quadros ativos dx/escX ficam travados no quadro (so
        // rotacao/dy/smear/ghost fazem o follow-through); andar/
        // correr/idle tem dx=0 em todo quadro e giram em torno dos
        // pes, entao interpolar nao desliza o pe de apoio.
        val ehGolpe = clipAtual.nome == "soco" ||
            clipAtual.nome == "chute" || clipAtual.nome == "especial"
        val proxQuadro = when {
            clipAtual.loop -> clipAtual.quadros[
                (idxQuadro + 1) % clipAtual.quadros.size]
            idxQuadro + 1 < clipAtual.quadros.size ->
                clipAtual.quadros[idxQuadro + 1]
            else -> null
        }
        val snapImpacto = ehGolpe && idxQuadro == 1
        val ease = if (snapImpacto) 0f
            else easeInbetween(clipAtual, fracQuadro)
        fun interp(a: Float, b: Float) = a + (b - a) * ease
        // Fim da recuperacao do golpe: assenta ate a guarda neutra
        val alvoDx = proxQuadro?.dx ?: if (ehGolpe) 0f else quadro.dx
        val alvoDy = proxQuadro?.dy ?: if (ehGolpe) 0f else quadro.dy
        val alvoEscX = proxQuadro?.escX
            ?: if (ehGolpe) 1f else quadro.escX
        val alvoEscY = proxQuadro?.escY
            ?: if (ehGolpe) 1f else quadro.escY
        val alvoRot = proxQuadro?.rot ?: if (ehGolpe) 0f else quadro.rot
        val ativoTravado = ehGolpe && idxQuadro in 2..3
        val dxAnim = if (ativoTravado) quadro.dx
            else interp(quadro.dx, alvoDx)
        val dyAnim = interp(quadro.dy, alvoDy)
        val escXAnim = if (ativoTravado) quadro.escX
            else interp(quadro.escX, alvoEscX)
        val escYAnim = interp(quadro.escY, alvoEscY)
        val rotAnim = interp(quadro.rot, alvoRot)
        var smearAtual = interp(quadro.smear, proxQuadro?.smear ?: 0f)
        var ghostAtual = interp(quadro.ghost, proxQuadro?.ghost ?: 0f)
        // Rampa de smear no fim da antecipacao: o arco nasce
        // crescendo antes do snap, sem avancar o corpo/punho
        if (snapImpacto && fracQuadro > 0.6f) {
            val rampa = (fracQuadro - 0.6f) / 0.4f
            smearAtual = max(smearAtual, rampa * rampa * 0.45f)
        }
        val pose = quadro.pose
        val bmp = obterSprite(l.def, l.skin, pose) ?: return false
        // Frente a frente sempre: todos os sprites nascem olhando pra
        // direita, EXCETO o idle do Darkness skin 1 (Trevas Profundas),
        // que nasce olhando pra esquerda. Sem esta correcao ele ficava
        // de costas pro oponente na selecao, na luta e na vitoria.
val viradoEfetivo = virado // folhas v0.11: todos olham pra direita
        val t = tempoGlobal
        // Altura 0.9.33: 330px = 61% da tela (x escala do
        // lutador), pes ancorados na base; bob do quadro em px.
        // sv escala os offsets em px junto com o sprite maior.
        val altura = ALTURA_LUTADOR * s * l.def.alturaEscala * fatorPose(pose)
        val sv = s * FATOR_TAMANHO
        var bob = dyAnim * sv
        // Transformacao fluida estilo KOF (0.9.24): squash no
        // agachamento do pulo e no pouso, stretch na subida,
        // tronco inclinado na corrida, reacao por tipo de golpe.
        // Rotacao positiva = tronco pra frente (coordenada local
        // ja espelhada pelo virado), negativa = recuando.
        // 0.30.3: largura na proporcao do Darkness pra todos
        // (larguraEscala do def; rosto/roupa intactos)
        var escalaX = escXAnim * l.def.larguraEscala
        var escalaY = escYAnim
        var rotacao = rotAnim
        var deslocX = virado * dxAnim * sv
        var progressoGolpe = -1f
        if (!idleForcado) {
            // Agachar/defender com transicao suave
            escalaY -= 0.02f * l.agachamento
            escalaX += 0.02f * l.agachamento
            if (l.puloPreT > 0f) {
                // Agachamento/impulso inicial (squash)
                val prog = 1f - (l.puloPreT / pers.prePulo).coerceIn(0f, 1f)
                val forca = prog * pers.squash
                escalaY -= 0.15f * forca
                escalaX += 0.13f * forca
                rotacao += 4f * prog
            }
            if (l.impulsoT > 0f) {
                // Esticada logo que sai do chao (stretch)
                val forca = (l.impulsoT / 0.09f).coerceIn(0f, 1f)
                escalaY += 0.08f * forca
                escalaX -= 0.06f * forca
            }
            if (!l.noChao() && l.def.nome == "PIU") {
                // Pulo em 5 quadros do clip; so o Piu gira comico
                rotacao += sin(t * 14f) * 4f
            }
            if (!l.noChao() && l.ataque == 0 && !l.caido) {
                // Inclinacao continua do arco (0.28.0): tronco
                // sobe ereto, passa pelo apice e inclina pra
                // queda conforme vy -- sem degrau entre os
                // quadros do clip de pular
                rotacao += (-l.vy / 900f).coerceIn(-1f, 1f) * 2.6f
                escalaY += (abs(l.vy) / 900f).coerceIn(0f, 1f) * 0.018f
            }
            if (l.pousoT > 0f) {
                // Compressao breve do pouso, na forca da queda
                val dur = 0.10f + l.pousoForca * 0.07f
                val prog = 1f - (l.pousoT / dur).coerceIn(0f, 1f)
                val forca = sin(prog.coerceIn(0f, 1f) * 3.14159f) *
                    l.pousoForca * pers.squash
                escalaY -= 0.13f * forca
                escalaX += 0.11f * forca
                rotacao += 3f * forca
            }
            if (l.levantarT > 0f) {
                // Levantando agachado pro comeco do round
                val forca = (l.levantarT / 0.42f).coerceIn(0f, 1f)
                escalaY -= 0.10f * forca * pers.squash
                escalaX += 0.08f * forca * pers.squash
            }
            // Andar/correr: inclinacao vem do quadro do clip;
            // so o dash ganha inclinacao extra de personalidade
            if (l.dashT > 0f && poseBase == "andar")
                rotacao += if (l.dashDir == l.virado)
                    pers.inclinacaoCorrida + 3f else -8f
            if (recuando) rotacao -= 3.5f
            // Nuscas: balanco leve de giro na guarda (0.30.0)
            if (l.def.nome == "NUSCAS" && poseBase == "idle")
                rotacao += sin(t * 7f) * 1.6f
        }
        // Golpe (0.28.0): antecipacao recua com inbetween, o
        // ativo entra em SNAP (sem deslize atravessando o
        // impacto) e a recuperacao assenta suave -- timing KOF.
        val avancoVisual = 0f
        if (l.ataque > 0 && l.ataqueDur > 0f && !idleForcado)
            progressoGolpe = (1f - l.ataqueT / l.ataqueDur).coerceIn(0f, 1f)
        // Recuo visual de quem acertou (impacto empurra os dois)
        if (l.recuoT > 0f && !idleForcado)
            deslocX -= virado * 9f * sv * (l.recuoT / 0.10f).coerceIn(0f, 1f)
        // Reacao ao golpe recebido, diferente por tipo: soco
        // estala cabeca/tronco, chute dobra o corpo pra tras,
        // poder joga com aura; depois levanta de volta pra guarda
        var reacaoInt = 0f
        if (l.reacaoT > 0f && l.reacaoDur > 0f && !idleForcado) {
            val prog = 1f - (l.reacaoT / l.reacaoDur).coerceIn(0f, 1f)
            reacaoInt = (1f - prog) * (1f - prog) * l.reacaoForca * pers.reacao
            // Recuo de TRONCO com pes plantados (0.25.0):
            // rotacao total pequena em torno dos pes; so no ar
            // (lancado por pesado/K.O.) o corpo inclina mais.
            val noAr = !l.noChao()
            rotacao -= reacaoInt * when {
                noAr -> 10f
                l.reacaoTipo == 1 -> 2.5f
                l.reacaoTipo == 2 -> 4.5f
                l.reacaoTipo == 3 || l.reacaoTipo == 5 -> 4f
                else -> 3.5f
            }
            deslocX -= virado * reacaoInt * sv * when (l.reacaoTipo) {
                1 -> 5f; 2 -> 9f; 3, 5 -> 8f; else -> 7f
            }
            escalaY -= 0.025f * reacaoInt
            escalaX += 0.02f * reacaoInt
        }
        // Reacao de defesa: escudo recebe, corpo cede um pouco
        var bloqueioInt = 0f
        if (l.bloqueioT > 0f && !idleForcado) {
            bloqueioInt = (l.bloqueioT / 0.16f).coerceIn(0f, 1f)
            rotacao -= 5f * bloqueioInt
            deslocX -= virado * 8f * sv * bloqueioInt
            escalaY -= 0.04f * bloqueioInt
            escalaX += 0.03f * bloqueioInt
        }
        // Pixel-perfect com inbetween (0.28.0): degraus FINOS --
        // rotacao de 0,5 em 0,5 grau, escala de 0,005 em 0,005,
        // deslocamento de 1 em 1px. Continua sprite de arcade
        // (nearest, sem borrao), mas a transicao entre quadros
        // nao pula mais em degrau grosso.
        if (!idleForcado) {
            rotacao = (rotacao / 0.5f).roundToInt() * 0.5f
            escalaX = (escalaX * 200f).roundToInt() / 200f
            escalaY = (escalaY * 200f).roundToInt() / 200f
            deslocX = deslocX.roundToInt().toFloat()
            bob = bob.roundToInt().toFloat()
        }
        val largura = altura * bmp.width / bmp.height
        // Flash branco de 1 tick (0.25.0) + piscar de invuln.
        val piscando = l.flashImpactoT > 0f ||
            (l.piscar > 0f && (tempoGlobal * 28f).toInt() % 2 == 0)
        p.isFilterBitmap = false // nearest (como na v22 aprovada)
val destino = RectF(-largura / 2f, -altura, largura / 2f, 0f)
        c.save()
        c.translate(x + avancoVisual + deslocX, baseY + bob)
        c.scale(viradoEfetivo * escalaX, escalaY)
        if (l.caido && !idleForcado) {
            // Cair em 6 quadros do clip + quiquezinho ao assentar
            val quique = if (l.caidoT > 0.38f)
                sin((l.caidoT - 0.38f) * 18f) * 3f *
                    max(0f, 1f - (l.caidoT - 0.38f) * 3f) else 0f
            c.rotate(rotacao + quique * 0.4f)
        } else {
            c.rotate(rotacao)
        }
        // Reflexo no piso (0.21.0): copia espelhada achatada
        // sob os pes, com fade pra baixo (saveLayer + DST_IN),
        // so na luta e perto do chao - ancora o lutador no palco
        if (reflexo && l.y < 130f && !emSilhuetaRef(l)) {
            val forcaRef = 0.15f * (1f - l.y / 130f) // sutil (0.25.0)
            val camadaRef = RectF(destino.left - 8f, -6f,
                destino.right + 8f, altura * 0.46f)
            c.saveLayer(camadaRef, null)
            c.save()
            c.scale(1f, -0.42f)
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0.55f, 0f, 0f, 0f, 10f,
                0f, 0.55f, 0f, 0f, 6f,
                0f, 0f, 0.70f, 0f, 22f,
                0f, 0f, 0f, forcaRef, 0f)))
            c.drawBitmap(bmp, null, destino, p)
            c.restore()
            p.colorFilter = null
            p.shader = android.graphics.LinearGradient(
                0f, 0f, 0f, altura * 0.42f,
                Color.argb(255, 255, 255, 255),
                Color.argb(0, 255, 255, 255),
                android.graphics.Shader.TileMode.CLAMP)
            p.xfermode = PorterDuffXfermode(PorterDuff.Mode.DST_IN)
            c.drawRect(camadaRef, p)
            p.xfermode = null
            p.shader = null
            c.restore()
        }
        // Bracos balancando na corrida: linhas de movimento ao
        // lado do tronco, alternando no ritmo do passo
        if (correndoAgora) {
            p.style = Paint.Style.STROKE; p.strokeCap = Paint.Cap.ROUND
            for (i in 0 until 3) {
                // 0.28.0: balanco preso a FASE do passo (2 passos
                // por ciclo), nao ao relogio -- nao dessincroniza
                // das pernas com lag/overclock/velocidade
                val balanco = sin(l.fasePasso * 12.566f +
                    i * 1.1f) * 16f * s
                val yy = -altura * (0.52f + i * 0.13f)
                p.strokeWidth = 4.5f * s
                p.color = if (l.assombrado)
                    Color.argb(95, 185, 28, 28)
                    else Color.argb(95, Color.red(l.def.aura),
                        Color.green(l.def.aura), Color.blue(l.def.aura))
                c.drawLine(-81f * s + balanco, yy, -26f * s + balanco, yy - 9f * s, p)
            }
            p.style = Paint.Style.FILL
        }
        // ASSOMBRADO (0.9.32): silhueta de pessoa de verdade em
        // TODAS as poses - o sprite do estilo copiado escurecido,
        // na mesma altura/proporcao/pixel-art dos outros (antes a
        // forma padrao era um boneco vetorial fora de proporcao).
        // Copiando outro estilo, o corpo muda junto: e assim que
        // se ve quem ele esta imitando, com olhos na cor da skin.
        val emSilhueta = l.assombrado || l.silhuetaVisual
        val corOlhos = if (l.assombrado)
            corOlhosAssombrado(l.skin) else Color.rgb(255, 60, 60)
        // Fantasma da reacao: silhueta deslocada pra tras no impacto
        if (reacaoInt > 0.05f) {
            val corFantasma = if (l.reacaoTipo == 3 || l.reacaoTipo == 5)
                l.def.aura else Color.rgb(250, 204, 21)
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, Color.red(corFantasma).toFloat(),
                0f, 0f, 0f, 0f, Color.green(corFantasma).toFloat(),
                0f, 0f, 0f, 0f, Color.blue(corFantasma).toFloat(),
                0f, 0f, 0f, 0.35f * min(1f, reacaoInt), 0f)))
            val recuoFantasma = -22f * reacaoInt * s
            c.drawBitmap(bmp, null, RectF(destino.left + recuoFantasma,
                destino.top - 4f * s, destino.right + recuoFantasma,
                destino.bottom - 4f * s), p)
        }
        // Contorno escuro integrado: silhueta do sprite deslocada
        // nos 8 lados, igual ao contorno dos sprites SNK/KOF.
        // No Assombrado o contorno e roxo, pra separar o corpo
        // preto do fundo escuro sem virar halo.
        run {
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, if (emSilhueta) 92f else 8f,
                0f, 0f, 0f, 0f, if (emSilhueta) 40f else 4f,
                0f, 0f, 0f, 0f, if (emSilhueta) 150f else 18f,
                0f, 0f, 0f, if (emSilhueta) 0.8f else 0.92f, 0f)))
            val contorno = 2.2f * s
            for ((ox, oy) in listOf(-contorno to 0f, contorno to 0f, 0f to -contorno,
                    0f to contorno, -contorno to -contorno, contorno to -contorno,
                    -contorno to contorno, contorno to contorno)) {
                c.drawBitmap(bmp, null, RectF(destino.left + ox, destino.top + oy,
                    destino.right + ox, destino.bottom + oy), p)
            }
            p.colorFilter = null
        }
        // Silhueta: aura negra pulsante atras do corpo e olhos
        // vermelhos brilhantes. No golpe, o corpo e o sprite do
        // estilo copiado em preto solido (sem sprite novo).
        if (emSilhueta) {
            val pulso = 0.5f + 0.5f * sin(tempoGlobal * 6f)
            p.color = Color.argb((95 + pulso * 60).toInt(), 8, 3, 18)
            c.drawOval(RectF(destino.left - 26f * s, destino.top - 13f * s,
                destino.right + 26f * s, destino.bottom + 5f * s), p)
            p.color = Color.argb((45 + pulso * 35).toInt(),
                Color.red(corOlhos) / 3, Color.green(corOlhos) / 3,
                Color.blue(corOlhos) / 3)
            c.drawOval(RectF(destino.left - 13f * s, destino.top - 5f * s,
                destino.right + 13f * s, destino.bottom + 3f * s), p)
        }
        p.colorFilter = when {
            piscando && emSilhueta ->
                ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                    0f, 0f, 0f, 0f, 120f, 0f, 0f, 0f, 0f, 40f,
                    0f, 0f, 0f, 0f, 180f, 0f, 0f, 0f, 1f, 0f)))
            piscando -> ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 0f, 255f,
                0f, 0f, 0f, 0f, 255f, 0f, 0f, 0f, 1f, 0f)))
            emSilhueta -> ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, 5f, 0f, 0f, 0f, 0f, 3f,
                0f, 0f, 0f, 0f, 14f, 0f, 0f, 0f, 1f, 0f)))
            else -> null
        }
        // Ghost do quadro (0.15.0): copia translucida na cor da
        // aura atras do corpo, forca definida quadro a quadro
        // no clip (golpe, corrida, apanhar, cair)
        if (ghostAtual > 0.01f && !idleForcado) {
            val salvoFiltro = p.colorFilter
            p.colorFilter = ColorMatrixColorFilter(ColorMatrix(floatArrayOf(
                0f, 0f, 0f, 0f, Color.red(l.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.green(l.def.aura).toFloat(),
                0f, 0f, 0f, 0f, Color.blue(l.def.aura).toFloat(),
                0f, 0f, 0f, ghostAtual, 0f)))
            val recuoGhost = (14f + 34f * ghostAtual) * s
            c.drawBitmap(bmp, null, RectF(destino.left - recuoGhost,
                destino.top, destino.right - recuoGhost,
                destino.bottom), p)
            p.colorFilter = salvoFiltro
        }
        // Movimento secundario em faixas (0.10.0): o sprite e
        // desenhado em 6 faixas horizontais; as de cima
        // (cabelo, colete, bracos) atrasam alguns px em relacao
        // aos pes conforme o movimento - sensacao de animacao
        // desenhada quadro a quadro, sem arte nova e sem mudar
        // o personagem aprovado (deslocamento maximo ~4px).
        run {
            val ampFaixa = when {
                idleForcado || l.caido -> 0f
                correndoAgora || l.dashT > 0f -> 4f
                poseBase == "andar" -> 2.6f
                !l.noChao() -> 3f
                l.ataque > 0 -> 2f
                else -> 1.3f // idle: respiracao do cabelo/roupa
            } * s
            if (ampFaixa <= 0f) {
                c.drawBitmap(bmp, null, destino, p)
            } else {
                // 0.28.0: andando/correndo, a fase das faixas e a
                // MESMA do ciclo de passo (distancia), entao o
                // cabelo/roupa balanca junto com as pernas e
                // inverte ao recuar; parado, respira pelo relogio
                val faseFaixa = when {
                    correndoAgora || poseBase == "andar" ->
                        l.fasePasso * 12.566f
                    else -> t * pers.idleFreq * 2.2f
                }
                val faixas = 6
                val altSrc = bmp.height / faixas
                val altDst = (destino.bottom - destino.top) / faixas
                for (f in 0 until faixas) {
                    // f=0 topo (mais atraso), f=5 pes (ancorados)
                    val peso = (faixas - 1 - f).toFloat() /
                        (faixas - 1)
                    val dxFaixa = sin(faseFaixa -
                        f * 0.75f) * ampFaixa * peso * peso
                    val srcTopo = max(0, f * altSrc - 1)
                    val srcBase = min(bmp.height,
                        (f + 1) * altSrc + 1)
                    val dstTopo = destino.top + f * altDst -
                        altDst / altSrc
                    val dstBase = destino.top + (f + 1) * altDst +
                        altDst / altSrc
                    c.drawBitmap(bmp,
                        Rect(0, srcTopo, bmp.width, srcBase),
                        RectF(destino.left + dxFaixa, dstTopo,
                            destino.right + dxFaixa, dstBase), p)
                }
            }
        }
        p.colorFilter = null
        if (emSilhueta && !l.caido) {
            // Olhos em fenda na altura do rosto, olhar zangado
            val olhoY = destino.top + altura * 0.082f
            val olhoX = largura * 0.08f
            val sep = largura * 0.05f
            p.color = Color.argb(80, Color.red(corOlhos),
                Color.green(corOlhos), Color.blue(corOlhos))
            c.drawCircle(olhoX - sep, olhoY, 5.5f * s, p)
            c.drawCircle(olhoX + sep, olhoY, 5.5f * s, p)
            p.style = Paint.Style.STROKE
            p.strokeCap = Paint.Cap.ROUND
            p.strokeWidth = 4.2f * s
            p.color = corOlhos
            c.drawLine(olhoX - sep - 8f * s, olhoY - 4.5f * s,
                olhoX - sep + 8f * s, olhoY + 2f * s, p)
            c.drawLine(olhoX + sep + 8f * s, olhoY - 4.5f * s,
                olhoX + sep - 8f * s, olhoY + 2f * s, p)
            p.style = Paint.Style.FILL
        }
        // Sem overlay de expressao: a boca e a original
        // desenhada do sprite, nitida (0.30.5).
        // Arco de movimento (motion smear) do golpe, na janela
        // ativa: soco risca reto, chute varre em arco, poder e
        // avanco deixam rastro de aura (0.9.24)
        if (smearAtual > 0.01f && l.ataque in listOf(1, 2, 3, 5, 6, 7, 8)) {
            val intSmear = smearAtual
            val alfa = (115 * intSmear).toInt().coerceIn(0, 255)
            if (l.def.nome == "DARKNESS" && l.garraEtapa > 0 &&
                l.ataque in listOf(1, 2, 3, 5, 7, 8)) {
                // Trilhas de 3 garras preto-roxo (0.29.0) no
                // lugar do smear generico
                desenharTrilhasGarra(c, l, altura, s, intSmear)
            } else if ((l.def.nome == "NUSCAS" ||
                    l.def.nome == "PIU") &&
                l.ataque in listOf(2, 3, 5, 7, 8)) {
                // Rastro do pe do giro/chute rodado (0.30.2):
                // crescente afilado na trajetoria do pe, sem o
                // meio circulo grosso de antes
                desenharRastroPe(c, altura, s, intSmear,
                    l.def.aura, rodado = true)
            } else if ((l.def.nome == "BATUTA" ||
                    l.def.nome == "MUSHI") &&
                l.ataque in listOf(3, 5, 6, 7)) {
                // Cunha pesada de ombro/agarrão/Punho Sismico
                val yy = -altura * 0.66f
                val cunha = Path()
                cunha.moveTo(-30f * s, yy - 18f * s)
                cunha.lineTo(158f * s, yy - 6f * s)
                cunha.lineTo(158f * s, yy + 14f * s)
                cunha.lineTo(-30f * s, yy + 24f * s)
                cunha.close()
                p.style = Paint.Style.FILL
                p.color = Color.argb(alfa, Color.red(l.def.aura),
                    Color.green(l.def.aura), Color.blue(l.def.aura))
                c.drawPath(cunha, p)
                p.style = Paint.Style.STROKE
                p.strokeCap = Paint.Cap.ROUND
                p.strokeWidth = 5f * s
                p.color = Color.argb(alfa, 255, 255, 255)
                c.drawLine(-10f * s, yy + 4f * s,
                    150f * s, yy + 8f * s, p)
                p.style = Paint.Style.FILL
            } else when (l.ataque) {
                1 -> { // soco: cunha horizontal na altura do ombro
                    val yy = -altura * 0.74f
                    val cunha = Path()
                    cunha.moveTo(18f * s, yy - 17f * s)
                    cunha.lineTo(160f * s, yy - 4f * s)
                    cunha.lineTo(160f * s, yy + 12f * s)
                    cunha.lineTo(18f * s, yy + 22f * s)
                    cunha.close()
                    p.style = Paint.Style.FILL
                    p.color = Color.argb(alfa, 255, 255, 255)
                    c.drawPath(cunha, p)
                    p.style = Paint.Style.STROKE; p.strokeCap = Paint.Cap.ROUND
                    p.strokeWidth = 4f * s
                    p.color = Color.argb(alfa, Color.red(l.def.aura),
                        Color.green(l.def.aura), Color.blue(l.def.aura))
                    for (dy in listOf(-29f, 0f, 29f))
                        c.drawLine(39f * s, yy + dy * s, 155f * s, yy + dy * 0.7f * s, p)
                    p.style = Paint.Style.FILL
                }
                2, 6 -> { // chute/cabecada: rastro do pe
                    // (0.30.2), crescente afilado sem arco grosso
                    desenharRastroPe(c, altura, s, intSmear,
                        l.def.aura, rodado = false)
                }
                else -> { // poder/avanco: rastro alongado de aura
                    val yy = -altura * 0.66f
                    val rastroGolpe = Path()
                    rastroGolpe.moveTo(-76f * s, yy + 21f * s)
                    rastroGolpe.lineTo(60f * s, yy - 26f * s)
                    rastroGolpe.lineTo(165f * s, yy - 5f * s)
                    rastroGolpe.lineTo(60f * s, yy + 31f * s)
                    rastroGolpe.close()
                    p.style = Paint.Style.FILL
                    p.color = Color.argb(alfa, Color.red(l.def.aura),
                        Color.green(l.def.aura), Color.blue(l.def.aura))
                    c.drawPath(rastroGolpe, p)
                    p.style = Paint.Style.STROKE; p.strokeCap = Paint.Cap.ROUND
                    p.strokeWidth = 4f * s
                    p.color = Color.argb(alfa, 255, 255, 255)
                    for (dy in listOf(-21f, 5f, 29f))
                        c.drawLine(-52f * s, yy + dy * s, 147f * s, yy + dy * 0.6f * s, p)
                    p.style = Paint.Style.FILL
                }
            }
        }
        // Mao aberta em garra (0.30.3): Darkness NUNCA soca de
        // punho fechado -- overlay de garra sobre o punho do
        // sprite em toda pose de golpe (antecipacao, ativo e
        // recuperacao do clip), na direcao de cada rasgo, junto
        // das trilhas de 3 garras. Vitoria de bracos pro alto
        // tambem e de garra aberta. Idle de bracos cruzados e
        // taunt2 ja sao de mao aberta/recolhida, sem overlay.
        if (l.def.nome == "DARKNESS" && !idleForcado &&
            !l.caido && (l.ataque in listOf(1, 2, 3, 5, 7, 8) ||
                pose == "vitoria")) {
            val angRasgo = when {
                l.golpeBaixo -> 55f
                l.garraEtapa == 3 -> -55f
                l.garraEtapa == 2 -> -25f
                else -> 35f
            }
            when (pose) {
                "soco" -> {
                    desenharMaoGarra(c,
                        (if (l.golpeBaixo) 80f else 82f) * s,
                        -altura * (if (l.golpeBaixo) 0.48f
                            else 0.77f),
                        s, angRasgo, 1.1f, emSilhueta)
                    // Mao de tras tambem aberta, nunca punho
                    desenharMaoGarra(c, -84f * s,
                        -altura * 0.67f, s, -140f, 0.85f,
                        emSilhueta)
                }
                "soco2" -> {
                    desenharMaoGarra(c, 96f * s,
                        -altura * 0.54f, s, -20f, 0.95f,
                        emSilhueta)
                    desenharMaoGarra(c, -40f * s,
                        -altura * 0.80f, s, -140f, 0.9f,
                        emSilhueta)
                }
                "chute" -> desenharMaoGarra(c, 45f * s,
                    -altura * 0.78f, s, -30f, 0.95f, emSilhueta)
                "chute2" -> {
                    desenharMaoGarra(c, 70f * s,
                        -altura * 0.62f, s, -15f, 0.9f,
                        emSilhueta)
                    desenharMaoGarra(c, 45f * s,
                        -altura * 0.45f, s, 30f, 0.85f,
                        emSilhueta)
                }
                "especial" -> desenharMaoGarra(c, 60f * s,
                    -altura * 0.71f, s,
                    if (l.garraEtapa == 3) -50f else 20f,
                    1.1f, emSilhueta)
                "especial2" -> desenharMaoGarra(c, 66f * s,
                    -altura * 0.58f, s, -10f, 1.0f, emSilhueta)
                "vitoria" -> {
                    desenharMaoGarra(c, -95f * s,
                        -altura * 1.0f, s, -115f, 0.95f,
                        emSilhueta)
                    desenharMaoGarra(c, 95f * s,
                        -altura * 1.0f, s, -65f, 0.95f,
                        emSilhueta)
                }
            }
        }
        c.restore()
        p.colorFilter = null
        // Frase do taunt (0.10.2, so texto sobre a pose de
        // sempre; Darkness mantem a marca de ansiedade dos
        // dedos estalando). Assombrado fala como o estilo
        // copiado, igual aos sons dele.
        if (pose == "taunt") {
            val fraseTaunt = when (l.def.nome) {
                "MUSHI" -> "Talento eu tenho! Vem que eu projeto, amigo!"
                "ALEX" -> "Eu já venci um dragão, juro! Podem concordar!"
                "NUSCAS" -> "Giro, troco de lado e já era!"
                "BATUTA" -> "Death metal punk!"
                "PIU" -> "Qua-qua! Tô me esforçando, calma!"
                else -> "💢"
            }
            if (fraseTaunt == "💢") texto(c, fraseTaunt,
                x + 58f * s * viradoEfetivo,
                baseY - altura - 10f * s, 29f * s, Color.WHITE)
            else texto(c, fraseTaunt,
                x.coerceIn(205f, 755f),
                baseY - altura - 14f * s, 21f * s, Color.WHITE)
        }
        // Escudo azul ao defender (a pose ja e a de agachar/guarda);
        // no impacto do bloqueio ele pulsa e expande (0.9.24)
        if ((l.defendendo || bloqueioInt > 0f) && !idleForcado) {
            val raioEscudo = (76f + 16f * bloqueioInt) * s
            p.style = Paint.Style.STROKE
            p.strokeWidth = (5f + 7f * bloqueioInt) * s
            p.color = Color.argb((180 + 75 * bloqueioInt).toInt(), 56, 189, 248)
            c.drawArc(RectF(x + deslocX - raioEscudo, baseY - altura * 0.92f,
                            x + deslocX + raioEscudo, baseY - altura * 0.08f),
                if (viradoEfetivo > 0) -70f else 110f, 140f, false, p)
            p.style = Paint.Style.FILL
        }
        // Aura das trevas do Darkness com energia alta / teleporte
        if (l.def.nome == "DARKNESS" && !l.assombrado &&
            (l.energia >= 50f || l.invulnT > 0f) && !idleForcado) {
            val pulso = 0.5f + 0.5f * sin(tempoGlobal * 8f)
            p.color = Color.argb((46 + pulso * 44).toInt(), 168, 85, 247)
            c.drawOval(RectF(x - 76f * s, baseY - altura * 1.02f, x + 76f * s, baseY), p)
        }
        // Postura de contra-ataque do Mushi (0.30.0)
        if (l.contraT > 0f && !idleForcado) {
            texto(c, "CONTRA-ATAQUE!", x, baseY - altura - 29f * s,
                24f * s, Color.rgb(125, 211, 252))
        }
        // Alex armado pelas costas (0.30.0)
        if (l.costasT > 0f && !idleForcado) {
            texto(c, "PELAS COSTAS!", x, baseY - altura - 29f * s,
                24f * s, Color.rgb(254, 215, 170))
        }
        if (l.dancaT > 0f && !idleForcado) {
            texto(c, "♪ ♫ ♪", x, baseY - altura - 31f * s + sin(tempoGlobal * 11f) * 8f,
                39f * s, Color.rgb(56, 189, 248))
        }
        return true
    }
    private fun desenharLutador(c: Canvas, l: Lutador, x: Float, baseY: Float, virado: Int,
                                s0: Float, idleForcado: Boolean = false,
                                reflexo: Boolean = false) {
        if (desenharSprite(c, l, x, baseY, virado, s0, idleForcado, reflexo)) return
        if (l.assombrado &&
            (l.ataque !in listOf(1, 2, 3, 5, 6, 7, 8) || idleForcado)) {
            // Reserva sem sprite: mesma silhueta de pessoa
            c.save(); c.translate(x, baseY)
            c.scale(virado.toFloat(), 1f)
            desenharAssombradoForma(c, 343f * s0,
                corOlhosAssombrado(l.skin))
            c.restore()
            return
        }
        val s = s0 * l.def.alturaEscala * FATOR_TAMANHO
        // Reserva sem sprite: silhueta continua preta
        val def = if (l.assombrado || l.silhuetaVisual) l.def.copy(
            pele = Color.BLACK, cabelo = Color.BLACK,
            roupa = Color.BLACK, calca = Color.BLACK,
            aura = Color.rgb(168, 85, 247)) else l.def
        val f = virado.toFloat()
        val t = tempoGlobal
        val respirar = sin(t * 4.2f + x * 0.01f) * 2f * s
        val pers = movimentoPers(def)
        val agachado = (l.agachado || l.puloPreT > 0f ||
            l.levantarT > 0.16f || l.pousoT > 0.03f) && !idleForcado
        val alturaQuadril = (if (agachado) 62f else 96f) * s
        val quadrilY = baseY - alturaQuadril + respirar * 0.3f
        val ombroY = quadrilY - (if (agachado) 44f else 62f) * s + respirar
        val cabecaY = ombroY - 30f * s
        val inclinacao = when {
            l.caido -> 0f
            l.hitstun > 0f -> -14f * s * pers.reacao
            l.correndo -> pers.inclinacaoCorrida * 2.2f * s
            l.andando != 0 && l.andando != l.virado -> -6f * s
            !l.noChao() -> (6f - 4f * (l.vy / l.def.puloVy).coerceIn(-1f, 1f)) * s
            l.ataque == 2 -> 8f * s
            agachado -> 10f * s
            else -> 3f * s
        } * f
        val ombroX = x + inclinacao
        val cabecaX = ombroX + 4f * s * f
        val piscando = l.piscar > 0f && (tempoGlobal * 28f).toInt() % 2 == 0
        val pele = if (piscando) Color.WHITE else def.pele
        val roupa = if (piscando) Color.WHITE else def.roupa

        if (l.caido) {
            // Caido no chao
            linha(c, x - 70f * s * f, baseY - 14f * s, x + 40f * s * f, baseY - 18f * s, 20f * s, def.calca)
            linha(c, x + 30f * s * f, baseY - 18f * s, x + 86f * s * f, baseY - 22f * s, 24f * s, roupa)
            p.color = pele
            c.drawCircle(x + 104f * s * f, baseY - 24f * s, 17f * s, p)
            desenharCabelo(c, x + 104f * s * f, baseY - 24f * s, f, s, def, caido = true)
            return
        }

        // Aura roxa fraca (idle e especial)
        if (idleForcado || (l.ataque == 0 && l.noChao()) || l.ataque == 3 || l.ataque == 7 || l.ataque == 8) {
            val pulso = 0.5f + 0.5f * sin(t * 5.6f)
            p.color = Color.argb((36 + pulso * 30).toInt(), 168, 85, 247)
            c.drawOval(RectF(x - 46f * s, cabecaY - 34f * s, x + 46f * s, baseY), p)
        }

        // Pernas finas (jeans) + tenis
        val passo = if (l.andando != 0 && !idleForcado)
            sin(t * if (l.correndo || l.dashT > 0f) pers.correrFreq else pers.andarFreq) *
                (if (l.correndo) 34f else 24f) * s else 0f
        val peTrasX: Float; val peTrasY: Float; val peFrenteX: Float; val peFrenteY: Float
        when {
            l.ataque == 2 -> { // chute: perna da frente esticada
                peFrenteX = x + 86f * s * f; peFrenteY = quadrilY + 6f * s
                peTrasX = x - 16f * s * f; peTrasY = baseY
            }
            !l.noChao() && !idleForcado -> {
                // No ar: subida pernas recolhidas, queda pernas
                // se preparando pro pouso (0.9.24)
                if (l.vy > 140f) {
                    peFrenteX = x + 26f * s * f; peFrenteY = baseY - 42f * s
                    peTrasX = x - 28f * s * f; peTrasY = baseY - 26f * s
                } else if (l.vy < -140f) {
                    peFrenteX = x + 34f * s * f; peFrenteY = baseY - 14f * s
                    peTrasX = x - 20f * s * f; peTrasY = baseY - 8f * s
                } else {
                    peFrenteX = x + 30f * s * f; peFrenteY = baseY - 30f * s
                    peTrasX = x - 24f * s * f; peTrasY = baseY - 16f * s
                }
            }
            agachado -> {
                peFrenteX = x + 38f * s * f; peFrenteY = baseY
                peTrasX = x - 34f * s * f; peTrasY = baseY
            }
            else -> {
                peFrenteX = x + (24f * s + passo) * f; peFrenteY = baseY - max(0f, passo) * 0.4f
                peTrasX = x + (-24f * s - passo) * f; peTrasY = baseY - max(0f, -passo) * 0.4f
            }
        }
        // Perna de tras, depois a da frente (joelho no meio)
        linha(c, x, quadrilY, (x + peTrasX) / 2 + 8f * s * f, (quadrilY + peTrasY) / 2, 15f * s, def.calca)
        linha(c, (x + peTrasX) / 2 + 8f * s * f, (quadrilY + peTrasY) / 2, peTrasX, peTrasY - 6f * s, 13f * s, def.calca)
        linha(c, x, quadrilY, (x + peFrenteX) / 2 + 10f * s * f, (quadrilY + peFrenteY) / 2, 15f * s, def.calca)
        linha(c, (x + peFrenteX) / 2 + 10f * s * f, (quadrilY + peFrenteY) / 2, peFrenteX, peFrenteY - 6f * s, 13f * s, def.calca)
        // Rasgo no jeans (detalhe claro no joelho)
        p.color = pele
        c.drawCircle((x + peFrenteX) / 2 + 12f * s * f, (quadrilY + peFrenteY) / 2, 4f * s, p)
        // Tenis
        linha(c, peTrasX - 6f * s * f, peTrasY - 4f * s, peTrasX + 14f * s * f, peTrasY - 4f * s, 10f * s, Color.rgb(24, 24, 30))
        linha(c, peFrenteX - 6f * s * f, peFrenteY - 4f * s, peFrenteX + 14f * s * f, peFrenteY - 4f * s, 10f * s, Color.rgb(24, 24, 30))

        // Cabelao atras do corpo (cacheado, ate a cintura)
        desenharCabelo(c, cabecaX, cabecaY, f, s, def, caido = false)

        // Torso magrinho: camiseta + colete aberto
        linha(c, x, quadrilY, ombroX, ombroY, 30f * s, Color.rgb(28, 20, 40))
        // Colete metal (laterais pretas)
        linha(c, x - 13f * s * f, quadrilY, ombroX - 14f * s * f, ombroY, 13f * s, roupa)
        linha(c, x + 13f * s * f, quadrilY, ombroX + 14f * s * f, ombroY, 13f * s, roupa)
        // Estampa Darkness Metal no peito
        texto(c, "DM", ombroX + 2f * s * f, ombroY + 26f * s, 15f * s, def.aura)

        // Bracos finos conforme a pose
        val ombroFrenteX = ombroX + 12f * s * f
        val ombroTrasX = ombroX - 12f * s * f
        when {
            l.ataque == 1 -> { // soco (Darkness: garra aberta)
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 62f * s * f, ombroY + 10f * s, 11f * s, pele)
                if (def.nome == "DARKNESS") {
                    // Dedos abertos em garra, sem punho fechado
                    for (dyDedo in listOf(-14f, -5f, 4f, 13f))
                        linha(c, ombroFrenteX + 62f * s * f,
                            ombroY + 10f * s,
                            ombroFrenteX + 84f * s * f,
                            ombroY + (10f + dyDedo) * s,
                            4.5f * s, pele)
                } else {
                    p.color = pele; c.drawCircle(ombroFrenteX + 68f * s * f, ombroY + 10f * s, 9f * s, p)
                }
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 10f * s * f, ombroY + 40f * s, 11f * s, pele)
            }
            l.ataque == 3 || l.ataque == 7 || l.ataque == 8 -> { // especial/direcional: maos juntas pra frente
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 44f * s * f, ombroY + 22f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 52f * s * f, ombroY + 30f * s, 11f * s, pele)
                if (def.nome == "DARKNESS") {
                    // 0.24.0: chama/garra nas maos, sem bola roxa
                    desenharChamaTrevas(c, ombroFrenteX + 62f * s * f,
                        ombroY + 24f * s, f, escala = 0.62f * s)
                } else {
                    p.color = Color.argb(120, 168, 85, 247)
                    c.drawCircle(ombroFrenteX + 56f * s * f, ombroY + 24f * s, 20f * s, p)
                }
            }
            l.ataque == 4 -> { // taunt: bracos pra frente, maos cruzadas estalando dedos
                val tremida = sin(t * 52f) * 2f * s
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 52f * s * f, ombroY + 18f * s + tremida, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 60f * s * f, ombroY + 10f * s - tremida, 11f * s, pele)
                texto(c, "✦", ombroFrenteX + 66f * s * f, ombroY + 8f * s, 20f * s, Color.rgb(250, 204, 21))
                texto(c, "💢", cabecaX + 30f * s * f, cabecaY - 22f * s, 20f * s, Color.WHITE)
            }
            l.defendendo -> { // guarda
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX + 26f * s * f, ombroY + 30f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX + 30f * s * f, ombroY + 14f * s, 11f * s, pele)
                p.style = Paint.Style.STROKE; p.strokeWidth = 4f * s
                p.color = Color.argb(180, 56, 189, 248)
                c.drawArc(RectF(x - 8f * s, ombroY - 16f * s, x + 76f * s * f, quadrilY + 20f * s),
                    if (f > 0) -70f else 110f, 140f, false, p)
                p.style = Paint.Style.FILL
            }
            l.hitstun > 0f -> {
                linha(c, ombroFrenteX, ombroY + 6f * s, ombroFrenteX - 20f * s * f, ombroY - 16f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s, ombroTrasX - 26f * s * f, ombroY + 24f * s, 11f * s, pele)
            }
            (l.andando != 0 || l.correndo) && !idleForcado -> {
                // Bracos balancando ao andar/correr (0.9.24)
                val balanco = sin(t * if (l.correndo) pers.correrFreq
                    else pers.andarFreq) * (if (l.correndo) 30f else 18f) * s
                linha(c, ombroFrenteX, ombroY + 6f * s,
                    ombroFrenteX + (14f * s + balanco) * f, ombroY + 42f * s, 11f * s, pele)
                linha(c, ombroTrasX, ombroY + 6f * s,
                    ombroTrasX + (14f * s - balanco) * f, ombroY + 42f * s, 11f * s, pele)
            }
            else -> { // idle: bracos cruzados (pose dele) com aura nos bracos
                linha(c, ombroTrasX, ombroY + 8f * s, ombroX + 20f * s * f, ombroY + 34f * s, 11f * s, pele)
                linha(c, ombroFrenteX, ombroY + 8f * s, ombroX - 16f * s * f, ombroY + 40f * s, 11f * s, pele)
                val pulso = 0.5f + 0.5f * sin(t * 5.6f)
                p.color = Color.argb((70 + pulso * 60).toInt(), 168, 85, 247)
                c.drawOval(RectF(ombroX - 26f * s, ombroY + 14f * s, ombroX + 30f * s, ombroY + 50f * s), p)
            }
        }

        // Cabeca: rosto, olhos com lapis, bigode + cavanhaque
        p.color = pele
        c.drawCircle(cabecaX, cabecaY, 19f * s, p)
        // Sombra/lapis nos olhos
        p.color = Color.argb(160, 30, 20, 50)
        c.drawOval(RectF(cabecaX + 2f * s * f - 8f * s, cabecaY - 8f * s,
            cabecaX + 2f * s * f + 14f * s, cabecaY + 4f * s), p)
        p.color = Color.rgb(20, 16, 28)
        c.drawCircle(cabecaX + 9f * s * f, cabecaY - 2f * s, 3.2f * s, p)
        // Sobrancelha
        linha(c, cabecaX + 2f * s * f, cabecaY - 10f * s, cabecaX + 15f * s * f, cabecaY - 8f * s, 3.5f * s, Color.rgb(24, 18, 30))
        run {
            // Bigode + cavanhaque
            p.color = Color.rgb(28, 20, 34)
            c.drawOval(RectF(cabecaX + 2f * s * f - 9f * s, cabecaY + 6f * s,
                cabecaX + 2f * s * f + 15f * s, cabecaY + 13f * s), p)
            val barba = Path()
            barba.moveTo(cabecaX - 6f * s, cabecaY + 12f * s)
            barba.lineTo(cabecaX + 16f * s * f, cabecaY + 12f * s)
            barba.lineTo(cabecaX + 6f * s * f, cabecaY + 30f * s)
            barba.close()
            c.drawPath(barba, p)
        }
        // Franja cacheada por cima
        desenharFranja(c, cabecaX, cabecaY, f, s, def)
    }

    private fun desenharCabelo(c: Canvas, cabecaX: Float, cabecaY: Float, f: Float, s: Float,
                               def: LutadorDef, caido: Boolean) {
        // Cachos: fileiras de circulos descendo pelas costas e lados
        p.color = def.cabelo
        val comprimento = if (caido) 4 else 7
        for (i in 0 until comprimento) {
            val yy = cabecaY - 14f * s + i * 15f * s
            val onda = sin(i * 1.7f) * 4f * s
            c.drawCircle(cabecaX - 17f * s * f + onda, yy, 11f * s, p)
            c.drawCircle(cabecaX - 8f * s * f - onda, yy + 6f * s, 10f * s, p)
            if (i < 3) c.drawCircle(cabecaX + 15f * s * f + onda, yy + 4f * s, 9f * s, p)
        }
        // Brilho roxo nos cachos
        p.color = Color.argb(120, 192, 132, 252)
        for (i in 0 until comprimento) {
            val yy = cabecaY - 18f * s + i * 15f * s
            c.drawCircle(cabecaX - 20f * s * f, yy, 4f * s, p)
        }
    }

    private fun desenharFranja(c: Canvas, cabecaX: Float, cabecaY: Float, f: Float, s: Float, def: LutadorDef) {
        p.color = def.cabelo
        for (i in -2..2) {
            c.drawCircle(cabecaX + i * 9f * s + 3f * s * f, cabecaY - 16f * s + abs(i) * 2.5f * s, 9.5f * s, p)
        }
    }

    // ---------------- toque ----------------

    override fun onTouchEvent(event: MotionEvent): Boolean {
        val escala = min(width / VW, height / VH)
        val ox = (width - VW * escala) / 2f
        val oy = (height - VH * escala) / 2f
        fun converter(px: Float, py: Float): Pair<Float, Float> =
            Pair((px - ox) / escala, (py - oy) / escala)

        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN, MotionEvent.ACTION_POINTER_DOWN -> {
                tempoSemToque = 0f // qualquer toque acorda o arcade
                val idx = event.actionIndex
                val (vx, vy) = converter(event.getX(idx), event.getY(idx))
                val overlay = listOf("vsPular", "pvpMenuPerda",
                    "denovo", "menu", "trocarTimes",
                    "voltarComandos", "continuar", "comandos",
                    "reiniciar", "opcoesPausa", "sair")
                    .firstOrNull { chave ->
                        botoes[chave]?.contains(vx, vy) == true
                    }
                var nome = if (overlay != null) {
                    overlay
                } else if (tela == Tela.LUTA && !pausado && pontoNoDirecional(vx, vy)) {
                    "direcional"
                } else {
                    botoes.entries.firstOrNull {
                        it.key != "direcional" && it.value.contains(vx, vy)
                    }?.key
                }
                // Toque na borda estendida (celular mais largo
                // que 16:9) tambem vale nas telas de fluxo
                if (nome == null) nome = when (tela) {
                    Tela.SPLASH, Tela.INTRO -> "pularIntro"
                    Tela.ATTRACT -> "attractToque"
                    Tela.TITULO -> "comecar"
                    Tela.ENDING -> "endingContinuar"
                    Tela.PONTUACOES ->
                        if (pontuacoesAutomatica)
                            "pontuacoesToque" else null
                    else -> null
                }
                if (nome != null) {
                    val id = event.getPointerId(idx)
                    ponteiros[id] = nome
                    if (nome == "direcional") atualizarDirecional(id, vx, vy)
                    apertar(nome)
                }
            }
            MotionEvent.ACTION_MOVE -> {
                for (i in 0 until event.pointerCount) {
                    val id = event.getPointerId(i)
                    if (ponteiros[id] == "direcional") {
                        val (vx, vy) = converter(event.getX(i), event.getY(i))
                        atualizarDirecional(id, vx, vy)
                    }
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_POINTER_UP, MotionEvent.ACTION_CANCEL -> {
                val idx = event.actionIndex
                val id = event.getPointerId(idx)
                val nome = ponteiros.remove(id)
                if (nome == "direcional") soltarDirecional(id)
                else if (nome != null) apertados.remove(nome)
                if (event.actionMasked == MotionEvent.ACTION_CANCEL) {
                    ponteiros.clear(); apertados.clear(); direcoesPorPonteiro.clear()
                }
            }
        }
        return true
    }

    /** Tipo do botao de acao com a direcao segurada agora.
     *  Prioridade do especial: cima (unico) > baixo (forte) >
     *  frente (7) > tras (8) > especial normal. Frente = direcao
     *  do oponente (virado). */
    private fun tipoAcaoAtual(nome: String,
            l: Lutador = j1): Int {
        // Frente/tras em relacao ao OPONENTE (0.27.0, igual a
        // defesa): no cross-up o comando nao inverte
        val outro = if (l === j1) j2 else j1
        val frente = if (outro.x >= l.x) 1 else -1
        return when (nome) {
            "soco" -> 1
            "chute" -> 2
            "taunt" -> 4
            else -> when {
                apertados.contains("cima") -> 6
                apertados.contains("baixo") -> 5
                (frente == 1 && apertados.contains("dir")) ||
                    (frente == -1 && apertados.contains("esq")) -> 7
                (frente == 1 && apertados.contains("esq")) ||
                    (frente == -1 && apertados.contains("dir")) -> 8
                else -> 3
            }
        }
    }

    /** Executa o botao de acao do jogador (direto ou vindo do
     *  buffer, com o tipo resolvido na hora do toque). */
    private fun executarAcao(nome: String, forcado: Boolean = false,
                             tipoEspecial: Int = 0) {
        val tipo = if (tipoEspecial > 0) tipoEspecial
            else tipoAcaoAtual(nome)
        atacar(j1, tipo, forcado)
    }

    /** Prepara a selecao do modo/formato atual: times vazios,
     *  cursores coerentes e Arcade com pontos zerados. */
    private fun prepararSelecao() {
        chefeAtivo = false
        selFase = 0
        equipeJogador.clear(); equipeSkinsJogador.clear()
        equipeCpu.clear(); equipeSkinsCpu.clear()
        idxEquipeJogador = 0; idxEquipeCpu = 0
        equipeVencedora = -1
        selCpu = outroLutador(selJogador)
        if (modo == Modo.ARCADE) {
            pontuacaoArcade = 0
            pontuacaoRegistrada = false
            recordeNovoIdx = -1
            arcadeEtapa = 0
            arcadeTimesCpu = emptyList()
        }
        sincronizarSelecao()
        tela = Tela.SELECAO
    }

    private fun apertar(nome: String) {
        when (tela) {
            Tela.SPLASH -> if (tempoTela > 0.25f) {
                somMenu("confirmar")
                irPara(Tela.INTRO)
            }
            Tela.INTRO -> if (tempoTela > 0.25f) {
                somMenu("confirmar")
                irPara(Tela.TITULO)
            }
            Tela.ATTRACT -> {
                somMenu("confirmar")
                sairAttract(Tela.TITULO)
            }
            Tela.ENDING -> if (tempoTela > 0.8f) {
                somMenu("confirmar")
                abrirPontuacoes(
                    comEntrada = !pontuacaoRegistrada &&
                        pontuacaoQualifica(pontuacaoArcade),
                    automatica = false, destino = Tela.MENU)
            }
            Tela.PONTUACOES -> {
                when {
                    pontuacoesAutomatica -> {
                        somMenu("confirmar")
                        irPara(Tela.TITULO)
                    }
                    nome.startsWith("iniCima") -> {
                        val i = nome.removePrefix("iniCima").toInt()
                        inicialSlot = i
                        iniciaisIdx[i] = (iniciaisIdx[i] + 1) %
                            letrasIniciais.length
                        somMenu("mover")
                    }
                    nome.startsWith("iniBaixo") -> {
                        val i = nome.removePrefix("iniBaixo").toInt()
                        inicialSlot = i
                        iniciaisIdx[i] = (iniciaisIdx[i] - 1 +
                            letrasIniciais.length) %
                            letrasIniciais.length
                        somMenu("mover")
                    }
                    nome.startsWith("iniSlot") -> {
                        inicialSlot =
                            nome.removePrefix("iniSlot").toInt()
                        somMenu("mover")
                    }
                    nome == "confirmarRecorde" -> confirmarRecorde()
                    nome == "pularRecorde" -> {
                        entradaRecordePendente = false
                        pontuacaoRegistrada = true
                        somMenu("voltar")
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        irPara(pontuacoesDestino)
                    }
                }
            }
            Tela.TITULO -> {
                somMenu("confirmar")
                irPara(Tela.MENU)
            }
            Tela.MENU -> {
                if (nome.startsWith("menu")) {
                    somMenu("confirmar")
                    when (nome) {
                        "menu0" -> {
                            formatoParaArcade = true
                            tela = Tela.FORMATO
                        }
                        "menu1" -> {
                            formatoParaArcade = false
                            tela = Tela.FORMATO
                        }
                        "menu2" -> {
                            modo = Modo.TREINO
                            prepararSelecao()
                        }
                        "menu3" -> abrirPontuacoes(
                            comEntrada = false,
                            automatica = false, destino = Tela.MENU)
                        "menu4" -> {
                            opcoesDeLuta = false
                            tela = Tela.OPCOES
                        }
                        "menu5" -> tela = Tela.CREDITOS
                    }
                }
            }
            Tela.FORMATO -> {
                when {
                    nome.startsWith("formato") -> {
                        formatoN = nome.removePrefix("formato")
                            .toIntOrNull()?.coerceIn(1, 3) ?: 1
                        somMenu("confirmar")
                        when {
                            formatoParaArcade -> {
                                modo = Modo.ARCADE
                                prepararSelecao()
                            }
                            vsContraJogador -> {
                                modo = Modo.PVP
                                pvpEtapa = 0
                                tela = Tela.PVP
                            }
                            else -> {
                                modo = Modo.VERSUS
                                prepararSelecao()
                            }
                        }
                    }
                    nome == "vsTipo" || nome == "vsTipoEsq" ||
                        nome == "vsTipoDir" -> {
                        vsContraJogador = !vsContraJogador
                        somMenu("mover")
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        tela = Tela.MENU
                    }
                }
            }
            Tela.PVP -> {
                somMenu(if (nome == "pvpVoltar" ||
                    nome == "pvpCancelar") "voltar"
                    else "confirmar")
                when (nome) {
                    "pvpLocal" -> {
                        pvpLocal = true; pvpBluetooth = false
                        pvpEtapa = 1
                    }
                    "pvpBluetooth" -> {
                        pvpLocal = true; pvpBluetooth = true
                        pvpEtapa = 1
                    }
                    "pvpOnline" -> {
                        pvpLocal = false; pvpBluetooth = false
                        pvpEtapa = 1
                    }
                    "pvpCriar" -> pvpIniciarFluxo(pvpLocal,
                        host = true, bluetooth = pvpBluetooth)
                    "pvpEntrar" -> {
                        if (pvpLocal) {
                            pvpIniciarFluxo(local = true,
                                host = false,
                                bluetooth = pvpBluetooth)
                        } else {
                            val activity = context as? MainActivity
                            if (activity == null) {
                                pvpEtapa = 2
                                pvpStatus = "Não consegui abrir a " +
                                    "caixa pra digitar o IP."
                            } else {
                                activity.pedirIpAmigo { ip ->
                                    pvpEntrarOnline(ip)
                                }
                            }
                        }
                    }
                    "pvpVoltar" -> {
                        if (pvpEtapa == 1) pvpEtapa = 0
                        else tela = Tela.FORMATO
                    }
                    // Cancelar volta ao menu e encerra a conexao
                    "pvpCancelar" -> pvpVoltarMenu(avisar = true)
                }
            }
            Tela.SELECAO -> {
                if (ehPvp() && pvpConexaoPerdida) {
                    if (nome == "pvpMenuPerda")
                        pvpVoltarMenu(avisar = false)
                    return
                }
                if (roletaAtiva) {
                    // Durante o giro so o voltar responde (cancela)
                    if (nome == "voltar") {
                        somMenu("voltar")
                        roletaAtiva = false
                        if (ehPvp()) pvpVoltarMenu(avisar = true)
                        else if (modo == Modo.TREINO)
                            tela = Tela.MENU
                        else tela = Tela.FORMATO
                    }
                    return
                }
                when {
                    nome == "desfazerEquipe" -> {
                        val time = timeEmMontagem()
                        val skins = skinsEmMontagem()
                        if (time.isNotEmpty()) {
                            val removido = time.removeAt(
                                time.size - 1)
                            skins.removeAt(skins.size - 1)
                            if (escolhendoCpu()) selCpu = removido
                            else selJogador = removido
                            if (ehPvp()) {
                                pvpProntoEu = false
                                pvpEnviarSelecao()
                            }
                            sincronizarSelecao()
                            somMenu("voltar")
                        } else if (escolhendoCpu()) {
                            // CPU vazia: volta a montar seu time
                            selFase = 0
                            somMenu("voltar")
                        }
                    }
                    nome == "trocarCpu" -> {
                        do { selCpu = (selCpu + 1) % LUTADORES.size } while (selCpu == selJogador)
                        somMenu("mover")
                    }
                    nome == "aleatorio" -> {
                        if (ehPvp()) pvpProntoEu = false
                        roletaAtiva = true
                        roletaT = 1.0f
                        roletaPassoT = 0f
                        somMenu("confirmar")
                    }
                    nome.startsWith("lutador") -> {
                        val indice = nome.removePrefix("lutador").toInt()
                        if (ehEliminacao() &&
                            indice in timeEmMontagem()) {
                            // Ja esta nesse time: nao repete
                            // (entre times o espelho vale no VS)
                            somMenu("erro")
                            return
                        }
                        if (escolhendoCpu()) selCpu = indice
                        else selJogador = indice
                        sincronizarSelecao()
                        if (ehPvp()) {
                            // Trocar de lutador desfaz o PRONTO e
                            // o amigo ve a nova escolha na hora
                            pvpProntoEu = false
                            pvpEnviarSelecao()
                        }
                        somMenu("mover")
                    }
                    nome == "lutar" -> {
                        if (modo == Modo.TREINO) {
                            somMenu("confirmar")
                            comecarPartida(comVs = true)
                            return
                        }
                        // Confirma o cursor no time em montagem,
                        // na ordem, com a skin atual dele
                        val time = timeEmMontagem()
                        val skins = skinsEmMontagem()
                        val cursor = if (escolhendoCpu()) selCpu
                            else selJogador
                        if (time.size < formatoN) {
                            if (cursor in time) {
                                somMenu("erro"); return
                            }
                            time.add(cursor)
                            skins.add(skinEscolhida[cursor])
                            somMenu("confirmar")
                            if (ehPvp()) {
                                pvpProntoEu = false
                                pvpEnviarSelecao()
                            }
                            if (time.size < formatoN) {
                                val proximo = LUTADORES.indices
                                    .first { it !in time }
                                if (escolhendoCpu())
                                    selCpu = proximo
                                else selJogador = proximo
                                sincronizarSelecao()
                                return
                            }
                            // Time cheio: VS CPU passa a montar
                            // o time da CPU; Arcade monta a
                            // escada e comeca; PvP espera PRONTO
                            when {
                                modo == Modo.VERSUS &&
                                    selFase == 0 -> {
                                    selFase = 1
                                    selCpu = LUTADORES.indices
                                        .first()
                                    return
                                }
                                modo == Modo.ARCADE -> {
                                    montarEscadaArcade()
                                    selJogador =
                                        equipeJogador[0]
                                    comecarPartida(comVs = true)
                                }
                                modo == Modo.VERSUS ->
                                    comecarPartida(comVs = true)
                                else -> { } // PvP: aperta PRONTO
                            }
                            return
                        }
                        if (ehPvp()) {
                            // PRONTO! (tocar de novo desfaz); a
                            // luta comeca quando os dois estiverem
                            // prontos e o host mandar comecar
                            pvpProntoEu = !pvpProntoEu
                            pvpEnviarSelecao()
                            somMenu(if (pvpProntoEu)
                                "confirmar" else "voltar")
                        }
                    }
                    nome == "voltar" -> {
                        somMenu("voltar")
                        if (ehPvp()) pvpVoltarMenu(avisar = true)
                        else if (modo == Modo.TREINO)
                            tela = Tela.MENU
                        else tela = Tela.FORMATO
                    }
                }
            }
            Tela.CREDITOS -> { if (nome == "voltar") { somMenu("voltar"); tela = Tela.MENU } }
            Tela.OPCOES -> {
                when (nome) {
                    "opcao0" -> if (!(opcoesDeLuta &&
                            modo == Modo.TREINO))
                        tempoRound = when (tempoRound) {
                            30 -> 60; 60 -> 99
                            99 -> TEMPO_INFINITO; else -> 30 }
                    "opcao1" -> dificuldade = (dificuldade + 1) % 3
                    "opcao2" -> somLigado = !somLigado
                    "opcao3" -> { musicaLigada = !musicaLigada; if (musicaLigada) iniciarMusica() else pararMusica() }
                    "opcao4" -> cenarioOpcao = (cenarioOpcao + 1) % 4
                    "opcao5" -> hitboxTreino = !hitboxTreino
                    "opcao6" -> bonecoTreino = (bonecoTreino + 1) % 3
                    "voltar" -> tela = if (opcoesDeLuta) Tela.LUTA else Tela.MENU
                }
                salvarOpcoes() // 0.30.8: fica salvo no aparelho
                somMenu(if (nome == "voltar") "voltar" else "mover")
            }
            Tela.LUTA -> {
                if (ehPvp() && pvpConexaoPerdida) {
                    if (nome == "pvpMenuPerda")
                        pvpVoltarMenu(avisar = false)
                    return
                }
                if (pausado) {
                    somMenu(if (nome == "sair" ||
                        nome == "voltarComandos") "voltar"
                        else "confirmar")
                    when (nome) {
                        "comandos" -> mostrandoComandos = true
                        "voltarComandos" -> mostrandoComandos = false
                        "continuar" -> {
                            pausado = false; mostrandoComandos = false
                            if (ehPvp()) pvpEnviar("PAUSA 0")
                        }
                        "reiniciar" -> if (!ehPvp()) {
                            pausado = false; comecarPartida()
                        }
                        "opcoesPausa" -> if (!ehPvp()) {
                            opcoesDeLuta = true; tela = Tela.OPCOES
                        }
                        "sair" -> {
                            if (ehPvp()) pvpVoltarMenu(avisar = true)
                            else {
                                pausado = false
                                mostrandoComandos = false
                                tela = Tela.MENU
                            }
                        }
                    }
                    return
                }
                if (ehPvp() && pvpPausaAmigo) {
                    if (nome == "sair") pvpVoltarMenu(avisar = true)
                    return
                }
                when (nome) {
                    "vsPular" -> if (fase == 4 && !ehConvidadoPvp())
                        faseT = min(faseT, 0.01f)
                    "pausa" -> {
                        somMenu("confirmar")
                        pausado = true
                        if (ehPvp()) pvpEnviar("PAUSA 1")
                    }
                    "denovo" -> {
                        if (ehPvp()) {
                            // Revanche so com os dois apertando
                            pvpDenovoEu = !pvpDenovoEu
                            pvpEnviar("DENOVO " +
                                if (pvpDenovoEu) "1" else "0")
                            if (pvpHost && pvpDenovoEu &&
                                pvpDenovoAmigo && fase == 3) {
                                pvpEnviarStart()
                                comecarPartida()
                            }
                            somMenu("confirmar")
                            return
                        }
                        if (campeao) {
                            // Venceu o chefao: final do personagem
                            somMenu("confirmar")
                            iniciarEnding()
                            return
                        }
                        val avancou = modo == Modo.ARCADE &&
                            equipeVencedora == 0 && !campeao
                        if (avancou) arcadeEtapa++
                        somMenu("confirmar")
                        comecarPartida(comVs = avancou)
                    }
                    "trocarTimes" -> {
                        somMenu("voltar")
                        if (ehPvp()) pvpVoltarMenu(avisar = true)
                        else prepararSelecao()
                    }
                    "menu" -> {
                        somMenu("voltar")
                        if (ehPvp()) pvpVoltarMenu(avisar = true)
                        else if (modo == Modo.ARCADE &&
                            !pontuacaoRegistrada &&
                            pontuacaoQualifica(pontuacaoArcade)) {
                            // Saiu do Arcade com recorde: pede
                            // as iniciais antes de voltar
                            abrirPontuacoes(comEntrada = true,
                                automatica = false,
                                destino = Tela.MENU)
                        } else tela = Tela.MENU
                    }
                    "soco", "chute", "especial", "taunt" -> {
                        if (ehConvidadoPvp()) {
                            // Manda na hora, com frente/tras/
                            // baixo/cima ja resolvidos pelo meu
                            // lutador (j2); o host aplica quando
                            // couber, com buffer curto
                            if (fase == 1) {
                                // Sem bip local: o som do golpe
                                // vem da transicao do snapshot
                                // (pvpSonsDoSnapshot), sem dobrar
                                pvpEnviar("ACT " +
                                    tipoAcaoAtual(nome, j2))
                            }
                            return
                        }
                        // Buffer de comando (0.9.25): se esta no meio
                        // de golpe, hitstun, blockstun ou pouso,
                        // guarda o toque (com a direcao do momento)
                        // por 0,25s e executa assim que liberar ou
                        // na janela de cancelamento, sem perder toque
                        val tipo = tipoAcaoAtual(nome)
                        val cancela = podeCancelar(j1, tipo)
                        if (fase == 1 && j1.ocupado() && !cancela) {
                            bufferNome = nome; bufferTipo = tipo
                            bufferT = 8f / 60f // buffer unico 8f (0.22.0)
                        } else executarAcao(nome, forcado = cancela,
                            tipoEspecial = tipo)
                    }
                    "direcional" -> { /* direcoes ja estao em apertados */ }
                    else -> apertados.add(nome)
                }
            }
        }
    }
}
