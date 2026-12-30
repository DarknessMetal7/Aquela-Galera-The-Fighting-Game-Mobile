# Triplo28 — Sombra (2026-12-29)

Local, sem subir ainda (subir só depois de fechar tudo, em bloco). Não pronto,
não igual ao vídeo, folha gerada da referência aprovada não é desenho à mão
literal, sem aprovação do Guigo das levas novas. Jhonatan fora do jogável.
Jogo segue em 84%, faltam 16% (triplo28: 7 de 11 fechados — Darkness,
Batuta, Nuscas, Alex, Piu, Mushi e Sombra).

## Método

Mesmo método das rodadas anteriores, derivados zerados (blend total 0):
4 folhas chroma verde 1600×800 grade 3×2 da referência D do Sombra
(`opcoes/desenho-novo-sombra/opcao-d-sombra-quadro-a-quadro.png`, olhos
vermelhos) + contato triplo27, conferidas uma a uma, nenhuma descartada.
Folhas em `opcoes/sombra-triplo28-2026-12-29/folhas/`.

24 poses novas `so28_<tema>_prep/volta`, temas: entrada, idle, andar,
correr, pular, dash_frente, dash_tras, esquiva, rolamento, agachar,
apanhar, cair. Canvas 520, pés na base, fator 1.1818f.
Sombra 624→648 poses novas.

Visual conferido: capuz/manto roxo rasgado, rosto vazio preto, olhos
vermelhos, garras abertas, nada escrito do que copiou.
Ressalvas declaradas: braços definidos/pele visível em algumas, voltas
lendo guarda, esquiva_prep com punho fechado, rolamento sem bola
(engatinhando), cair diagonal, ativas em slot sem `hit=`.

Contato das aplicadas (não é captura do jogo):
`mobile/capturas-reais/triplo28-sombra-2026-12-29/contato-sombra-so28-aplicadas.png`.

## Aplicação nas três versões

Referência repetida sem `hit=` substituída, ticks/hitbox/dano intactos,
cópia de estilos sem duplicar (lê a pasta do copiado).

- **Mobile 0.578.0 (code 641)**: 24 PNGs em
  `assets/sprites/sombra/skin1/so28_*.png`; clips próprios esgotaram
  repetida/s2 livre, vizinhos declarados em `trocas-clips.json`
  (ANDAR_FIM, ANDAR_TRAS, APANHAR_AEREO, DASH_TRAS próprio nas 2 de
  dash_tras, REC_AEREA, MAX, POUSO_ANDAR); `fatorPoseSo2820261229`
  1.1818f na cadeia após `fatorPoseMu2820261229`; preload só sombra
  (`POSES_PRELOAD_TRIPLO28_SOMBRA`).
  Zips: 132 partes / 12.163 sprites / Sombra 1.126 (sem parte nova);
  workflow atualizado.
- **3DS 0.553.0**: atlas extra novo `extra_sombra21`, frames 5330–5353,
  tokens `FR_XS21_00..23`, dono 6, só par solo/seleção com fallback
  equivalente. Vizinhos declarados: as 24 no `CLIP_SUPER_SEQ_TICK_Q`
  (cena/cair_ko/treva esgotaram quadros livres).
  `gfx.zip`: 7.227 entradas / 78.238.205 bytes, sha256 `0953af4d1fd3…`.
- **R36S 2.441.0**: `POSE_XSO28_*` com PNG próprio em
  `gamedata/sprites/sombra/skin1`, só-Sombra `ch=11`. Vizinho declarado:
  as 24 no `CLIP_VITORIA_JHONATAN` (derrota/guarda genéricos esgotaram,
  Jhonatan fora do jogável).
  NPOSE 4710→4734, TEX_MAX 5321→5345, BASE_B 4639→4663.

## Gate host

- `testar_triplo28_sombra.py`: FALHAS 0 (24 poses 1x sem hit balanceado,
  versões, fator/preload, zips 132/12.163, atlas/cadeias, R36S, blend
  total 0).
- Idempotência: remapear/empacotar/atlas rodados de novo sem duplicar.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK (log `r36s-teste.log`;
  corrigido no caminho: cadeias dono/atlas/índice do atlas, que a
  adaptação tinha igualado).
- Mobile sem Java/Gradle local — compilação não conferida no host.
- Host não é aparelho: falta CI verde e teste real depois de fechar tudo.

## Arquivos

`aplicar_triplo28_sombra.py`, `remapear_clips_sombra.py`,
`empacotar_zips_sombra.py`, `gerar_atlas_extra_sombra21.py`,
`testar_triplo28_sombra.py`, `manifesto-assets.json`, `trocas-clips.json`,
`manifesto-3ds.json`, `manifesto-r36s.json`, `r36s-teste.log`.
