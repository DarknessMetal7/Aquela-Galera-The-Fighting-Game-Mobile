# Triplo18 Alex — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `a18_*` do Alex, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da opção D +
contato triplo17, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Careca, bandana azul royal,
camiseta preta, cargo azul royal, munhequeiras pretas, não
musculoso. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Guigo autorizou
subir tudo depois de fechar tudo; nada subido nesta rodada.

## Aplicação
- Mobile 0.473.0/code536: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (agachar prep/volta no
  BLOQUEAR_AGACHADO, clip próprio esgotado; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend
  Alex **193→169/942**; Alex **408→432 poses novas**;
  alex 924→948 sprites; zips 103 partes/9.643 (sem parte
  nova); fatorPoseA18 1.1818f; preload só alex; Sombra sem
  duplicar.
- 3DS 0.448.0: 24/24 em atlas novo `extra_alex11`
  (rgba5551, frames 2810–2833, tokens FR_XA11_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4602 entradas/53.239.396 bytes, sha256
  `8ccebeb3a4bb…`. Vizinhos declarados: pular/rec_aerea no
  REC_AEREA, bloquear_volta no BLOQUEAR_AGACH, andar_tras no
  ANDAR.
- R36S 2.336.0: 24/24 `POSE_XA18_*` com PNG próprio em
  alex (NPOSE 2190→2214, TEX_MAX 2561→2585, BASE_B
  2119→2143, pose só-Alex ch=5/9, espelho Alex
  347→371), token trocado nos clips próprios/vizinhos
  declarados (pular/rec_aerea no APANHAR_AEREO, bloquear
  volta no BLOQUEAR_BAIXO, agachar no GUARDA_SEG_BAIXA,
  cair/rolamento no CAIR_CHAO, levantar no ASSENTA_GETUP,
  esquiva no VIRAR_GUARDA, andar_tras no IDLE),
  canvas/âncora da pose-base. Loop de cache acompanhado:
  início 1998→2022 para encher o teto 2585. Pino espelho
  Alex corrigido no caminho (conta[1] 347→371).

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; cair_prep diagonal no ar; rolamento bola sem rosto;
rec_aerea_prep lê pulo; andar_tras_prep lê guarda;
canvas-base baixo no R36S em bloquear_prep/esquiva
(171×244), agachar (170×204), pular_volta/cair/
rolamento_volta/rec_aerea_volta (320×300) e rolamento_prep
(281×78 achatado); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Alex
169/942; total dos 11: 1.366.

## Testes host (não é aparelho)
Frente (`testar_triplo18.py`, FALHAS 0, inclui blend 169 e
total 1.366 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em `capturas-reais/triplo18-alex-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida em
bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Piu triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
