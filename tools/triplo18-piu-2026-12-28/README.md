# Triplo18 Piu — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `p18_*` do Piu, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da opção C
cordão reto + contato triplo17, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Boné
azul-branco pra trás, camiseta/jeans azuis, cordão dourado
reto centrado nas poses em pé, magro, sem
pato/microfone/notas. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**. Guigo autorizou subir tudo depois de fechar tudo;
nada subido nesta rodada.

## Aplicação
- Mobile 0.474.0/code537: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (taunt_volta no CLIP_TONTO_PIU,
  bloquear/agachar no BLOQUEAR_AGACHADO, clip próprio
  esgotado; ver trocas-clips.json), ticks/hitboxes/dano
  intactos. Blend Piu **138→114/942**; Piu **408→432 poses
  novas**; piu 919→943 sprites; zips 103 partes/9.667 (sem
  parte nova); fatorPoseP18 1.1818f; preload só piu; Sombra
  sem duplicar.
- 3DS 0.449.0: 24/24 em atlas novo `extra_piu11`
  (rgba5551, frames 2834–2857, tokens FR_XP11_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4627 entradas/53.450.284 bytes, sha256
  `25905e0ca49e…`. Vizinhos declarados: pular/rec_aerea no
  REC_AEREA, bloquear_volta no BLOQUEAR_AGACH, andar_tras no
  ANDAR.
- R36S 2.337.0: 24/24 `POSE_XP18_*` com PNG próprio em
  piu (NPOSE 2214→2238, TEX_MAX 2585→2609, BASE_B
  2143→2167, pose só-Piu ch=3/9), token trocado nos clips
  próprios/vizinhos declarados (pular/rec_aerea no
  APANHAR_AEREO, bloquear_volta no BLOQUEAR_BAIXO, agachar
  no GUARDA_SEG_BAIXA, cair/rolamento no CAIR_CHAO, levantar
  no ASSENTA_GETUP, esquiva no VIRAR_GUARDA, andar_tras no
  IDLE), canvas/âncora da pose-base. Loop de cache
  acompanhado: início 2022→2046 para encher o teto 2609.

## Ressalvas
Braços definidos em algumas; cordão com medalhão, nem
sempre reto nem visível de perfil; taunt_prep palma aberta;
voltas leem guarda; cair_volta horizontal; rolamento_prep
lê agachar sem bola; esquiva_prep lê dash; rec_aerea_prep
cambalhota; canvas-base baixo no R36S em
bloquear_prep/esquiva (171×244), agachar (170×204),
pular_volta/cair/rolamento_volta/rec_aerea_volta (320×300)
e rolamento_prep (281×78 achatado); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto). Blend
restante Piu 114/942; total dos 11: 1.342.

## Testes host (não é aparelho)
Frente (`testar_triplo18_piu.py`, FALHAS 0, inclui blend 114
e total 1.342 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo18-piu-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Mushi triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
