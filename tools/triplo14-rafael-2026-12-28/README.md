# Triplo14 Rafael — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `rf14_*` do Rafael Magrão, preparação e volta
dos golpes bêbados (soco, soco baixo, chute, rasteira, forte,
único, especial, super, MAX, empurrão CD, aéreo, recuo),
4 folhas chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo13, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magrão,
braços finos, topo descolorido, bigode fino + faixa no
queixo, piercing, faixa vermelha na cintura, cambaleando
estilo Chin, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.433.0/code496: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Rafael **258→234/942**; Rafael
  **312→336 poses novas**; rafael 610→634 sprites; zips 92
  partes/8.683 (sem parte nova); fatorPoseRf1420261228
  1.1818f; preload só rafael; Sombra sem duplicar. Vizinhos
  declarados: soco no FRENTE (soco sem slot blend livre),
  soco_baixo_volta no FRENTE, chute no CHUTE_AEREO (chute
  sem slot livre), aéreo no REC_AEREA. Defeito irmão
  corrigido no caminho: a cadeia de fatores tinha
  fatorPoseSo13 duplicado no lugar do So14 (o fator do
  Sombra triplo14 estava definido mas fora da cadeia);
  corrigido Mu14→So14→Rf14.
- 3DS 0.408.0: 24/24 em atlas novo `extra_rafael6`
  (rgba5551, frames 1850–1873, tokens FR_XR6_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 3602 entradas/43.270.133 bytes,
  sha256 `a00e89dbc923…`. Clips genéricos/vizinhos
  declarados no manifesto-3ds.json (soco no SOCO_Q,
  soco baixo/rasteira no GARRA2, chute/forte/empurrão no
  GARRA3, único/super no SUPER_SEQ, especial/MAX no
  SUPER_TICK, aéreo no APANHAR_AEREO, recuo no DASH_TRAS;
  clips de golpe próprios do Rafael não existem no 3DS e
  os genéricos de chute/especial/MAX estavam esgotados).
- R36S 2.296.0: 24/24 `POSE_XRF14_*` com PNG próprio em
  rafael-nazario (NPOSE 1230→1254, TEX_MAX 1505→1529 pior
  par 1254+275, BASE_B 1159→1183, pose só-Rafael ch=8/9),
  token trocado em clip genérico/vizinho declarado
  (SOCO/SOCO_BAIXO/CHUTE/CHUTE_BAIXO/CD/SUPER/SUPER_SEQ/
  MAX/REC_AEREA/DASH_TRAS do Darkness), canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às
  levas anteriores.

## Ressalvas
Braços definidos em algumas; empurrão_prep palmas abertas;
aéreo_prep lê soco ativo; especial_prep com garrafa;
MAX_prep sorriso largo e aura grande nos pés; super_prep
aura nos pés; voltas leem guarda/cambaleio; canvas-base
baixo no R36S em soco_baixo_volta/rasteira (170×204) e
aéreo/recuo_prep (320×300/269×300, pose encaixada no
molde); ativas em slot sem `hit=` (o quadro do golpe em
si segue o de antes — a pose nova completa a
preparação/volta do golpe, não o impacto).
Blend restante 234/942.

## Testes host (não é aparelho)
Frente (`testar_triplo14_rafael.py`, FALHAS 0, inclui blend
234 contado), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não
é captura do jogo) em
`capturas-reais/triplo14-rafael-2026-12-28/`. Host não é
aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Gil/Jão/PV triplo14 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
