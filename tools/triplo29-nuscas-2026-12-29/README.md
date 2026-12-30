# Triplo29 Nuscas — 2026-12-29 (local, sem subir)

Frente: Nuscas terceiro da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/nuscas-triplo29-2026-12-29/folhas/`
(folha1-soco-chute-samambaia, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

soco, chute, samambaia, especial, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX — `n29_<tema>_prep` e `n29_<tema>_volta`,
canvas 520, pés na base, fator 1.1818f.
Nuscas: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-nuscas-2026-12-29/contato-nuscas-n29-aplicadas.png`.

Visual conferido: cabelo cacheado escuro, barba cheia, camiseta verde-oliva,
cargo preta, tênis preto/branco, magro, sem casaco/touca/computador.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
especial/super lendo ativo, empurrão volta palmas pra frente, taunt palma
aberta, derrota ajoelhado, tonto mão na cabeça com estrelas, MAX aura nos pés,
ativas em slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.585.0/code648**: 14 poses nos clips próprios
  (samambaia, especial, super, empurrão, derrota, bloquear, tonto);
  as outras 10 nos vizinhos declarados `CLIP_VITORIA_NUSCAS`
  (soco/chute/taunt, 6) e `CLIP_DERROTA_NUSCAS` (vitória/MAX, 4),
  clips próprios sem referência repetida livre. Preload só nuscas,
  Sombra sem duplicar. Sem parte nova; total 133 partes / 12.331 sprites,
  Nuscas 1.206 PNGs; workflow atualizado nesses números.
- **3DS 0.560.0**: atlas novo `extra_nuscas21`, frames 5498–5521, tokens
  `FR_XN21_00..23`, dono 2, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: soco_volta em `CLIP_NUSCAS_CHUTE_GIR_TICK_Q`,
  samambaia/especial em `CLIP_NUSCAS_SUPER_SEQ_TICK_Q`, empurrão em
  `CLIP_NUSCAS_AGARRAO_TICK_Q`, derrota/bloquear em
  `CLIP_NUSCAS_IDLE_TICK_Q`; demais nos clips próprios.
  `gfx.zip`: 7.402 entradas / 79.820.248 bytes, sha256 começando
  `763fb650fb1b`.
- **R36S 2.448.0**: `POSE_XN29_*` com PNG próprio em nuscas, NPOSE
  4878→4902, TEX_MAX 5489→5537, BASE_B 4807→4831, só-Nuscas `ch=2/9`,
  espelho Nuscas 611→635 (novo máximo). Clips próprios (especial no
  `CLIP_GIRO_NUSCAS` declarado). Canvas-base da derrota 281×78 e do
  max_volta 170×204 declarados. Corrigidos no caminho: pinos
  `NPOSE+611!=TEX_MAX`→`+635` (4) e loop de cache mantido em 4446
  (espelho máximo subiu, teto 5537).

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  133/12.331/Nuscas 1.206, 3DS 0.560.0/`extra_nuscas21`/dono 2/cadeias
  `frame<5474?0:frame<5498?1:2`,
  `frame<5474?extraDarkness22:frame<5498?extraBatuta22:extraNuscas21`,
  `frame<5474?frame-5450:frame<5498?frame-5474:frame-5498`, R36S
  2.448.0/NPOSE 4902/TEX_MAX 5537/`POSE_XN29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 133/12.331/1.206).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_nuscas21.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (3 de 11 no triplo29). Próximo: Alex, um por vez.
