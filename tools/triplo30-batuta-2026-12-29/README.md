# Triplo30 Batuta — 2026-12-29 (local, sem subir)

Frente: Batuta segundo da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/batuta-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `bt30_<tema>_prep` e
`bt30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Batuta: 720→744 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-batuta-2026-12-29/contato-batuta-bt30-aplicadas.png`.

Visual conferido: barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
dash_tras_prep com linhas de velocidade, rolamento sem bola completa,
cair diagonal/ajoelhado, ativas em slot sem `hit=`. Folhas geradas da
referência aprovada NÃO são desenho à mão literal, NÃO são iguais ao vídeo
e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.595.0/code658**: as 24 nos vizinhos declarados
  `CLIP_TONTO_BATUTA` (11), `CLIP_APANHAR_AEREO_BATUTA` (6),
  `CLIP_ANDAR_INICIO_BATUTA` (3), `CLIP_BLOQUEAR_AGACHADO_BATUTA` (3) e
  `CLIP_CORRIDA_INICIO_PARADO_BATUTA` (1), clips próprios sem referência
  repetida livre (detalhe em `trocas-clips.json`). Preload só rodolpho,
  Sombra sem duplicar. Nova parte `sprites-rodolpho-parte13.zip`;
  total 136 partes / 12.571 sprites, Batuta 1.251 PNGs;
  workflow atualizado nesses números.
- **3DS 0.570.0**: atlas novo `extra_batuta23`, frames 5738–5761, tokens
  `FR_XB23_00..23`, dono 1, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: andar/correr em `CLIP_BATUTA_ENTRADA_TICK_Q` e
  rolamento em `CLIP_BATUTA_ESQUIVA_TICK_Q` (clips próprios esgotados);
  demais nos clips próprios.
  `gfx.zip`: 7.652 entradas / 82.335.538 bytes, sha256 começando
  `bd8e72375fb7`. Corrigido no caminho: declaração do atlas duplicou a do
  `extraDarkness23` e o `check_syntax.sh` pegou — corrigida para
  `extraBatuta23` no script e no `main.c`.
- **R36S 2.458.0**: `POSE_XB30_*` com PNG próprio em rodolpho, NPOSE
  5118→5142, TEX_MAX 5753→5777, BASE_B 5047→5071, só-Batuta `ch=1`,
  espelho Batuta 611→635. Clips próprios declarados no manifesto.

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  136/12.571/Batuta 1.251, 3DS 0.570.0/`extra_batuta23`/dono 1/cadeias
  `frame<5738?0:1`, `frame<5738?extraDarkness23:extraBatuta23`,
  `frame<5738?frame-5714:frame-5738`, R36S 2.458.0/NPOSE 5142/TEX_MAX
  5777/`POSE_XB30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.571/1.251).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_batuta23.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (2 de 11 no triplo30). Próximo: Nuscas, um por vez.
