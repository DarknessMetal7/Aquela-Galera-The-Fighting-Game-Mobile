# Triplo18 Rafael — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `rf18_*` do Rafael Magrão, preparação e volta
de entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo17, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrão, braços finos, topo descolorido, bigode fino + faixa
no queixo, piercing, faixa vermelha na cintura, cambaleando
estilo Chin, proporção do Darkness. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Guigo autorizou subir tudo depois de fechar tudo;
nada subido nesta rodada.

## Aplicação
- Mobile 0.477.0/code540: canvas 520, pés na base, cada pose
  substituindo slot blend `r2_b_*` sem `hit=` do clip próprio
  (ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Rafael **162→138/942**; Rafael **408→432 poses
  novas**; rafael 706→730 sprites; zips 104 partes/9.739
  (nova parte7); fatorPoseRf18 1.1818f; preload só rafael;
  Sombra sem duplicar.
- 3DS 0.452.0: 24/24 em atlas novo `extra_rafael10`
  (rgba5551, frames 2906–2929, tokens FR_XR10_00..23, dono
  9), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4702 entradas/54.263.322 bytes,
  sha256 `67ec62ef328a…`. Clips próprios (apanhar, bloquear,
  cair, levantar, rolamento, esquiva, rec_aerea, andar),
  genéricos DARK declarados (entrada, taunt, agachar) e
  pular/pouso no vizinho rec_aerea declarado (clip próprio
  esgotou slot sem hit), no manifesto-3ds.json.
- R36S 2.340.0: 24/24 `POSE_XRF18_*` com PNG próprio em
  rafael-nazario (NPOSE 2286→2310, TEX_MAX 2657→2681,
  BASE_B 2215→2239, pose só-Rafael ch=8/9), token trocado
  em clip próprio (taunt), genéricos DARK e vizinhos
  declarados (pular no cair_chao porque apanhar_aereo
  esgotou; rec_aerea no tonto próprio porque derrota e
  cair_chao têm quadros pinados), canvas/âncora da
  pose-base. Pino tHit mantido em 20 (apanhar base
  repetida).

## Ressalvas
Braços definidos em algumas; taunt volta sorriso largo;
cair/rolamento horizontais; esquiva_prep lê agachar;
bloquear volta lê guarda; voltas leem guarda/cambaleio;
canvas-base baixo no R36S em bloquear/agachar_prep
(170×204), pular_prep (181×171), esquiva (171×244) e
cair/rolamento/rec_aerea (320×300); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 138/942; total dos 11: 1.294.

## Testes host (não é aparelho)
Frente (`testar_triplo18_rafael.py`, FALHAS 0, inclui blend
138 e total 1.294 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(corrigidos no caminho: rec_aerea fora dos quadros pinados
da derrota/cair_chao para o tonto próprio, pino tHit
mantido). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo18-rafael-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Gil/Jão/PV triplo18 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; só depois subir tudo em bloco com
conferência verde.
