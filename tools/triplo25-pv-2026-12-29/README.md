# Triplo25 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv25_*` do PV Pvoi, meio/saída de
corrida_inicio, pouso_agachado, freda, max,
impacto_guarda_agachado, subir, subir_defesa, andar_fim,
entrar_guarda_agachado, sair_guarda_agachado, unico
(inicio/meio/giro/saida/recupera/fim), correr,
virar_defesa, descer, andar_inicio, frente e
virar_corrida, 4 folhas chroma magenta 1600×800 3×2 da
direção aprovada 2026-12-24 + contato triplo24, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Magro não musculoso, braços finos, degradê, bigode
fino, cavanhaque curto, tatuagens, corrente dourada,
camiseta bege, calça verde escura, botas pretas. Folhas
geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.
**Rodada triplo25 fechada nos 11.**

## Aplicação
- Mobile 0.557.0/code620: canvas 520, pés na base, cada
  pose substituindo slot sem `hit=` do clip próprio (5
  slots blend `pv2_b_*` no CLIP_UNICO_PV + 19 referência
  repetida onde o blend do clip esgotou; sair_guarda_
  agachado_meio no vizinho ENTRADA declarado; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  PV **5→0/942 derivados zerados**; PV **576→600 poses
  novas**; pv 874→898 sprites; zips 126 partes/11.659
  (nova parte8); fatorPosePv25 1.1818f; preload só pv;
  Sombra sem duplicar.
- 3DS 0.532.0: 24/24 em atlas novo `extra_pv17`
  (rgba5551, frames 4826–4849, tokens FR_XPV17_00..23,
  dono 11), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 6702 entradas/73.298.733
  bytes, sha256 `801e3779088a…`. Vizinhos declarados
  CLIP_PV_CAIR_CHAO_TICK_Q (7), CLIP_PV_APANHAR_TICK_Q (6)
  e CLIP_PV_APANH_AGACH_TICK_Q (11; cair_ko/levantar
  esgotaram quadros livres), no manifesto-3ds.json.
- R36S 2.420.0: 24/24 `POSE_XPV25_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 4206→4230, TEX_MAX 4745→4769,
  BASE_B 4135→4159, pose só-PV ch=10), token trocado nos
  vizinhos declarados CLIP_TAUNT genérico (12) e
  CLIP_DERROTA genérica (12; vitória/taunt/tonto PV
  esgotados), canvas/âncora da pose-base (255–304×440 no
  taunt; 281×78 e 320×300 na derrota).

## Ressalvas
Braços definidos em algumas; voltas leem guarda; max com
aura grande rosa; freda diagonal; unico_giro lê chute
aéreo; canvas-base baixo no R36S nas poses da derrota
(281×78/320×300); ativas em slot sem `hit=` (completam
meio/saída, não o impacto). Blend restante 0/942; total
dos 11: **14** (Nuscas 9, Alex 1, Rafael 4; os outros 8
zerados). Poses novas: Darkness/Batuta 648 cada, outros
9 com 600 cada.

## Testes host (não é aparelho)
Frente (`testar_triplo25_pv.py`, FALHAS 0, inclui blend 0
e total 14 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-pv-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa
principal). Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez (Nuscas/Alex/Rafael ainda com
blend); vereditos dele, voz gravada, foto do Jhonatan,
aparelho real e zerar conferindo; só depois subir tudo em
bloco com conferência verde.
