# Triplo23 Jão — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `j23_*` do Jão Sequela, preparação e volta
de chute_forte, chute_aereo, soco_aereo, andar_tras,
corrida_inicio_parado, sair_guarda_agachado, descer_defesa,
subir_defesa, impacto_guarda, impacto_guarda_agachado,
apanhar_aereo e bloquear_agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo22, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Rosto magro/alongado, barba curta
rala + cavanhaque, brinco, gorro xadrez preto/branco,
camiseta branca geek, jeans azul, magro braços finos,
proporção igual aos demais. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.534.0/code597: canvas 520, pés na base, cada pose
  substituindo slot sem `hit=` do clip próprio (8 slots blend
  `j2_b_*` + 16 referência repetida onde o blend do clip
  esgotou; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Jão **21→13/942**; Jão **528→552 poses
  novas**; joao 826→850 sprites; zips 121 partes/11.107 (sem
  parte nova); fatorPoseJ23 1.1818f; preload só joao; Sombra
  sem duplicar.
- 3DS 0.509.0: 24/24 em atlas novo `extra_jao16`
  (rgba5551, frames 4274–4297, tokens FR_XJ16_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 6127 entradas/67.789.540 bytes,
  sha256 `723c655b18ba…`. Vizinho declarado
  CLIP_JAO_CAIR_KO_TICK_Q em todas (clip próprio/genérico
  esgotou; correr e apanh_ar próprios esgotaram no caminho),
  no manifesto-3ds.json.
- R36S 2.397.0: 24/24 `POSE_XJ23_*` com PNG próprio em
  joao-sequela (NPOSE 3654→3678, TEX_MAX 4145→4169,
  BASE_B 3583→3607, pose só-Jão ch=6), token trocado nos
  clips próprios/vizinhos declarados (vitória própria na
  maioria — taunt próprio esgotou, restando só corrida
  prep nele —, tonto próprio nos impactos/apanhar),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; aéreos no
ar; apanhar_aereo diagonal/horizontal; bloquear agachado
curvado; canvas-base estreito no R36S em várias (204×440) e
baixo em impacto_guarda_volta/apanhar_aereo_volta (259×400);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante 13/942; total dos 11: 223.
Corrigidos no caminho: escala da folha4 refeita pela pose
diagonal (bloquear volta agachado inflava a folha), token
R36S sem a primeira letra (prefixo herdado do Gil) renomeado
e script corrigido.

## Testes host (não é aparelho)
Frente (`testar_triplo23_jao.py`, FALHAS 0, inclui blend
13 e total 223 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo23-jao-2026-12-29/`. Host não é
aparelho.

Está em 79%, faltam 21% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
PV triplo23 no mesmo método, um por vez; vereditos dele,
voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
