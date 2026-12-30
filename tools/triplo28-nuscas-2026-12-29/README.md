# Triplo28 — Nuscas (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 3 de 11 fechados — Darkness, Batuta
e Nuscas).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma magenta 1600×800 grade 3×2 da referência D do Nuscas
(`opcoes/desenho-novo-nuscas/opcao-d-nuscas-quadro-a-quadro.png`) + contato
triplo27, conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/nuscas-triplo28-2026-12-29/folhas/`.

24 poses novas `n28_<tema>_prep/volta`, temas: entrada, idle, andar, correr,
pular, dash_frente, dash_tras, esquiva, rolamento, agachar, apanhar, cair.
Canvas 520, pés na base, fator 1.1818f. Nuscas 648→672 poses novas.

Visual conferido: cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem casaco/touca/computador.
Ressalvas declaradas: braços definidos em algumas, voltas lendo guarda,
dash_tras_prep diagonal, rolamento sem bola completa, cair diagonal/ajoelhado.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-nuscas-2026-12-29/contato-nuscas-n28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
Sombra sem duplicar (lê a pasta do copiado).

- **Mobile 0.574.0 (code 637)**: 24 PNGs em
  `assets/sprites/nuscas/skin1/n28_*.png`; 20 nos clips próprios;
  vizinhos declarados: esquiva prep/volta em `CLIP_ENTRADA_NUSCAS`/
  `CLIP_TAUNT_NUSCAS` e rolamento prep/volta em `CLIP_TAUNT_NUSCAS`/
  `CLIP_VITORIA_NUSCAS` (clips próprios sem repetida livre).
  `fatorPoseN2820261229` 1.1818f na cadeia após `fatorPoseBt2820261229`;
  preload só nuscas (`POSES_PRELOAD_TRIPLO28_NUSCAS`).
  Zips: 131 partes / 12.067 sprites / Nuscas 1.182 (nova parte
  `sprites-nuscas-parte13.zip`); workflow atualizado.
- **3DS 0.549.0**: atlas extra novo `extra_nuscas20`, frames 5234–5257,
  tokens `FR_XN20_00..23`, dono 2, só par solo/seleção com fallback
  equivalente. Clips próprios nos 12 temas, sem vizinho.
  `gfx.zip`: 7.127 entradas / 77.182.508 bytes, sha256 `6dda266ff4c3…`.
- **R36S 2.437.0**: `POSE_XN28_*` com PNG próprio em
  `gamedata/sprites/nuscas/skin1`, só-Nuscas `ch=2/9`, clips próprios nos
  12 temas. NPOSE 4614→4638, TEX_MAX 5201→5249, BASE_B 4543→4567, espelho
  Nuscas 587→611 (novo máximo 611).

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x sem hit balanceado, versões,
  fator/preload, zips 131/12.067, atlas/cadeias, R36S, blend total 0).
- Idempotência: aplicar/remapear/empacotar/atlas rodados de novo sem
  duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`; corrigidos no caminho pino do dash frente Nuscas e loop de cache que enche o teto 5249).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_nuscas20.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.
