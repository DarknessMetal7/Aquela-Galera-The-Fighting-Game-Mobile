# Triplo27 PV — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `pv27_*` do PV Pvoi: prep/volta de
soco, chute, especial, rasteira, soco_baixo, forte, recuo,
super, empurrao_cd, soco_aereo, chute_aereo e frente,
4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo25, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Magro
não musculoso, braços finos, degradê, bigode fino, cavanhaque
curto, tatuagens, corrente dourada, camiseta bege, calça
verde escura, botas pretas. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13); nada subido. **Rodada triplo27 fechada
nos 11.**

## Aplicação
- Mobile 0.571.0/code634: canvas 520, pés na base, 24 poses
  substituindo **referência repetida sem `hit=`** nos clips
  próprios de cada golpe (ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend PV **0/942 derivados
  zerados**; **total dos 11: 0**; PV **600→624 poses
  novas**; pv 898→922 sprites; zips 129 partes/11.995
  (sem parte nova, pv27 na parte8); fatorPosePv27 1.1818f;
  preload só pv; Sombra sem duplicar. Folha3 reescalada
  pela referência em pé (recuo_volta), porque a pose larga
  do empurrão inflava a folha.
- 3DS 0.546.0: 24/24 em atlas novo `extra_pv18`
  (rgba5551, frames 5162–5185, tokens FR_XPV18_00..23, dono
  11), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 7052 entradas/76.429.422 bytes,
  sha256 `fef9f0cd15f7…`. Vizinhos declarados onde os clips
  de golpe próprios esgotaram quadro livre sem hit e os
  vizinhos PV também: CLIP_PV_ESQUIVA_TICK_Q (5),
  CLIP_PV_ROLAMENTO_TICK_Q (2), CLIP_PV_CAIR_TICK_Q (6),
  CLIP_PV_CAIR_KO_TICK_Q (1), CLIP_PV_APANH_AGACH_TICK_Q (1)
  e CLIP_JHONATAN_CAIR_KO_TICK_Q (9), no manifesto-3ds.json
  (Jhonatan fora do jogável).
- R36S 2.434.0: 24/24 `POSE_XPV27_*` com PNG próprio em
  paulo-vitor-pv (NPOSE 4542→4566, TEX_MAX 5129→5153,
  BASE_B 4471→4495, pose só-PV ch=10), token trocado no
  vizinho declarado CLIP_VITORIA_JHONATAN (24) — tonto/taunt
  do Jhonatan e clips do PV esgotaram quadros livres;
  Jhonatan fora do jogável —, canvas/âncora da pose-base
  (204–287×440). Corrigido no caminho: loop de cache do
  teste 4134→4158 (teto 5153), que derrubou o primeiro
  `make teste`.

## Ressalvas
Braços definidos em algumas; voltas leem guarda;
especial/super com aura grande; empurrao_cd_volta palmas pra
frente lê ativo; soco_aereo_volta/chute_aereo_volta leem
ativo; aéreos no ar; ativas em slot sem `hit=` (completam
prep/volta, não o impacto). Blend PV 0/942; **total dos
11: 0** (Darkness/Batuta 672 poses novas cada,
Nuscas/Alex/Piu/Mushi/Rafael 648, Sombra/Gil/Jão/PV 624).

## Testes host (não é aparelho)
Frente (`testar_triplo27_pv.py`, FALHAS 0, inclui blend
0 e total 0 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados
sem mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK** (log em `r36s-teste.log`). Mobile sem
Java/Gradle local; contato das aplicadas (não é captura do
jogo) em `capturas-reais/triplo27-pv-2026-12-29/`.
Host não é aparelho.

Está em 83%, faltam 17% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Próximas levas um por vez; vereditos dele, voz gravada,
foto do Jhonatan, aparelho real e zerar conferindo; subir
tudo em bloco só depois de fechar tudo.
