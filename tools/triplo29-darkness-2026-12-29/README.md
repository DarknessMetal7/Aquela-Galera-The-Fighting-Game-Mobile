# Triplo29 Darkness — 2026-12-29 (local, sem subir)

Frente: Darkness primeiro da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/darkness-triplo29-2026-12-29/folhas/`
(folha1-cruzada-baixa-gancho, folha2-rasteira-especial-super,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

garra cruzada, garra baixa, gancho, rasteira, especial, super, taunt,
vitória, derrota, bloquear, tonto e MAX — `dk29_<tema>_prep_garras` e
`dk29_<tema>_volta_garras`, canvas 520, pés na base, fator 1.1818f.
Darkness: 696→720 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-darkness-2026-12-29/contato-darkness-dk29-aplicadas.png`.

Visual conferido: magrinho, braços finos, cabelão cacheado roxo solto,
bigode/cavanhaque, lápis nos olhos, roupa preta/casaco longo, mãos sempre
em garra, sem punho e sem projétil.
Ressalvas declaradas: braços definidos em algumas poses, casaco grande,
voltas lendo guarda, vitória de braços cruzados, derrota ajoelhado,
ativas em slot sem `hit=`. Folhas geradas da referência aprovada NÃO são
desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.583.0/code646**: 6 poses nos clips próprios
  (garra_cruzada/garra_baixa no `CLIP_GARRA_ESPECIAL_DARKNESS`, tonto no
  `CLIP_TONTO_DARKNESS`); as outras 18 nos vizinhos declarados
  `CLIP_DERROTA_DARKNESS` (10), `CLIP_SAIR_GUARDA_DARKNESS` (2),
  `CLIP_ANDAR_DARKNESS` (4) e `CLIP_CORRER_DARKNESS` (2), clips próprios
  sem referência repetida livre. Preload só guigo, Sombra sem duplicar.
  Sem parte nova; total 133 partes / 12.283 sprites, guigo 1.210 PNGs;
  workflow atualizado nesses números.
- **3DS 0.558.0**: atlas novo `extra_darkness22`, frames 5450–5473, tokens
  `FR_XD22_00..23`, dono 0, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: primeiras 12 poses em
  `CLIP_JHONATAN_BLOQUEAR_TICK_Q`, últimas 12 em
  `CLIP_JHONATAN_LEVANTAR_TICK_Q` (Jhonatan fora do jogável).
  `gfx.zip`: 7.352 entradas / 79.398.903 bytes, sha256 começando
  `c70c93915356`.
- **R36S 2.446.0**: `POSE_XD29_*` com PNG próprio em guigo, NPOSE
  4830→4854, TEX_MAX 5441→5465, BASE_B 4759→4783, só-Darkness `ch=0`.
  Vizinhos declarados: 23 poses em `CLIP_IDLE_MUSHI` e
  `dk29_max_volta_garras` em `CLIP_IDLE_PIU` quadro 2. Canvas-base R36S
  principalmente 201×440, 199×440 e 200×440.
- Corrigidos no caminho: token final do enum R36S trocado pelo do Jão
  (restaurado `POSE_XPV28_CAIR_VOLTA`) e `dk29_max_volta_garras` movida
  do último quadro do `CLIP_DERROTA_DARK` (pino: último quadro é
  `POSE_CAIR15_B`) para o `CLIP_IDLE_PIU`, com canvas/tabelas refeitos.

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  133/12.283/guigo 1.210, 3DS 0.558.0/`extra_darkness22`/dono 0/cadeias
  `frame<5450?11:0`, `frame<5450?extraPv19:extraDarkness22`,
  `frame<5450?frame-5426:frame-5450`, R36S 2.446.0/NPOSE 4854/TEX_MAX
  5465/`POSE_XD29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 133/12.283/1.210).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de comentário aninhado e stubs).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Host não é aparelho: falta CI, aparelho real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_darkness22.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
