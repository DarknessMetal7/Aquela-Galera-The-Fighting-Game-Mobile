# Triplo29 Mushi — 2026-12-29 (local, sem subir)

Frente: Mushi sexto da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência E aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/mushi-triplo29-2026-12-29/folhas/`
(folha1-palma-chute-projecao, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

palma, chute, projeção, especial, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX — `mu29_<tema>_prep` e `mu29_<tema>_volta`,
canvas 520, pés na base, fator 1.1818f.
Mushi: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-mushi-2026-12-29/contato-mushi-mu29-aplicadas.png`.

Visual conferido: camiseta vermelha, cargo cinza-escuro, tênis azul, sem
avental/raio azul.
Ressalvas declaradas: braços definidos em algumas poses, voltas lendo guarda,
taunt polegar pra baixo, vitória braços cruzados, derrota ajoelhado, tonto com
estrelas, MAX aura de fogo grande, ativas em slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.588.0/code651**: 16 poses nos clips próprios; palma/chute/
  taunt/vitória (8) nos vizinhos declarados `CLIP_DERROTA_MUSHI`, clips
  próprios sem referência repetida livre. Preload só mushi, Sombra sem
  duplicar. Sem parte nova; total 134 partes / 12.403 sprites, Mushi 1.182
  PNGs; workflow atualizado.
- **3DS 0.563.0**: atlas novo `extra_mushi20`, frames 5570–5593, tokens
  `FR_XMU20_00..23`, dono 4, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: palma/chute/projeção/empurrão/bloquear em
  `CLIP_MUSHI_ENTRADA_TICK_Q` (clips próprios esgotados), especial em
  `CLIP_MUSHI_POSTURA_TICK_Q`, derrota em `CLIP_MUSHI_CAIR_KO_TICK_Q`;
  demais nos clips próprios.
  `gfx.zip`: 7.477 entradas / 80.537.388 bytes, sha256 começando
  `67a8ba5ec211`.
- **R36S 2.451.0**: `POSE_XMU29_*` com PNG próprio em mushi, NPOSE
  4950→4974, TEX_MAX 5585→5609, BASE_B 4879→4903, só-Mushi `ch=4/9`,
  espelho Mushi 587→611 (máximo segue 635). Clips próprios, com especial no
  `CLIP_SUPER_MUSHI` e super no `CLIP_SUPER_MUSHI_SEQ` declarados.
  Canvas-base da derrota 281×78 declarado; especial/super em 171×244.

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  134/12.403/Mushi 1.182, 3DS 0.563.0/`extra_mushi20`/dono 4/cadeias
  dono/atlas/índice, R36S 2.451.0/NPOSE 4974/TEX_MAX 5609/`POSE_XMU29_`,
  blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 134/12.403/1.182).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs/comentários).
- R36S `make teste` headless: log em `r36s-teste.log` nesta pasta
  (primeira rodada pegou o pino do espelho Mushi 587→611, corrigido).
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_mushi20.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (6 de 11 no triplo29). Próximo: Sombra, um por vez.
Jhonatan fora.
