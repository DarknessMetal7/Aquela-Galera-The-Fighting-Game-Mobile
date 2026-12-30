# Triplo28 — Alex (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 4 de 11 fechados — Darkness, Batuta,
Nuscas e Alex).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma magenta 1600×800 grade 3×2 da referência D do Alex
(`opcoes/desenho-novo-alex/opcao-d-alex-quadro-a-quadro.png`) + contato
triplo27, conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/alex-triplo28-2026-12-29/folhas/`.

24 poses novas `a28_<tema>_prep/volta`, temas: entrada, idle, andar, correr,
pular, dash_frente, dash_tras, esquiva, rolamento, agachar, apanhar, cair.
Canvas 520, pés na base, fator 1.1818f. Alex 648→672 poses novas.

Visual conferido: careca, bandana azul royal, camiseta preta, cargo azul
royal, munhequeiras pretas, não musculoso.
Ressalvas declaradas: braços definidos em algumas, sorriso largo, voltas
lendo guarda, pular_prep no ar encolhido, esquiva_prep lê agachar,
rolamento sem bola completa, cair diagonal, ativas em slot sem `hit=`.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-alex-2026-12-29/contato-alex-a28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
Sombra sem duplicar (lê a pasta do copiado).

- **Mobile 0.575.0 (code 638)**: 24 PNGs em
  `assets/sprites/alex/skin1/a28_*.png`, todas nos clips próprios;
  `fatorPoseA2820261229` 1.1818f na cadeia após `fatorPoseN2820261229`;
  preload só alex (`POSES_PRELOAD_TRIPLO28_ALEX`).
  Zips: 131 partes / 12.091 sprites / Alex 1.188 (sem parte nova);
  workflow atualizado.
- **3DS 0.550.0**: atlas extra novo `extra_alex21`, frames 5258–5281,
  tokens `FR_XA21_00..23`, dono 5, só par solo/seleção com fallback
  equivalente. Vizinhos declarados: pular prep/volta no
  `CLIP_ALEX_CORRER_TICK_Q` (PULAR esgotado) e dash_frente_volta no
  `CLIP_ALEX_DASH_TRAS_TICK_Q` (DASH_FRENTE com 1 livre).
  `gfx.zip`: 7.152 entradas / 77.428.806 bytes, sha256 `315396989317…`.
- **R36S 2.438.0**: `POSE_XA28_*` com PNG próprio em
  `gamedata/sprites/alex/skin1`, só-Alex `ch=5/9`. Vizinhos declarados:
  dash_frente prep/volta e dash_tras_volta no `CLIP_CORRER_ALEX`
  (DASH_FRENTE esgotado, DASH_TRAS com 1 livre).
  NPOSE 4638→4662, TEX_MAX 5249→5273, BASE_B 4567→4591, espelho
  Alex 587→611 (máximo segue 611).

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x sem hit balanceado, versões,
  fator/preload, zips 131/12.091, atlas/cadeias, R36S, blend total 0).
- Idempotência: aplicar/remapear/empacotar/atlas rodados de novo sem
  duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`;
  corrigido no caminho:
  loop de cache 4206→4230, pois o espelho máximo segue 611 e o teto sobe
  só 24).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_alex21.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.
