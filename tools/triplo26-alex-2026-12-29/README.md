# Triplo26 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a26_*` do Alex: prep/volta de entrada, taunt,
MAX, andar, correr, pular, apanhar, esquiva, vitória,
impacto_guarda_agachado, soco_preciso, chute_aereo,
empurrao_cd, sumico_costas, avanco_rapido, sumico_curto,
corte_costas, dash_frente, dash_tras, freada e pre_pulo,
4 folhas chroma magenta 1600×800 3×2 da opção D + contato
triplo25, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Careca, bandana azul royal,
camiseta preta, cargo azul royal, munhequeiras pretas, não
musculoso. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em bloco
só depois de fechar tudo (autorizado 2026-12-28 20:13);
nada subido.

## Aplicação
- Mobile 0.559.0/code622: canvas 520, pés na base, 1 pose
  substituindo o **último slot blend `a_b_*` sem `hit=`**
  (impacto_guarda_agachado_prep no clip próprio) + 23
  referência repetida sem `hit=` onde o blend esgotou
  (empurrao_cd_prep e pre_pulo_prep no vizinho ENTRADA
  declarado; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Alex **1→0/942 derivados zerados**;
  total dos 11 **5→4** (resta Rafael 4); Alex **600→624
  poses novas**; alex 1116→1140 sprites; zips 126
  partes/11.707 (sem parte nova); fatorPoseA26 1.1818f;
  preload só alex; Sombra sem duplicar.
- 3DS 0.534.0: 24/24 em atlas novo `extra_alex19`
  (rgba5551, frames 4874–4897, tokens FR_XA19_00..23,
  dono 5), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6752 entradas/73.698.056 bytes,
  sha256 `7691f22d0e3a…`. Vizinhos declarados onde o clip
  próprio esgotou quadro livre sem hit: soco_preciso e
  empurrao_cd no IDLE (SOCO/BLOQ_TROCA esgotaram),
  chute_aereo no PULAR (CHUTE esgotou), avanco_rapido no
  DASH_FRENTE (AVANCO esgotou); demais nos clips próprios
  (ver manifesto-3ds.json).
- R36S 2.422.0: 24/24 `POSE_XA26_*` com PNG próprio em
  alex (NPOSE 4254→4278, TEX_MAX 4817→4841, BASE_B
  4183→4207, pose só-Alex ch=5/9), token trocado nos
  clips próprios/vizinhos declarados (avanco_rapido e
  dash_frente no CORRER, pois DASH_FRENTE esgotou; ver
  manifesto-r36s.json), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; taunt_prep
palma aberta; voltas leem guarda; chute_aereo_prep no ar;
canvas-base baixo no R36S em impacto_guarda_agachado
(170×204), esquiva (240×260) e pular/pre_pulo (287×380),
estreito em várias (199–304×440); ativas em slot sem
`hit=` (completam prep/volta, não o impacto). Blend
restante Alex 0/942; total dos 11: 4.

## Testes host (não é aparelho)
Frente (`testar_triplo26.py`, FALHAS 0, inclui blend 0 e
total 4 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (corrigidos no caminho: loop de cache do
teste 3870→3894 pro teto exato 4841 e pino do espelho
Alex 539→563). Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo26-alex-2026-12-29/`.
Host não é aparelho.

Está em 82%, faltam 18% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Rafael (4 derivados) no mesmo método; vereditos dele, voz
gravada, aparelho real e zerar conferindo; subir tudo em
bloco só depois de fechar tudo.
