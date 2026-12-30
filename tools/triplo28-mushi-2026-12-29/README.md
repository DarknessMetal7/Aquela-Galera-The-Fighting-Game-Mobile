# Triplo28 — Mushi (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 6 de 11 fechados — Darkness,
Batuta, Nuscas, Alex, Piu e Mushi).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma magenta 1600×800 grade 3×2 da referência E do Mushi
(`opcoes/desenho-novo-mushi/opcao-e-mushi-quadro-a-quadro.png`) + contato
triplo27, conferidas uma a uma, nenhuma descartada. Folhas em
`opcoes/mushi-triplo28-2026-12-29/folhas/`.

24 poses novas `mu28_<tema>_prep/volta`, temas: entrada, idle, andar,
correr, pular, dash_frente, dash_tras, esquiva, rolamento, agachar,
apanhar, cair. Canvas 520, pés na base, fator 1.1818f.
Mushi 648→672 poses novas.

Visual conferido: camiseta vermelha, cargo cinza-escuro, tênis azul, sem
avental/raio azul.
Ressalvas declaradas: braços definidos em algumas, voltas lendo guarda,
rolamento sem bola (engatinhando), cair diagonal/horizontal, ativas em
slot sem `hit=`.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-mushi-2026-12-29/contato-mushi-mu28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
Sombra sem duplicar (lê a pasta do copiado).

- **Mobile 0.577.0 (code 640)**: 24 PNGs em
  `assets/sprites/mushi/skin1/mu28_*.png`; vizinhos declarados: entrada e
  andar prep/volta e cair_prep no `CLIP_VITORIA_MUSHI`, cair_volta no
  `CLIP_DERROTA_MUSHI` (clips próprios sem repetida livre), demais nos
  clips próprios; `fatorPoseMu2820261229` 1.1818f na cadeia após
  `fatorPoseP2820261229`; preload só mushi
  (`POSES_PRELOAD_TRIPLO28_MUSHI`).
  Zips: 132 partes / 12.139 sprites / Mushi 1.158 (sem parte nova);
  workflow atualizado.
- **3DS 0.552.0**: atlas extra novo `extra_mushi19`, frames 5306–5329,
  tokens `FR_XMU19_00..23`, dono 4, só par solo/seleção com fallback
  equivalente. Vizinho declarado: agachar prep/volta no
  `CLIP_MUSHI_IDLE_TICK_Q` (AGACHAR esgotado).
  `gfx.zip`: 7.202 entradas / 77.899.826 bytes, sha256 `0cec0b68eb16…`.
- **R36S 2.440.0**: `POSE_XMU28_*` com PNG próprio em
  `gamedata/sprites/mushi/skin1`, só-Mushi `ch=4/9`, todas nos clips
  próprios (cair em canvas-base baixo 181×171 declarado).
  NPOSE 4686→4710, TEX_MAX 5297→5321, BASE_B 4615→4639, espelho
  Mushi 563→587 (máximo segue 611).

## Gate host

- `testar_triplo28.py`: FALHAS 0 (24 poses 1x sem hit balanceado, versões,
  fator/preload, zips 132/12.139, atlas/cadeias, R36S, blend total 0).
- Idempotência: remapear/empacotar/atlas rodados de novo sem duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`;
  corrigidos no caminho: pino do dash do Mushi e conta do espelho
  563→587, que derrubaram o primeiro teste com 2 falhas).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_mushi19.py`, `testar_triplo28.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.
