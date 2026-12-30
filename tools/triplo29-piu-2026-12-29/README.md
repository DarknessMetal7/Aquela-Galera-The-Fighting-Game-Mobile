# Triplo29 Piu — 2026-12-29 (local, sem subir)

Frente: Piu quinto da rodada triplo29, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma magenta 1600×800 grade 3×2
geradas da referência C aprovada + contato do triplo28, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/piu-triplo29-2026-12-29/folhas/`
(folha1-soco-chute-rodado, folha2-especial-super-empurrao,
folha3-taunt-vitoria-derrota, folha4-bloquear-tonto-max).

## Poses (24 novas, prep/volta de cada tema)

soco, chute, rodado, especial, super, empurrão, taunt, vitória, derrota,
bloquear, tonto e MAX — `p29_<tema>_prep` e `p29_<tema>_volta`,
canvas 520, pés na base, fator 1.1818f.
Piu: 672→696 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo29-piu-2026-12-29/contato-piu-p29-aplicadas.png`.

Visual conferido: boné azul-branco pra trás, azul detalhado, cordão dourado,
magro, sem pato/microfone/notas.
Ressalvas declaradas: braços definidos em algumas poses, cordão nem sempre
reto, voltas lendo guarda, especial/super/MAX aura azul grande, empurrão prep
palmas pra frente lê ativo, taunt dedo apontando, vitória prep flex, derrota
ajoelhado, tonto mão na cabeça, rodado_prep respingo rosa pequeno, ativas em
slot sem `hit=`.
Folhas geradas da referência aprovada NÃO são desenho à mão literal, NÃO são
iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.587.0/code650**: 20 poses nos clips próprios; soco/chute (4)
  nos vizinhos declarados `CLIP_TAUNT_PIU`, clips próprios sem referência
  repetida livre. Preload só piu, Sombra sem duplicar. Sem parte nova;
  total 134 partes / 12.379 sprites, Piu 1.183 PNGs; workflow atualizado.
- **3DS 0.562.0**: atlas novo `extra_piu21`, frames 5546–5569, tokens
  `FR_XP21_00..23`, dono 3, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: soco/chute/rodado/empurrão/bloquear em
  `CLIP_PIU_ENTRADA_TICK_Q` (clips próprios esgotados), especial em
  `CLIP_PIU_NOTA_TICK_Q`, derrota em `CLIP_PIU_CAIR_KO_TICK_Q`;
  demais nos clips próprios.
  `gfx.zip`: 7.452 entradas / 80.298.761 bytes, sha256 começando
  `6ba0fee572fa`.
- **R36S 2.450.0**: `POSE_XP29_*` com PNG próprio em piu, NPOSE
  4926→4950, TEX_MAX 5561→5585, BASE_B 4855→4879, só-Piu `ch=3/9`,
  espelho Piu 587→611 (máximo segue 635). Clips próprios, com
  chute/rodado no `CLIP_CHUTE_BAIXO_PIU` e especial no `CLIP_BEAT_PIU`
  declarados. Canvas-base da derrota 281×78 declarado.

## Gate host

- `testar_triplo29.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  134/12.379/Piu 1.183, 3DS 0.562.0/`extra_piu21`/dono 3/cadeias
  `frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:3`,
  `frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:extraPiu21`,
  `frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame-5546`,
  R36S 2.450.0/NPOSE 4950/TEX_MAX 5585/`POSE_XP29_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 134/12.379/1.183).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes de stubs/comentários).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local; host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo29.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_piu21.py`, `testar_triplo29.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 85%, faltam 15% (5 de 11 no triplo29). Próximo: Mushi, um por vez.
Jhonatan fora.
