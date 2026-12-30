# Triplo30 Piu — 2026-12-29 (local, sem subir)

Frente: Piu quinto da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência C aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/piu-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `p30_<tema>_prep` e
`p30_<tema>_volta`, canvas 520, pés na base, fator 1.1818f.
Piu: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-piu-2026-12-29/contato-piu-p30-aplicadas.png`.

Visual conferido: boné azul-branco pra trás, azul detalhado, cordão
dourado, magro, sem pato/microfone/notas.
Ressalvas declaradas: braços definidos em algumas poses, cordão nem
sempre reto, voltas lendo guarda, rolamento sem bola, cair diagonal,
agachar_volta alto, ativas em slot sem `hit=`. Folhas geradas da
referência aprovada NÃO são desenho à mão literal, NÃO são iguais ao
vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.598.0/code661**: correr/dash_frente/esquiva/rolamento/cair
  nos clips próprios (10); as outras 14 nos vizinhos declarados
  `CLIP_TAUNT_PIU` (entrada/idle, 4), `CLIP_VITORIA_PIU`
  (andar/pular/dash_tras/agachar, 8) e `CLIP_DERROTA_PIU` (apanhar, 2),
  clips próprios sem referência repetida livre (detalhe em
  `trocas-clips.json`). Preload só piu, Sombra sem duplicar. Sem parte
  nova; total 136 partes / 12.643 sprites, Piu 1.207 PNGs; workflow
  atualizado nesses números.
- **3DS 0.573.0**: atlas novo `extra_piu22`, frames 5810–5833, tokens
  `FR_XP22_00..23`, dono 3, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: idle_volta/dash_frente_volta/dash_tras em
  `CLIP_PIU_ENTRADA_TICK_Q` e agachar em `CLIP_PIU_ESQUIVA_TICK_Q`
  (clips próprios esgotados, conferido); demais nos clips próprios
  (pular no `CLIP_PIU_PULAR_TICK_Q`, dash_frente_prep no
  `CLIP_PIU_DASH_FRENTE_TICK_Q`).
  `gfx.zip`: 7.727 entradas / 83.039.752 bytes, sha256 começando
  `a06df6ed8e1d`.
- **R36S 2.461.0**: `POSE_XP30_*` com PNG próprio em piu, NPOSE
  5190→5214, TEX_MAX 5849→5873, BASE_B 5119→5143, só-Piu `ch=3/9`,
  espelho Piu 611→635 (máximo segue 659). Todas nos clips próprios
  (dash frente/trás nos clips próprios). Canvas-base do agachar_volta
  170×204 e do cair 181×171 declarados.
  Corrigidos no caminho: pinos conta do R36S — intro é espelho do Alex
  (659) e variantes é espelho do Mushi (611), não do Piu; primeira
  rodada do `make teste` derrubou com 2 falhas e foi corrigida.

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  136/12.643/Piu 1.207, 3DS 0.573.0/`extra_piu22`/dono 3/cadeias
  `frame<5810?5:3`, `frame<5810?extraAlex23:extraPiu22`,
  `frame<5810?frame-5786:frame-5810`, R36S 2.461.0/NPOSE 5214/TEX_MAX
  5873/`POSE_XP30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 136/12.643/1.207).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta (corrigidos no caminho os pinos conta
  intro/variantes, que derrubaram a primeira rodada com 2 falhas).
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_piu22.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (5 de 11 no triplo30). Próximo: Mushi, um por vez.
