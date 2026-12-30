# Triplo30 Nuscas — 2026-12-29 (local, sem subir)

Frente: Nuscas terceiro da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/nuscas-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `n30_<tema>_prep` e
`n30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Nuscas: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-nuscas-2026-12-29/contato-nuscas-n30-aplicadas.png`.

Visual conferido: cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem casaco/touca/computador.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
dash_tras_prep diagonal, rolamento sem bola (engatinhando), cair_volta
horizontal, ativas em slot sem `hit=`. Folhas geradas da referência aprovada
NÃO são desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm aprovação
do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.596.0/code659**: andar/correr/pular nos clips próprios (6);
  as outras 18 nos vizinhos declarados `CLIP_DERROTA_NUSCAS`
  (entrada/idle, 4), `CLIP_SAIR_GUARDA_NUSCAS` (dash frente/trás, 4),
  `CLIP_CORRER_NUSCAS` (esquiva_prep), `CLIP_CAIR_NUSCAS`
  (esquiva_volta/rolamento_prep), `CLIP_LEVANTAR_NUSCAS`
  (rolamento_volta/agachar, 3) e `CLIP_ANDAR_INICIO_NUSCAS`
  (apanhar/cair, 4), clips próprios sem referência repetida livre
  (detalhe em `trocas-clips.json`). Preload só nuscas, Sombra sem
  duplicar. Sem parte nova; total 136 partes / 12.595 sprites,
  Nuscas 1.230 PNGs; workflow atualizado nesses números.
- **3DS 0.571.0**: atlas novo `extra_nuscas22`, frames 5762–5785, tokens
  `FR_XN22_00..23`, dono 2, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: andar/correr em `CLIP_NUSCAS_ENTRADA_TICK_Q` e
  rolamento em `CLIP_NUSCAS_ESQUIVA_TICK_Q` (clips próprios sem token
  repetido livre, conferido); demais nos clips próprios.
  `gfx.zip`: 7.677 entradas / 82.557.485 bytes, sha256 começando
  `48a9e47221db`.
- **R36S 2.459.0**: `POSE_XN30_*` com PNG próprio em nuscas, NPOSE
  5142→5166, TEX_MAX 5777→5825, BASE_B 5071→5095, só-Nuscas `ch=2/9`,
  espelho Nuscas 635→659 (novo máximo). Clips próprios declarados no
  manifesto. Canvas-base do rolamento_volta/cair_volta 181×171 declarado.
  Corrigido no caminho: regex do BASE_B da adaptação (5047→5071), que
  derrubou a primeira rodada do R36S depois do 3DS aplicado.

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  136/12.595/Nuscas 1.230, 3DS 0.571.0/`extra_nuscas22`/dono 2/cadeias
  `frame<5762?1:2`, `frame<5762?extraBatuta23:extraNuscas22`,
  `frame<5762?frame-5738:frame-5762`, R36S 2.459.0/NPOSE 5166/TEX_MAX
  5825/`POSE_XN30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.595/1.230).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_nuscas22.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (3 de 11 no triplo30). Próximo: Alex, um por vez.
