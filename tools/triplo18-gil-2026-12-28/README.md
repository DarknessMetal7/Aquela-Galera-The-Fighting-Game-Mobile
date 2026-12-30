# Triplo18 Gil — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `gl18_*` do Gil Kurtinho, preparação e volta
de entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da direção
aprovada 2026-12-24 + contato triplo17, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Cabelão castanho ondulado até os ombros, bigode/cavanhaque/
barba curta, tatuagens, camiseta cinza-escuro, corrente
prateada, cargo preta, magro, proporção do Darkness. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**. Guigo autorizou subir tudo depois de
fechar tudo; nada subido nesta rodada.

## Aplicação
- Mobile 0.478.0/code541: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  (ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Gil **138→114/942**; Gil **408→432 poses novas**;
  gil 706→730 sprites; zips 105 partes/9.763 (nova parte7
  do gil); fatorPoseGl18 1.1818f; preload só gil; Sombra sem
  duplicar.
- 3DS 0.453.0: 24/24 em atlas novo `extra_gil10`
  (rgba5551, frames 2930–2953, tokens FR_XG10_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 4727 entradas/54.473.612 bytes,
  sha256 `7a258c2b1f1d…`. Clips próprios (apanhar, bloquear,
  cair, levantar, rolamento, esquiva, rec_aerea, andar),
  genéricos DARK declarados (entrada, taunt, agachar) e
  pular/pouso no vizinho rec_aerea declarado (clip próprio
  esgotou slot sem hit), no manifesto-3ds.json.
- R36S 2.341.0: 24/24 `POSE_XGL18_*` com PNG próprio em
  gil-marvila (NPOSE 2310→2334, TEX_MAX 2681→2705,
  BASE_B 2239→2263, pose só-Gil ch=9), token trocado em
  clip próprio (taunt) e vizinho próprio declarado
  (levantar/rec_aerea no CLIP_TONTO_GIL porque
  assenta_getup/levantar genéricos esgotaram), genéricos
  DARK e vizinhos declarados nos demais, canvas/âncora da
  pose-base. Pino tHit mantido em 20 (apanhar base repetida).

## Ressalvas
Braços definidos em algumas; taunt palma aberta; voltas
leem guarda; cair diagonal; rolamento tuck sem bola;
esquiva lê pulo; rec_aerea lê dash; canvas-base baixo no
R36S em pular/cair_volta (181×171), bloquear_volta/agachar
(170×204), cair/rolamento_volta (320×300), rolamento_prep
achatado (281×78), esquiva (171×244) e rec_aerea_prep
(257×400); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto).
Blend restante 114/942; total dos 11: 1.270.

## Testes host (não é aparelho)
Frente (`testar_triplo18_gil.py`, FALHAS 0, inclui blend
114 e total 1.270 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**
(corrigido no caminho: levantar no vizinho próprio
CLIP_TONTO_GIL, assenta_getup/levantar esgotados).
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo18-gil-2026-12-28/`. Host não é
aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Jão/PV triplo18 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; só depois subir tudo em bloco com
conferência verde.
