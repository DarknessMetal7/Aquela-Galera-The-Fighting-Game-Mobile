# Triplo16 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j16_*` do Jão Sequela, preparação e volta
de entrada, taunt, idle, correr, pular, agachar, dash
frente/trás, virar, pouso, freada e guarda baixa, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo15, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Rosto magro/
alongado, barba curta rala + cavanhaque, brinco, gorro
xadrez preto/branco, camiseta branca geek, jeans azul,
magro braços finos, proporção igual aos demais sem
desproporção. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.457.0/code520: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Jão **178→154/942** (total dos 11:
  1.726); Jão **360→384 poses novas**; joao 658→682 sprites;
  zips 99 partes/9.259 (sem parte nova); fatorPoseJ16
  1.1818f na cadeia após Gl16; preload só joao; Sombra sem
  duplicar. Vizinhos declarados em trocas-clips.json
  (idle/dash frente/freada/pouso_volta/virar/dash_tras_volta
  esgotados: sair guarda, corrida, andar fim, pouso andar,
  virar agachado, andar trás).
- 3DS 0.432.0: 24/24 em atlas novo `extra_jao9`
  (rgba5551, frames 2426–2449, tokens FR_XJ9_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4202 entradas/49.256.748 bytes,
  sha256 `4d30d0bdb21d…`. Clips próprios (correr, dash trás,
  bloquear agachado) e cena de história do Jão declarada
  onde os genéricos esgotaram (entrada/taunt/idle/pular/
  agachar/dash frente/virar/pouso/freada), no
  manifesto-3ds.json.
- R36S 2.320.0: 24/24 `POSE_XJ16_*` com PNG próprio em
  joao-sequela (NPOSE 1806→1830, TEX_MAX 2129→2153 pior
  par 1830+323, BASE_B 1735→1759, pose só-Jão ch=6),
  token trocado em clip próprio (taunt), genéricos DARK e
  vizinhos declarados (pular_volta no CLIP_CAIR_AR_DARK,
  correr_volta/dash_frente_volta/dash_tras_volta/
  freada_volta no CLIP_IDLE_DARK e virar no
  CLIP_VIRAR_AGACHADO_DARK, porque PULO_DARK/
  DASH_FRENTE_DARK/ASSENTA_DASHBACK/VIRAR_DARK/FREIO_DARK
  esgotaram e o quadro CORRER2 do CORRER quebrava o ciclo
  de correr), canvas/âncora da pose-base. Pino tBloqB
  mantido em 15 (bloquear agachado base repetida).

## Ressalvas
Braços definidos em algumas; taunt palma aberta; idle
prep/volta parecidas; dash_tras_prep lê queda para trás;
virar_prep de costas; freada_prep lê queda para trás com
cabeça alta; bloquear agachado punhos no rosto; voltas
leem guarda; canvas-base baixo no R36S em pular_volta
(281×78, achatado), agachar/virar/bloquear_agachado_prep
(170×204) e pouso (320×300); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 154/942.

## Testes host (não é aparelho)
Frente (`testar_triplo16_jao.py`, FALHAS 0, inclui blend
154 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (corrigidos no caminho:
correr_volta fora do CORRER pelo ciclo de correr, no
vizinho IDLE declarado, e pino tBloqB mantido). Mobile
sem Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo16-jao-2026-12-28/`. Host não é
aparelho.

Está em 72%, faltam 28%. Nada subido, sem CI. Jhonatan fora.

## Próximo
PV triplo16 no mesmo método (fecha a rodada nos 11);
vereditos dele, voz gravada, foto do Jhonatan, aparelho real
e zerar conferindo; subida em bloco só quando ele mandar.
