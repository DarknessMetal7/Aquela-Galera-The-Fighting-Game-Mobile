# Triplo30 Alex — 2026-12-29 (local, sem subir)

Frente: Alex quarto da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/alex-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `a30_<tema>_prep` e
`a30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Alex: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-alex-2026-12-29/contato-alex-a30-aplicadas.png`.

Visual conferido: careca, bandana azul royal, camiseta preta, cargo azul
royal, munhequeiras pretas, não musculoso.
Ressalvas declaradas: braços definidos em algumas poses, sorriso largo,
voltas lendo guarda, dash_tras_prep no ar diagonal, rolamento sem bola,
cair_prep diagonal, ativas em slot sem `hit=`. Folhas geradas da referência
aprovada NÃO são desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm
aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.597.0/code660**: andar/correr/pular/esquiva/rolamento nos
  clips próprios (10); as outras 14 nos vizinhos declarados
  `CLIP_VITORIA_ALEX` (entrada/idle_prep, 3), `CLIP_DERROTA_ALEX`
  (idle_volta/dash frente/trás/agachar/apanhar_prep, 8) e
  `CLIP_SAIR_GUARDA_ALEX` (apanhar_volta/cair, 3), clips próprios sem
  referência repetida livre (detalhe em `trocas-clips.json`). Preload só
  alex, Sombra sem duplicar. Sem parte nova; total 136 partes / 12.619
  sprites, Alex 1.236 PNGs; workflow atualizado nesses números.
- **3DS 0.572.0**: atlas novo `extra_alex23`, frames 5786–5809, tokens
  `FR_XA23_00..23`, dono 5, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: pular em `CLIP_ALEX_CORRER_TICK_Q`, dash_frente em
  `CLIP_ALEX_DASH_TRAS_TICK_Q` e agachar em `CLIP_ALEX_ESQUIVA_TICK_Q`
  (clips próprios esgotados, conferido); demais nos clips próprios.
  `gfx.zip`: 7.702 entradas / 82.806.007 bytes, sha256 começando
  `b33d63a870a7`.
- **R36S 2.460.0**: `POSE_XA30_*` com PNG próprio em alex, NPOSE
  5166→5190, TEX_MAX 5825→5849, BASE_B 5095→5119, só-Alex `ch=5/9`,
  espelho Alex 635→659. Vizinhos declarados: dash frente/trás em
  `CLIP_CORRER_ALEX` (clips próprios esgotados); demais nos clips
  próprios. Canvas-base do agachar_volta 170×204 e do cair_volta 181×171
  declarados.
  Corrigidos no caminho: cadeia atlas herdada apontando pro extraAlex23 no
  lugar do extraNuscas22 (restaurada) e regex do BASE_B da adaptação
  (5071→5095).

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  136/12.619/Alex 1.236, 3DS 0.572.0/`extra_alex23`/dono 5/cadeias
  `frame<5786?2:5`, `frame<5786?extraNuscas22:extraAlex23`,
  `frame<5786?frame-5762:frame-5786`, R36S 2.460.0/NPOSE 5190/TEX_MAX
  5849/`POSE_XA30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.619/1.236).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta (corrigido no caminho o pino conta NPOSE
  5166→5190 do teste de variantes, que derrubou a primeira rodada).
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_alex23.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (4 de 11 no triplo30). Próximo: Piu, um por vez.
