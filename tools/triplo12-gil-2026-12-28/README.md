# Triplo12 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl12_*` do Gil Kurtinho, preparação e volta
dos golpes (soco, soco baixo, soco aéreo, chute, chute aéreo,
rasteira, empurrão CD, especial, forte, frente, recuo, super),
4 folhas chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo11, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Cabelão
castanho ondulado até os ombros, bigode/cavanhaque/barba curta,
tatuagens, camiseta cinza-escuro, corrente prateada, cargo
preta, magro, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**.

## Aplicação
- Mobile 0.412.0/code475: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Gil **282→258/942**; Gil **264→288
  poses novas**; gil 562→586 sprites; zips 87 partes/8.179;
  fatorPoseGl1220261228 1.1818f; preload só gil; Sombra sem
  duplicar. Vizinhos declarados: soco prep/volta no FORTE e
  soco_aereo prep/volta no PULAR (clips do golpe sem blend
  livre).
- 3DS 0.387.0: 24/24 em atlas novo `extra_gil4` (rgba5551,
  frames 1346–1369, tokens FR_XG4_00..23, dono 10), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3077 entradas/38070574 bytes, sha256
  `f70c4620a4cc…`. Clips genéricos/vizinhos declarados no
  manifesto-3ds.json (especial/super no CLIP_SUPER_TICK_Q e
  frente no CLIP_GIL_CORRER_TICK_Q — MAX/dash frente
  esgotados).
- R36S 2.275.0: 24/24 `POSE_XGL12_*` com PNG próprio em
  gil-marvila (NPOSE 726→750, TEX_MAX 953→977 pior par
  750+227, BASE_B 655→679, pose só-Gil ch=9), token trocado
  em clip genérico/vizinho declarado (soco no VIRAR_GUARDA,
  soco_baixo_prep no GUARDA_ENTRADA_BAIXA, soco_baixo_volta/
  rasteira_volta no AGACHAR_SUBIR, soco_aereo no
  APANHAR_AEREO, chute_prep no VIRAR_CORRER, chute_volta no
  VIRAR, chute_aereo no CAIR_AR, rasteira_prep no
  VIRAR_AGACHADO, empurrão no GUARDA_SAIDA, especial no
  TONTO_GIL, forte no TAUNT_GIL, frente no ROLAMENTO, recuo
  no DASH_TRAS, super no VITORIA_GIL — genéricos esgotados),
  canvas/âncora da pose-base. Extras fora dos zips de
  sprites, igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; empurrão_prep de palmas abertas
lê golpe ativo; recuo_prep lê queda; especial/super com aura
roxa grande nas mãos; voltas leem guarda; chute_aereo_volta
canvas-base baixo no R36S (281×78, pose encaixada no molde
cair); ativas em slot sem `hit=` (o quadro do golpe em si
segue o de antes — a pose nova completa a preparação/volta
do movimento, não o impacto). Blend restante 258/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_gil.py`, FALHAS 0, inclui blend 258
contado), idempotência (remapear/atlas/empacotar reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é captura
do jogo) em `capturas-reais/triplo12-gil-2026-12-28/`. Host
não é aparelho.

Nada subido, sem CI. Jhonatan fora. Próximo: Jão triplo12 no
mesmo método; vereditos dele, voz gravada, aparelho real e
zerar conferindo.
