# Triplo28 — Batuta (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 2 de 11 fechados — Darkness e Batuta).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma verde 1600×800 grade 3×2 da referência D do Batuta
(`opcoes/desenho-novo-batuta/opcao-d-batuta-quadro-a-quadro.png`) + contato
triplo27, conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/batuta-triplo28-2026-12-29/folhas/`.

24 poses novas `bt28_<tema>_prep/volta`, temas: entrada, idle, andar, correr,
pular, dash_frente, dash_tras, esquiva, rolamento, agachar, apanhar, cair.
Canvas 520, pés na base, fator 1.1818f. Batuta 672→696 poses novas.

Visual conferido: barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo. Ressalvas declaradas: braços definidos em
algumas, voltas lendo guarda, dash_frente_prep lê soco, rolamento sem bola
completa, cair diagonal/ajoelhado.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-batuta-2026-12-29/contato-batuta-bt28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
Sombra sem duplicar (lê a pasta do copiado).

- **Mobile 0.573.0 (code 636)**: 24 PNGs em
  `assets/sprites/rodolpho/skin1/bt28_*.png`; 16 nos clips próprios;
  vizinhos declarados: entrada prep/volta, esquiva prep/volta e rolamento
  prep/volta em `CLIP_DERROTA_BATUTA`, agachar prep/volta em
  `CLIP_ANDAR_BATUTA` (clips próprios sem repetida livre).
  `fatorPoseBt2820261229` 1.1818f na cadeia após `fatorPoseDk2820261229`;
  preload só rodolpho (`POSES_PRELOAD_TRIPLO28_BATUTA`).
  Zips: 130 partes / 12.043 sprites / Batuta 1.203 (última parte existente
  `sprites-rodolpho-parte12.zip`, sem parte nova); workflow atualizado.
- **3DS 0.548.0**: atlas extra novo `extra_batuta21`, frames 5210–5233,
  tokens `FR_XB21_00..23`, dono 1, só par solo/seleção com fallback
  equivalente. Clips próprios, exceto vizinhos declarados: andar prep/volta
  em `CLIP_BATUTA_ENTRADA_TICK_Q` (andar esgotado) e rolamento_volta em
  `CLIP_BATUTA_ESQUIVA_TICK_Q` (rolamento só tinha 1 quadro livre).
  `gfx.zip`: 7.102 entradas / 76.970.891 bytes, sha256 `55f66586d102…`.
- **R36S 2.436.0**: `POSE_XB28_*` com PNG próprio em
  `gamedata/sprites/rodolpho/skin1`, só-Batuta `ch=1`, clips próprios nos
  12 temas. NPOSE 4590→4614, TEX_MAX 5177→5201, BASE_B 4519→4543, espelho
  Batuta 563→587 (máximo segue 587). Pino do teste "quadros Batuta"
  atualizado: `CLIP_DASH_FRENTE_BATUTA[4]` agora
  `POSE_XB28_DASH_FRENTE_VOLTA` (antes `POSE_DASH2_C`).

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x sem hit balanceado, versões,
  fator/preload, zips 130/12.043, atlas/cadeias, R36S, blend total 0).
- Idempotência: aplicar/remapear/empacotar/atlas rodados de novo sem
  duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de comentário/stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_batuta21.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.
