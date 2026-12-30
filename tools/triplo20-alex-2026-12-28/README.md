# Triplo20 Alex — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `a20_*` do Alex, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo19, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.495.0/code558: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (max no TAUNT/ENTRADA, bloquear_volta
  no BLOQUEAR_AGACHADO e agachar no ENTRAR_GUARDA_AGACHADO;
  ver trocas-clips.json), ticks/hitboxes/dano intactos.
  Blend Alex **145→121/942**; Alex **456→480 poses
  novas**; alex 972→996 sprites; zips 110 partes/10.171
  (sem parte nova); fatorPoseA20 1.1818f; preload só
  alex; Sombra sem duplicar.
- 3DS 0.470.0: 24/24 em atlas novo `extra_alex13`
  (rgba5551, frames 3338–3361, tokens FR_XA13_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5152 entradas/58.574.451 bytes, sha256
  `ec2d7d1e5ff0…`. Vizinhos declarados: descer_defesa no
  IDLE, subir_defesa no BLOQUEAR, sair_guarda_agachado no
  AGACHAR.
- R36S 2.358.0: 24/24 `POSE_XA20_*` com PNG próprio em
  alex (NPOSE 2718→2742, TEX_MAX 3137→3161, BASE_B
  2647→2671, pose só-Alex ch=5/9, espelho Alex
  395→419), token trocado nos clips próprios/vizinhos
  declarados (bloquear na GUARDA_SEG_PE, bloquear agachado
  e sair na GUARDA_SEG_BAIXA, agachar no AGACHADO,
  descer na GUARDA_SAIDA, subir na GUARDA_ENTRADA_PE,
  pouso no FREIO), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; max aura
dourada grande nos pés; virar_corrida volta de costas;
descer_defesa prep mãos juntas; voltas leem guarda;
canvas-base baixo no R36S em bloquear/descer/subir prep
(171×244), bloquear agachado prep/agachar volta/sair
(170×204), levantar (181×171) e rec_aerea (320×300);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante Alex 121/942; total dos 11: 893.

## Testes host (não é aparelho)
Frente (`testar_triplo20.py`, FALHAS 0, inclui blend 121 e
total 893 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo20-alex-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Piu triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
