# Triplo29 Batuta — 2026-12-29 (local, sem subir)

Frente: Batuta segundo da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/batuta-triplo29-2026-12-29/folhas/`
(folha1-soco-chute-sismico, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

soco, chute, sísmico, especial, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX — `bt29_<tema>_prep` e `bt29_<tema>_volta`,
canvas 520, pés na base, fator 1.1818f.
Batuta: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-batuta-2026-12-29/contato-batuta-bt29-aplicadas.png`.

Visual conferido: barbudo, fade, alargador, braço tatuado, regata/bermuda
cargo pretas, pulseiras de cravo.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
derrota ajoelhado, tonto mão na cabeça, MAX aura nos pés, empurrão palmas
abertas, poeira verde nos pés na folha2, ativas em slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.584.0/code647**: 10 poses nos clips próprios
  (soco, sísmico, super, tonto, MAX); as outras 14 nos vizinhos declarados
  `CLIP_CORRER_BATUTA` (chute/especial, 4), `CLIP_CAIR_BATUTA` (empurrão, 2),
  `CLIP_PULAR_BATUTA` (taunt/vitória, 4), `CLIP_LEVANTAR_BATUTA`
  (derrota/bloquear_prep, 3) e `CLIP_ANDAR_INICIO_BATUTA` (bloquear_volta),
  clips próprios sem referência repetida livre. Preload só rodolpho,
  Sombra sem duplicar. Sem parte nova; total 133 partes / 12.307 sprites,
  Batuta 1.227 PNGs; workflow atualizado nesses números.
- **3DS 0.559.0**: atlas novo `extra_batuta22`, frames 5474–5497, tokens
  `FR_XB22_00..23`, dono 1, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: especial/super em `CLIP_BATUTA_SUPER_TICK_Q`,
  empurrão em `CLIP_BATUTA_PRENSA_TICK_Q`, derrota/bloquear em
  `CLIP_BATUTA_IDLE_TICK_Q`; demais nos clips próprios.
  `gfx.zip`: 7.377 entradas / 79.603.189 bytes, sha256 começando
  `239946525ad7`.
- **R36S 2.447.0**: `POSE_XB29_*` com PNG próprio em rodolpho, NPOSE
  4854→4878, TEX_MAX 5465→5489, BASE_B 4783→4807, só-Batuta `ch=1`,
  espelho Batuta 587→611. Clips próprios (especial no `CLIP_PUNHO_BATUTA`
  declarado). Canvas-base da derrota 281×78 declarado (quadro deitado).

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  133/12.307/Batuta 1.227, 3DS 0.559.0/`extra_batuta22`/dono 1/cadeias
  `frame<5474?0:1`, `frame<5474?extraDarkness22:extraBatuta22`,
  `frame<5474?frame-5450:frame-5474`, R36S 2.447.0/NPOSE 4878/TEX_MAX
  5489/`POSE_XB29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 133/12.307/1.227).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de comentário aninhado e stubs).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_batuta22.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (2 de 11 no triplo29). Próximo: Nuscas, um por vez.
