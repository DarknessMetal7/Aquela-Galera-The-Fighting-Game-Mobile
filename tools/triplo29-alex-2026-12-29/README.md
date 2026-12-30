# Triplo29 Alex — 2026-12-29 (local, sem subir)

Frente: Alex quarto da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/alex-triplo29-2026-12-29/folhas/`
(folha1-soco-chute-avanco, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

soco, chute, avanço, especial, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX — `a29_<tema>_prep` e `a29_<tema>_volta`,
canvas 520, pés na base, fator 1.1818f.
Alex: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-alex-2026-12-29/contato-alex-a29-aplicadas.png`.

Visual conferido: careca, bandana azul royal, camiseta preta, cargo azul
royal, munhequeiras pretas, não musculoso.
Ressalvas declaradas: braços definidos em algumas poses, sorriso largo,
voltas lendo guarda, especial/super/MAX aura azul grande, empurrão prep
palmas abertas, taunt sinal de rock, derrota ajoelhado, tonto mão na
cabeça com estrelas e bandana caída, ativas em slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.586.0/code649**: 16 poses nos clips próprios
  (avanço, especial, super, vitória, derrota, bloquear, tonto, MAX);
  as outras 8 nos vizinhos declarados `CLIP_TAUNT_ALEX`
  (soco/chute/empurrão, 6) e `CLIP_VITORIA_ALEX` (taunt, 2),
  clips próprios sem referência repetida livre. Preload só alex,
  Sombra sem duplicar. Nova parte14; total 134 partes / 12.355 sprites,
  Alex 1.212 PNGs; workflow atualizado nesses números.
- **3DS 0.561.0**: atlas novo `extra_alex22`, frames 5522–5545, tokens
  `FR_XA22_00..23`, dono 5, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: soco/chute/avanço/bloquear em
  `CLIP_ALEX_ENTRADA_TICK_Q` (clips próprios esgotados), empurrão em
  `CLIP_ALEX_IDLE_TICK_Q`, derrota em `CLIP_ALEX_CAIR_KO_TICK_Q`;
  demais nos clips próprios.
  `gfx.zip`: 7.427 entradas / 80.074.408 bytes, sha256 começando
  `fc8d4a325b90`.
- **R36S 2.449.0**: `POSE_XA29_*` com PNG próprio em alex, NPOSE
  4902→4926, TEX_MAX 5537→5561, BASE_B 4831→4855, só-Alex `ch=5/9`,
  espelho Alex 611→635 (máximo segue 635). Clips próprios, com avanço no
  `CLIP_CHUTE_BAIXO_ALEX` e especial no `CLIP_COSTAS_ALEX` declarados.
  Canvas-base da derrota 281×78 e do avanço 170×204 declarados.
  Corrigidos no caminho: token final do enum herdado do Nuscas
  (`POSE_XB29_MAX_VOLTA` duplicado no lugar de `POSE_XN29_MAX_VOLTA`,
  restaurado) e loop de cache 4446→4470.

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  134/12.355/Alex 1.212, 3DS 0.561.0/`extra_alex22`/dono 5/cadeias
  `frame<5474?0:frame<5498?1:frame<5522?2:5`,
  `frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:extraAlex22`,
  `frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame-5522`,
  R36S 2.449.0/NPOSE 4926/TEX_MAX 5561/`POSE_XA29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 134/12.355/1.212).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs/comentários).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_alex22.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (4 de 11 no triplo29). Próximo: Piu, um por vez.
Jhonatan fora.
