# Triplo27 Piu — 2026-12-29 (local, sem subir, sem CI)

24 poses novas `p27_*` (prep/volta de rodado_curto, chute_rodado, vitoria,
derrota, bloquear, agachar, apanhar, esquiva, soco_esforcado, tonto,
rolamento, cair), 4 folhas chroma magenta 3x2 geradas da referencia C
aprovada e conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/piu-triplo27-2026-12-29/folhas/`; contato das aplicadas (nao e
captura do jogo) em `capturas-reais/triplo27-piu-2026-12-29/`.
Folha gerada da referencia nao e desenho a mao literal nem igual ao video,
sem aprovacao do Guigo das poses novas.

Ressalvas: braços definidos em algumas; voltas leem guarda; derrota
ajoelhado; tonto maos na cabeca com espirais; rolamento sem bola; cair
diagonal; cordao dourado nem sempre reto. Ativas em slot sem hit=.

- Mobile 0.565.0/code628: 24 trocas em clip proprio substituindo referencia
  repetida sem hit=, ticks/hitbox/dano intactos; fatorPoseP27 1.1818f na
  cadeia apos A27; preload triplo27 so no ramo Piu; Sombra sem duplicar;
  zips 126 partes/11851 sprites, Piu 1135 PNGs, sem parte nova.
- 3DS 0.540.0: atlas novo extra_piu19, frames 5018-5041, dono 3, so par
  solo/selecao com fallback equivalente, sem apagar nada; gfx.zip 6902
  entradas/75027233 bytes sha256 b850120a99ba. Vizinhos declarados:
  rodado_curto/chute_rodado/agachar/soco_esforcado no IDLE e bloquear no
  APANHAR (clips proprios sem quadro livre); demais em clip proprio.
- R36S 2.428.0: 24/24 POSE_XP27_* com PNG proprio, NPOSE 4422, TEX_MAX
  5009, BASE_B 4351, espelho Piu 539->563. Vizinhos: rodado_curto/
  chute_rodado no CLIP_VITORIA_PIU (chute sem quadro livre); agachar_prep
  movida de AGACHAR_DESCER q0 para AGACHADO q3 apos o make teste pegar o
  pino POSE_AGACH do quadro 0; token duplicado POSE_XN27_CAIR_VOLTA no enum
  (herdado da rodada Alex) corrigido para POSE_XA27_CAIR_VOLTA.

Piu 624->648 poses novas, blend 0/942 (derivados zerados), total dos 11 = 0.
Gate host: testar_triplo27.py FALHAS 0; idempotencia remapear/empacotar/
atlas OK; 3DS check_syntax.sh OK; R36S make teste TESTE HEADLESS OK
(r36s-teste.log). Host nao e aparelho; Mobile sem Java/Gradle local.
Jhonatan fora. Proximo: Mushi triplo27, um por vez. Subir so depois de
fechar tudo, em bloco.
