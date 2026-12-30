# Triplo17 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j17_*` do Jão Sequela, preparação e volta
de ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
magenta 1600×800 3×2 da direção aprovada 2026-12-24
+ contato triplo16, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Rosto magro/
alongado, barba curta rala + cavanhaque, brinco, gorro
xadrez preto/branco, camiseta branca geek, jeans azul,
magro braços finos, proporção igual aos demais sem
desproporção. Folhas geradas da direção aprovada, **não é
desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.468.0/code531: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (ver trocas-clips.json — agarrão,
  voltas de especial/super/recuo e empurrão no TONTO;
  aéreo_volta e tonto no CAIR, porque os clips próprios
  esgotaram), ticks/hitboxes/dano intactos. Blend Jão
  **154→130/942** (total dos 11: 1.486); Jão **384→408
  poses novas**; joao 682→706 sprites; zips 103
  partes/9.523 (sem parte nova); fatorPoseJ17 1.1818f na
  cadeia após Gl17; preload só joao; Sombra sem duplicar.
- 3DS 0.443.0: 24/24 em atlas novo `extra_jao10`
  (rgba5551, frames 2690–2713, tokens FR_XJ10_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4477 entradas/52.055.198 bytes,
  sha256 `53f0a39bea3f…`. Cena de história (ombrada),
  clips próprios tick (especial/super/MAX/empurrão/recuo/
  aéreo/vitória/andar/tonto/esquiva) e vizinhos declarados
  agarrão e recuo_volta no CLIP_JAO_CORRER_TICK_Q porque a
  cena de história e o dash trás tick esgotaram, no
  manifesto-3ds.json.
- R36S 2.331.0: 24/24 `POSE_XJ17_*` com PNG próprio em
  joao-sequela (NPOSE 2070→2094, TEX_MAX 2417→2441 pior
  par 2094+347, BASE_B 1999→2023, pose só-Jão ch=6),
  token trocado em clip próprio (vitória, tonto, taunt),
  genéricos DARK e vizinhos declarados (ombrada e empurrão
  no CLIP_BLOQUEAR_DARK porque o CD genérico esgotou;
  esquiva no CLIP_BLOQUEAR_BAIXO_DARK porque o assenta
  esquiva esgotou), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; agarrão_prep palmas abertas;
recuo_prep lê queda para trás; aéreo_prep lê soco ativo;
vitória_prep palma aberta; tonto mão na testa;
esquiva_prep lê agachar; voltas leem guarda;
canvas-base baixo no R36S em ombrada_prep/empurrão_volta
(171×244), aéreo_prep (320×300), tonto (257×400/232×440)
e esquiva_prep (170×204); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto).
Blend restante 130/942.

## Testes host (não é aparelho)
Frente (`testar_triplo17_jao.py`, FALHAS 0, inclui blend
130 contado), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo17-jao-2026-12-28/`. Host não é
aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
PV triplo17 no mesmo método (fecha a rodada nos 11);
vereditos dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; subida em bloco só quando ele mandar.
