# Triplo20 Jão — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `j20_*` do Jão Sequela, preparação e volta
de max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo19, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.501.0/code564: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (bloquear no cair, agachar no
  andar_tras/vitória, virar_volta na vitória; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend Jão
  **82→58/942**; Jão **456→480 poses novas**; joao 754→778
  sprites; zips 111 partes/10.315 (sem parte nova);
  fatorPoseJ20 1.1818f; preload só joao; Sombra sem duplicar.
- 3DS 0.476.0: 24/24 em atlas novo `extra_jao13`
  (rgba5551, frames 3482–3505, tokens FR_XJ13_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5302 entradas/60.031.823 bytes,
  sha256 `478eeebffd2f…`. Clips próprios (bloquear agachado,
  levantar, virar/pouso na esquiva própria) e vizinhos
  declarados onde o próprio/genérico esgotou (max/andar na
  entrada genérica, bloquear/descer/subir no idle genérico,
  agachar/sair no apanh_agach genérico, rec_aerea no
  apanh_ar genérico), no manifesto-3ds.json.
- R36S 2.364.0: 24/24 `POSE_XJ20_*` com PNG próprio em
  joao-sequela (NPOSE 2862→2886, TEX_MAX 3281→3305,
  BASE_B 2791→2815, pose só-Jão ch=6), token trocado nos
  vizinhos declarados (max/andar/bloquear/virar/subir/pouso
  no taunt próprio — andar fora do ciclo de andar —,
  bloquear agachado/sair no apanhar_baixo, agachar/rec_aerea/
  descer no tonto próprio, levantar na vitória própria),
  canvas/âncora da pose-base. Corrigido no caminho: token
  POSE_XGL20_* truncado do prefixo do Gil renomeado para
  POSE_XJ20_* no fonte e no manifesto.

## Ressalvas
Braços definidos em algumas; max com aura roxa grande nos
pés; voltas leem guarda; rec_aerea_prep horizontal de
costas; levantar_prep mão no chão; canvas-base baixo no
R36S em bloquear agachado_prep/sair_volta (170×204),
bloquear agachado_volta/sair_prep (327×360) e
agachar/rec_aerea/descer (257–259×400); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante 58/942; total dos 11: 797.

## Testes host (não é aparelho)
Frente (`testar_triplo20_jao.py`, FALHAS 0, inclui blend 58
e total 797 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-jao-2026-12-28/`. Host não é
aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
PV triplo20 no mesmo método, um por vez; vereditos dele,
voz gravada, aparelho real e zerar conferindo; só depois
subir tudo em bloco com conferência verde.
