# Triplo30 Mushi — 2026-12-29 (local, sem subir)

Frente: Mushi sexto da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência E aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/mushi-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `mu30_<tema>_prep` e
`mu30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Mushi: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-mushi-2026-12-29/contato-mushi-mu30-aplicadas.png`.

Visual conferido: camiseta vermelha, cargo cinza-escuro, tênis azul, sem
avental/raio azul.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
rolamento sem bola (engatinhando), cair diagonal, agachar palmas abertas,
ativas em slot sem `hit=`. Folhas geradas da referência aprovada NÃO são
desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.599.0/code662**: correr/pular/dash_tras/rolamento/apanhar nos
  clips próprios (10); as outras 14 nos vizinhos declarados
  `CLIP_DERROTA_MUSHI` (entrada, 2), `CLIP_SAIR_GUARDA_MUSHI`
  (idle/andar/dash_frente_prep, 5), `CLIP_ROLAMENTO_MUSHI`
  (dash_frente_volta/esquiva, 3), `CLIP_APANHAR_MUSHI` (agachar/cair_prep, 3)
  e `CLIP_PULAR_MUSHI` (cair_volta, 1), clips próprios sem referência
  repetida livre (detalhe em `trocas-clips.json`). Preload só mushi, Sombra
  sem duplicar. Sem parte nova; total 136 partes / 12.667 sprites, Mushi
  1.206 PNGs; workflow atualizado nesses números.
- **3DS 0.574.0**: atlas novo `extra_mushi21`, frames 5834–5857, tokens
  `FR_XMU21_00..23`, dono 4, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: dash_tras_volta em `CLIP_MUSHI_ENTRADA_TICK_Q` e
  agachar em `CLIP_MUSHI_ESQUIVA_TICK_Q` (clips próprios esgotados,
  conferido); demais nos clips próprios.
  `gfx.zip`: 7.752 entradas / 83.261.381 bytes, sha256 começando
  `3b6ad0bfc075`.
- **R36S 2.462.0**: `POSE_XMU30_*` com PNG próprio em mushi, NPOSE
  5214→5238, TEX_MAX 5873→5897, BASE_B 5143→5167, só-Mushi `ch=4/9`,
  espelho Mushi 611→635 (máximo segue 659). Idle no vizinho declarado
  `CLIP_ENTRADA_MUSHI` (IDLE esgotado); demais nos clips próprios.
  Canvas-base do agachar_volta 170×204 e do cair_volta 181×171 declarados.
  Corrigidos no caminho: regex do BASE_B da adaptação (5119→5143).

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  136/12.667/Mushi 1.206, 3DS 0.574.0/`extra_mushi21`/dono 4/cadeias
  `frame<5834?3:4`, `frame<5834?extraPiu22:extraMushi21`,
  `frame<5834?frame-5810:frame-5834`, R36S 2.462.0/NPOSE 5238/TEX_MAX
  5897/`POSE_XMU30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.667/1.206).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: log em `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_mushi21.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (6 de 11 no triplo30). Próximo: Sombra, um por vez.
Jhonatan fora.
