# Triplo20 Piu — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `p20_*` do Piu, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da opção C cordão reto + contato triplo19,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Boné azul-branco pra trás, azul detalhado,
cordão dourado reto centrado, magro, sem
pato/microfone/notas. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida
em bloco só depois de fechar tudo (autorizado 2026-12-28
20:13).

## Aplicação
- Mobile 0.496.0/code559: canvas 520, pés na base, cada pose
  substituindo slot blend `p_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (max no CLIP_VIRAR_DEFESA_PIU, andar
  no CLIP_ANDAR_TRAS_PIU e bloquear no
  CLIP_IMPACTO_GUARDA_PIU, clips próprios sem slot blend;
  agachar no CLIP_ENTRAR_GUARDA_AGACHADO_PIU; ver
  trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Piu **90→66/942**; Piu **456→480 poses
  novas**; piu 967→991 sprites; zips 110 partes/10.195
  (sem parte nova); fatorPoseP20 1.1818f; preload só
  piu; Sombra sem duplicar.
- 3DS 0.471.0: 24/24 em atlas novo `extra_piu13`
  (rgba5551, frames 3362–3385, tokens FR_XP13_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5177 entradas/58.793.053 bytes, sha256
  `af35ffd32ab5…`. Vizinhos declarados: descer_defesa no
  IDLE, subir_defesa no BLOQUEAR, sair_guarda_agachado no
  AGACHAR.
- R36S 2.359.0: 24/24 `POSE_XP20_*` com PNG próprio em
  piu (NPOSE 2742→2766, TEX_MAX 3161→3185, BASE_B
  2671→2695, pose só-Piu ch=3/9), token trocado nos clips
  próprios/vizinhos declarados (bloquear na GUARDA_SEG_PE,
  bloquear agachado e sair na GUARDA_SEG_BAIXA, agachar no
  AGACHADO, descer na GUARDA_SAIDA, subir na
  GUARDA_ENTRADA_PE, pouso no FREIO), canvas/âncora da
  pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; max aura dourada grande nos pés; virar_corrida volta
de costas; voltas leem guarda; canvas-base baixo no R36S em
bloquear/descer prep (171×244), bloquear agachado
prep/agachar volta (170×204), levantar (181×171) e
rec_aerea (320×300); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante Piu
66/942; total dos 11: 869.

## Testes host (não é aparelho)
Frente (`testar_triplo20.py`, FALHAS 0, inclui blend 66 e
total 869 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo20-piu-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Mushi triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
