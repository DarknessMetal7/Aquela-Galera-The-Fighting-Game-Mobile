# Triplo25 Alex — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `a25_*` do Alex: início/meio/saída de
soco_preciso, soco_baixo, soco_aereo, chute_baixo, rasteira,
avanco_baixo_forte, corte_costas, apanhar, tonto, cair,
rec_aerea, virar_agachado, pouso_andar, pouso_agachado,
entrar_guarda_agachado, sair_guarda_agachado, corrida_inicio,
andar_tras e impacto_guarda_agachado, 4 folhas chroma magenta
1600×800 3×2 da opção D + contato triplo24, conferidas uma
a uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Careca, bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso. Folhas geradas da
referência aprovada, **não é desenho à mão literal nem igual
ao vídeo**. Subida em bloco só depois de fechar tudo
(autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.550.0/code613: canvas 520, pés na base, cada pose
  substituindo slot blend `a_b_*` sem `hit=` do clip próprio
  (24/24 slots blend, nenhum vizinho; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Alex **25→1/942**;
  total dos 11 **94→70**; Alex **576→600 poses novas**;
  alex 1092→1116 sprites; zips 124 partes/11.491 (nova parte
  alex13); fatorPoseA25 1.1818f; preload só alex; Sombra sem
  duplicar. Corrigido no caminho: empacotar atualizava a
  contagem do Nuscas no workflow com o total do Alex —
  workflow corrigido (Nuscas 1110, Alex 1116, Mobile
  0.550.0/code613) e script ajustado.
- 3DS 0.525.0: 24/24 em atlas novo `extra_alex18`
  (rgba5551, frames 4658–4681, tokens FR_XA18_00..23, dono 5),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6527 entradas/71.652.796 bytes, sha256
  `d7fabf8c80a2…`. Vizinhos declarados onde o clip próprio
  esgotou quadro livre sem hit: soco_preciso/soco_baixo no
  IDLE (SOCO esgotou), rasteira no AGACHAR (CHUTE só tinha 2
  livres), avanco_baixo_forte no DASH_FRENTE (AVANCO
  esgotou), pouso_andar/pouso_agachado no PULAR (POUSO
  esgotou); demais nos clips próprios (ver
  manifesto-3ds.json).
- R36S 2.413.0: 24/24 `POSE_XA25_*` com PNG próprio em
  alex (NPOSE 4038→4062, TEX_MAX 4577→4601, BASE_B
  3967→3991, pose só-Alex ch=5/9, espelho Alex 515→539),
  token trocado nos clips próprios/vizinhos declarados
  (sair_guarda_agachado no GUARDA_SEG_BAIXA, pois
  GUARDA_SAIDA esgotou; ver manifesto-r36s.json),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; sorriso largo; voltas leem
guarda; tonto com olhos em espiral e mão na cabeça; cair
diagonal com bandana longa; chute_baixo_meio lê chute alto;
canvas-base baixo no R36S em chute_baixo/rasteira/
virar_agachado/pouso/sair_guarda (170×204), cair (281×78),
rec_aerea (320×300) e tonto (232×440, 257×400); ativas em
slot sem `hit=` (completam início/meio/saída, não o
impacto). Blend restante Alex 1/942; total dos 11: 70.

## Testes host (não é aparelho)
Frente (`testar_triplo25.py`, FALHAS 0, inclui blend 1 e
total 70 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-alex-2026-12-29/`.
Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Piu triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
