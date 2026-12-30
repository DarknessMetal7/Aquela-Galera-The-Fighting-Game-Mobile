# Triplo17 Gil — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `gl17_*` do Gil Kurtinho, preparação e volta
de ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo16, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Cabelão castanho
ondulado até os ombros, bigode/cavanhaque/barba curta,
tatuagens, camiseta cinza-escuro, corrente prateada, cargo
preta, magro, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**.

## Aplicação
- Mobile 0.467.0/code530: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (ver trocas-clips.json — agarrão/
  empurrão e voltas de especial/super/recuo/aéreo/tonto no
  TONTO/CAIR porque os clips próprios esgotaram),
  ticks/hitboxes/dano intactos. Blend Gil **162→138/942**;
  Gil **384→408 poses novas**; gil 682→706 sprites;
  zips 103 partes/9.499 (sem parte nova); fatorPoseGl17
  1.1818f na cadeia após Rf17; preload só gil; Sombra sem
  duplicar.
- 3DS 0.442.0: 24/24 em atlas novo `extra_gil9`
  (rgba5551, frames 2666–2689, tokens FR_XG9_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4452 entradas/51.837.530 bytes,
  sha256 `24c9e4248e5a…`. Cena de história (ombrada),
  clips próprios tick (especial/super/MAX/empurrão/recuo/
  aéreo/vitória/andar/tonto/esquiva) e vizinho declarado
  agarrão no CLIP_GIL_CORRER_TICK_Q porque a cena de
  história esgotou, no manifesto-3ds.json.
- R36S 2.330.0: 24/24 `POSE_XGL17_*` com PNG próprio em
  gil-marvila (NPOSE 2046→2070, TEX_MAX 2393→2417 pior
  par 2070+347, BASE_B 1975→1999, pose só-Gil ch=9),
  token trocado em clip próprio (vitória, tonto, taunt),
  genéricos DARK e vizinhos declarados (empurrão no
  CLIP_BLOQUEAR_DARK porque o CD genérico esgotou;
  esquiva no CLIP_BLOQUEAR_BAIXO_DARK porque o assenta
  esquiva esgotou), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; agarrão_prep palmas abertas;
especial/super/MAX aura roxa grande; empurrão_prep braço
extra aparente; vitória_prep braço definido; tonto mão na
testa; esquiva_prep lê agachar; voltas leem guarda;
canvas-base baixo no R36S em empurrão_prep (171×244),
aéreo_prep (320×300), tonto (257×400/232×440) e
esquiva_prep (170×204); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 138/942.

## Testes host (não é aparelho)
Frente (`testar_triplo17_gil.py`, FALHAS 0, inclui blend
138 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-gil-2026-12-28/`. Host não é
aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Jão/PV triplo17 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; subida em bloco só quando ele mandar.
