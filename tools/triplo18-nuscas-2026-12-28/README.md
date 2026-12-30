# Triplo18 Nuscas — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `n18_*` do Nuscas, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da opção D +
contato triplo17, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Cabelo cacheado escuro, barba
cheia, camiseta verde-oliva, cargo preta, tênis preto/branco,
magro, sem casaco/touca/computador. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem
igual ao vídeo**. Guigo autorizou subir tudo depois de fechar
tudo; nada subido nesta rodada.

## Aplicação
- Mobile 0.472.0/code535: canvas 520, pés na base, cada pose
  substituindo slot blend `u_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (agachar prep/volta no
  BLOQUEAR_AGACHADO, clip próprio esgotado; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Nuscas **201→177/942**; Nuscas **408→432 poses novas**;
  nuscas 918→942 sprites; zips 103 partes/9.619 (sem parte
  nova); fatorPoseN18 1.1818f; preload só nuscas; Sombra sem
  duplicar.
- 3DS 0.447.0: 24/24 em atlas novo `extra_nuscas10`
  (rgba5551, frames 2786–2809, tokens FR_XN10_00..23, dono 2),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4577 entradas/52.998.053 bytes, sha256
  `c5b58d16d68c…`. Vizinhos declarados: pular/rec_aerea no
  REC_AEREA, bloquear_volta no BLOQUEAR_AGACH, andar_tras no
  ANDAR.
- R36S 2.335.0: 24/24 `POSE_XN18_*` com PNG próprio em
  nuscas (NPOSE 2166→2190, TEX_MAX 2537→2561, BASE_B
  2095→2119, pose só-Nuscas ch=2/9, espelho Nuscas
  347→371), token trocado nos clips próprios/vizinhos
  declarados (pular/rec_aerea no APANHAR_AEREO, bloquear
  volta no BLOQUEAR_BAIXO, agachar no GUARDA_SEG_BAIXA,
  cair/rolamento no CAIR_CHAO, levantar no ASSENTA_GETUP,
  esquiva no VIRAR_GUARDA, andar_tras no IDLE),
  canvas/âncora da pose-base. Loop de cache acompanhado:
  início 1974→1998 para encher o teto 2561.

## Ressalvas
Braços definidos em algumas; taunt_prep apontando dedo;
voltas leem guarda; cair_prep diagonal no ar; rolamento sem
bola/rosto tucked; rec_aerea_prep lê pulo; andar_tras_prep
lê guarda; canvas-base baixo no R36S em bloquear_prep/
esquiva (171×244), agachar (170×204), pular_volta/cair/
rolamento_volta/rec_aerea_volta (320×300) e rolamento_prep
(281×78 achatado); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Nuscas
177/942; total dos 11: 1.390.

## Testes host (não é aparelho)
Frente (`testar_triplo18.py`, FALHAS 0, inclui blend 177 e
total 1.390 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo18-nuscas-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida em
bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Alex triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
