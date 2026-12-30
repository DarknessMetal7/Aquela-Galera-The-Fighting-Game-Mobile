# Triplo18 Mushi — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `mu18_*` do Mushi, preparação e volta de
entrada, taunt, pular, apanhar, bloquear, agachar, cair,
levantar, rolamento, esquiva, recuperação aérea e andar para
trás, 4 folhas chroma magenta 1600×800 3×2 da opção E +
contato triplo17, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Camiseta vermelha lisa, cargo
cinza-escuro, tênis azul, cabelo cacheado escuro,
bigode/cavanhaque pequeno, judô, proporção do Darkness, sem
avental/raio azul. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Guigo
autorizou subir tudo depois de fechar tudo; nada subido nesta
rodada.

## Aplicação
- Mobile 0.475.0/code538: canvas 520, pés na base, cada pose
  substituindo slot blend `m2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (blend do Mushi já baixo; ver
  trocas-clips.json — apanhar no VITORIA, bloquear no
  ESQUIVA, agachar/cair no LEVANTAR, levantar no ROLAMENTO,
  rolamento/esquiva/rec_aerea/andar_tras no ANDAR_TRAS/
  IMPACTO_GUARDA_AGACHADO, clips próprios esgotados),
  ticks/hitboxes/dano intactos. Blend Mushi **41→17/912**;
  Mushi **408→432 poses novas**; mushi 918→942 sprites; zips
  103 partes/9.691 (sem parte nova); fatorPoseMu18 1.1818f;
  preload só mushi; Sombra sem duplicar.
- 3DS 0.450.0: 24/24 em atlas novo `extra_mushi10`
  (rgba5551, frames 2858–2881, tokens FR_XM10_00..23, dono 4),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4652 entradas/53.667.804 bytes, sha256
  `91166930face…`. Vizinhos declarados: pular/rec_aerea no
  REC_AEREA, bloquear_volta no BLOQUEAR_AGACH, andar_tras no
  ANDAR.
- R36S 2.338.0: 24/24 `POSE_XMU18_*` com PNG próprio em
  mushi (NPOSE 2238→2262, TEX_MAX 2609→2633, BASE_B
  2167→2191, pose só-Mushi ch=4/9, espelho Mushi 347→371),
  token trocado nos clips próprios/vizinhos declarados
  (pular/rec_aerea no APANHAR_AEREO, bloquear_volta no
  BLOQUEAR_BAIXO, agachar no GUARDA_SEG_BAIXA, cair/rolamento
  no CAIR_CHAO, levantar no ASSENTA_GETUP, esquiva no
  VIRAR_GUARDA, andar_tras no IDLE), canvas/âncora da
  pose-base. Loop de cache acompanhado: início 2046→2070
  para encher o teto 2633.

## Ressalvas
Braços definidos em algumas; taunt_prep palma aberta;
voltas leem guarda; cair_volta horizontal; rolamento_prep
engatinhando sem bola; esquiva_prep lê agachar; rec_aerea_prep
encolhido no ar; canvas-base baixo no R36S em
bloquear_prep/esquiva (171×244), agachar (170×204),
pular_volta/cair/rolamento_volta/rec_aerea_volta (320×300) e
rolamento_prep (281×78 achatado); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
Mushi 17/912; total dos 11: 1.318.

## Testes host (não é aparelho)
Frente (`testar_triplo18_mushi.py`, FALHAS 0, inclui blend 17
e total 1.318 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo18-mushi-2026-12-28/`.
Host não é aparelho.

Está em 74%, faltam 26%. Nada subido ainda, sem CI; subida em
bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
Sombra triplo18 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
