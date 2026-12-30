# Triplo28 Darkness — 2026-12-29 (local, sem subir)

Frente: Darkness primeiro da rodada triplo28, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo27, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/darkness-triplo28-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashtras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash frente, dash trás, esquiva,
rolamento, agachar, apanhar e cair — `dk28_<tema>_prep_garras` e
`dk28_<tema>_volta_garras`, canvas 520, pés na base, fator 1.1818f.
Darkness: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo28-darkness-2026-12-29/contato-darkness-dk28-aplicadas.png`.

Visual conferido: magrinho, braços finos, cabelão cacheado roxo solto,
bigode/cavanhaque, lápis nos olhos, roupa preta/casaco longo, mãos sempre
em garra, sem punho e sem projétil.
Ressalvas declaradas: braços definidos em algumas poses, casaco grande,
voltas lendo guarda, entrada_volta de braços cruzados, cair_volta no
chão/ajoelhado, rolamento sem bola completa. Folhas geradas da referência
aprovada NÃO são desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm
aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.572.0/code635**: entrada prep/volta caiu no vizinho declarado
  `CLIP_DERROTA_DARKNESS` (clip próprio sem referência repetida livre); as
  outras 22 substituíram referência repetida sem `hit=` nos clips próprios.
  Preload só guigo, Sombra sem duplicar. Nova parte
  `sprites-guigo-parte18.zip`; total 130 partes / 12.019 sprites, guigo
  1.186 PNGs; workflow atualizado nesses números.
- **3DS 0.547.0**: atlas novo `extra_darkness21`, frames 5186–5209, tokens
  `FR_XD21_00..23`, dono 0, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: primeiras 12 poses em `CLIP_TELEPORTE_TICK_Q`,
  últimas 12 em `CLIP_PASSO_TICK_Q`. `gfx.zip`: 7.077 entradas /
  76.753.485 bytes, sha256 começando `69d13c0e5623`.
- **R36S 2.435.0**: `POSE_XD28_*` com PNG próprio em guigo, NPOSE
  4566→4590, TEX_MAX 5153→5177, BASE_B 4495→4519, só-Darkness `ch=0`.
  Todas as 24 entraram no vizinho declarado `CLIP_VITORIA_JHONATAN`
  (clips do Darkness/genéricos esgotados); Jhonatan continua fora do
  jogável. Canvas-base R36S principalmente 199×440, 204×440 e 287×440.

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  130/12.019/guigo 1.186, 3DS 0.547.0/`extra_darkness21`/dono 0/cadeias
  `frame<5186?11:0`, `frame<5186?extraPv18:extraDarkness21`,
  `frame<5186?frame-5162:frame-5186`, R36S 2.435.0/NPOSE 4590/TEX_MAX
  5177/`POSE_XD28_`, blend total 0).
- Idempotência conferida: aplicar/remapear/empacotar/atlas rodados de novo
  sem duplicar (atlas 3DS/R36S "já aplicado", empacotamento 130/12.019/1.186).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de comentário aninhado e stubs).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Host não é aparelho: falta CI, aparelho real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_darkness21.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
