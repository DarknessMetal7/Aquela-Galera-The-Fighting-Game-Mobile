# Triplo30 Darkness — 2026-12-29 (local, sem subir)

Frente: Darkness primeiro da rodada triplo30, derivados/blend já zerados nos 11.
Método igual às rodadas anteriores: 4 folhas chroma verde 1600×800 grade 3×2
geradas da referência D aprovada + contato do triplo29, conferidas uma a uma,
nenhuma descartada. Folhas em
`~/workspace/jogo-luta-3ds/opcoes/darkness-triplo30-2026-12-29/folhas/`
(folha1-entrada-idle-andar, folha2-correr-pular-dashfrente,
folha3-dashatras-esquiva-rolamento, folha4-agachar-apanhar-cair).

## Poses (24 novas, prep/volta de cada tema)

entrada, idle, andar, correr, pular, dash_frente, dash_tras, esquiva,
rolamento, agachar, apanhar e cair — `dk30_<tema>_prep_garras` e
`dk30_<tema>_volta_garras`, canvas 520, pés na base, fator 1.1818f.
Darkness: 720→744 poses novas; blend/derivados 0; total dos 11: 0.
Contato das aplicadas (NÃO é captura do jogo):
`mobile/capturas-reais/triplo30-darkness-2026-12-29/contato-darkness-dk30-aplicadas.png`.

Visual conferido: magrinho, braços finos, cabelão cacheado roxo solto,
bigode/cavanhaque, lápis nos olhos, roupa preta/casaco longo, mãos sempre
em garra, sem punho e sem projétil.
Ressalvas declaradas: braços definidos em algumas poses, casaco grande,
voltas lendo guarda, rolamento sem bola completa, cair diagonal/ajoelhado,
ativas em slot sem `hit=`. Folhas geradas da referência aprovada NÃO são
desenho à mão literal, NÃO são iguais ao vídeo e NÃO têm aprovação do Guigo.

## Aplicação nas três versões (referência repetida sem `hit=`, ticks/hitbox/dano intactos)

- **Mobile 0.594.0/code657**: pular nos clips próprios; as outras 22 nos
  vizinhos declarados CORRER/ESQUIVA/ROLAMENTO/APANHAR/CAIR/ANDAR_FIM/
  ANDAR_INICIO (detalhe em `trocas-clips.json`), clips próprios sem
  referência repetida livre. Preload só guigo, Sombra sem duplicar.
  Sem parte nova; total 135 partes / 12.547 sprites, guigo 1.234 PNGs;
  workflow atualizado nesses números.
  Corrigidos no caminho: definição da função de fator ficou duplicada com
  nome da rodada anterior e a cadeia chamava a função antiga — definição
  renomeada para `fatorPoseDk3020261229` e cadeia apontada para ela; de
  quebra, a função `fatorPosePv2920261229` da rodada anterior estava
  definida sem chamada na cadeia e ganhou a chamada.
- **3DS 0.569.0**: atlas novo `extra_darkness23`, frames 5714–5737, tokens
  `FR_XD23_00..23`, dono 0, só par solo/seleção com fallback equivalente.
  Vizinhos declarados: `CLIP_JHONATAN_CAIR_CHAO_TICK_Q` (14),
  `CLIP_JHONATAN_BLOQUEAR_TICK_Q` (4), `CLIP_JHONATAN_ROLAMENTO_TICK_Q` (4)
  e `CLIP_JHONATAN_DASH_TRAS_TICK_Q` (2) (Jhonatan fora do jogável).
  `gfx.zip`: 7.627 entradas / 82.118.198 bytes, sha256 começando
  `07bb1e3b02c7`.
- **R36S 2.457.0**: `POSE_XD30_*` com PNG próprio em guigo, NPOSE
  5094→5118, TEX_MAX 5729→5753, BASE_B 5023→5047, só-Darkness `ch=0`.
  Vizinho declarado: as 24 em `CLIP_IDLE_NUSCAS` (armazenamento restrito,
  outro lutador cai no fallback BASE_B equivalente). Canvas-base R36S
  199×440/200×440/201×440. Corrigido no caminho: pino `ultima!=5093`
  com comentário duplicado escapou da troca e derrubou o primeiro
  `make teste`; atualizado para 5117 e verde.

## Gate host

- `testar_triplo30.py`: FALHAS 0 (24 poses 1x no clip sem `hit=`, 24 trocas
  de referência repetida, versão/preload/fatorPose, workflow/zips
  135/12.547/guigo 1.234, 3DS 0.569.0/`extra_darkness23`/dono 0/cadeias
  `frame<5714?11:0`, `frame<5714?extraPv20:extraDarkness23`,
  `frame<5714?frame-5690:frame-5714`, R36S 2.457.0/NPOSE 5118/TEX_MAX
  5753/`POSE_XD30_`, blend total 0).
- Idempotência conferida: remapear/empacotar/atlas rodados de novo sem
  duplicar ("já aplicado"/"já empacotado", 135/12.547/1.234).
- 3DS `tools/check_syntax.sh`: exit 0 (gcc -fsyntax-only OK; warnings
  pré-existentes).
- R36S `make teste` headless: exit 0, `TESTE HEADLESS: OK`, log em
  `r36s-teste.log` nesta pasta.
- Mobile sem Java/Gradle local. Host não é aparelho: falta CI, aparelho
  real e veredito do Guigo.

## Arquivos desta frente

`aplicar_triplo30.py`, `remapear_clips.py`, `empacotar_zips.py`,
`gerar_atlas_extra_darkness23.py`, `testar_triplo30.py`,
`manifesto-assets.json`, `trocas-clips.json`, `manifesto-3ds.json`,
`manifesto-r36s.json`, `r36s-teste.log`.

Local, sem subir ainda — subir só depois de fechar tudo, em bloco.
Não declarar pronto, igual ao vídeo, desenho à mão literal ou aprovado.
Segue 86%, faltam 14% (1 de 11 no triplo30). Próximo: Batuta, um por vez.
