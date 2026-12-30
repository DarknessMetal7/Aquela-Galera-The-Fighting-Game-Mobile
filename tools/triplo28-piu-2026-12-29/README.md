# Triplo28 — Piu (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 5 de 11 fechados — Darkness, Batuta,
Nuscas, Alex e Piu).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma magenta 1600×800 grade 3×2 da referência C do Piu
(`opcoes/desenho-novo-piu/opcao-c-piu-quadro-a-quadro.png`) + contato
triplo27, conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/piu-triplo28-2026-12-29/folhas/`.

24 poses novas `p28_<tema>_prep/volta`, temas: entrada, idle, andar, correr,
pular, dash_frente, dash_tras, esquiva, rolamento, agachar, apanhar, cair.
Canvas 520, pés na base, fator 1.1818f. Piu 648→672 poses novas.

Visual conferido: boné azul-branco pra trás, azul detalhado, cordão dourado
reto centrado, magro, sem pato/microfone/notas.
Ressalvas declaradas: braços definidos em algumas, cordão nem sempre reto,
voltas lendo guarda, pular_prep agachado, dash_tras_prep lê frente,
rolamento sem bola completa, cair diagonal, ativas em slot sem `hit=`.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-piu-2026-12-29/contato-piu-p28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
Sombra sem duplicar (lê a pasta do copiado).

- **Mobile 0.576.0 (code 639)**: 24 PNGs em
  `assets/sprites/piu/skin1/p28_*.png`; vizinhos declarados: apanhar
  prep/volta no `CLIP_ENTRADA_PIU` (clip próprio sem repetida livre), demais
  nos clips próprios; `fatorPoseP2820261229` 1.1818f na cadeia após
  `fatorPoseA2820261229`; preload só piu (`POSES_PRELOAD_TRIPLO28_PIU`).
  Zips: 132 partes / 12.115 sprites / Piu 1.159 (nova `sprites-piu-parte12.zip`);
  workflow atualizado.
- **3DS 0.551.0**: atlas extra novo `extra_piu20`, frames 5282–5305,
  tokens `FR_XP20_00..23`, dono 3, só par solo/seleção com fallback
  equivalente. Vizinhos declarados: dash_tras prep/volta no
  `CLIP_PIU_CORRER_TICK_Q` (DASH_TRAS esgotado) e agachar prep/volta no
  `CLIP_PIU_ESQUIVA_TICK_Q` (AGACHAR esgotado).
  `gfx.zip`: 7.177 entradas / 77.662.976 bytes, sha256 `07e5e5ce08ca…`.
- **R36S 2.439.0**: `POSE_XP28_*` com PNG próprio em
  `gamedata/sprites/piu/skin1`, só-Piu `ch=3/9`, todas nos clips próprios.
  NPOSE 4662→4686, TEX_MAX 5273→5297, BASE_B 4591→4615, espelho
  Piu 563→587 (máximo segue 611).

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x sem hit balanceado, versões,
  fator/preload, zips 132/12.115, atlas/cadeias, R36S, blend total 0).
- Idempotência: aplicar/remapear/empacotar/atlas rodados de novo sem
  duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`;
  corrigidos no caminho: pinos TEX_MAX/texTotal/NCHAR que ficaram no valor
  anterior — 101 falhas — e pino do dash do Piu que apontava pro quadro
  substituído).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_piu20.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.
