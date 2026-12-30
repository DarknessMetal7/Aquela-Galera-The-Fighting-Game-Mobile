# Triplo20 Batuta — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `bt20_*` do Batuta, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo19, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Barbudo, fade, alargador, braço tatuado, regata/bermuda cargo
pretas, pulseiras de cravo. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.
Subida em bloco só depois de fechar tudo (autorizado
2026-12-28 20:13).

## Aplicação
- Mobile 0.493.0/code556: canvas 520, pés na base, cada pose
  substituindo slot blend `v_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (max no TAUNT/ENTRADA, bloquear volta
  no BLOQUEAR_AGACHADO, agachar no ENTRAR_GUARDA_AGACHADO;
  clips próprios sem slot blend, ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Batuta **108→84/928**;
  Batuta **504→528 poses novas**; rodolpho 1011→1035 sprites;
  zips 110 partes/10.123 (nova parte rodolpho11);
  fatorPoseBt20 1.1818f; preload só rodolpho; Sombra sem
  duplicar.
- 3DS 0.468.0: 24/24 em atlas novo `extra_batuta14`
  (rgba5551, frames 3290–3313, tokens FR_XB14_00..23, dono 1),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5102 entradas/58.103.460 bytes, sha256
  `3f1ff0c89fdc…`. Vizinhos declarados onde o clip próprio
  esgotou (max/subir/sair no IDLE, andar/virar/pouso no
  CORRER, bloquear/agachar-volta/descer no BLOQUEAR_AGACH,
  rec_aerea no QUEDA_PEND; ver manifesto-3ds.json).
  Corrigido no caminho: declaração do atlas novo duplicava a
  do extraDarkness14 (extraBatuta14 ficava sem declarar).
- R36S 2.356.0: 24/24 `POSE_XB20_*` com PNG próprio em
  rodolpho (NPOSE 2670→2694, TEX_MAX 3065→3113, BASE_B
  2599→2623, pose só-Batuta ch=1, espelho Batuta 395→419),
  token trocado nos vizinhos declarados (max no SUPER,
  andar/virar/subir/pouso no TAUNT, bloquear na
  GUARDA_SEG_PE, bloquear agachado/descer/sair na
  GUARDA_SEG_BAIXA, agachar/levantar no AGACHADO, rec_aerea
  no APANHAR_BAIXO; ver manifesto-r36s.json), canvas/âncora
  da pose-base. Corrigido no caminho: loops de cache do
  teste mantidos em p2=2454 (teto novo 3113 = NPOSE+espelho).

## Ressalvas
Braços definidos em algumas; max aura dourada grande nos pés;
folha3 (rec_aerea/virar/descer) em escala maior que as demais;
virar_corrida volta de costas; voltas leem guarda; canvas-base
baixo no R36S em bloquear (171×244), bloquear agachado prep/
agachar volta/levantar prep/descer/sair volta (170×204);
ativas em slot sem `hit=` (completam preparação/volta, não o
impacto). Blend restante Batuta 84/928; total dos 11: 941.

## Testes host (não é aparelho)
Frente (`testar_triplo20.py`, FALHAS 0, inclui blend 84 e
total 941 contados), idempotência (remapear/empacotar/atlas
reaplicados sem mudança), 3DS `check_syntax.sh` OK, R36S
`make teste` headless **OK** (após as correções acima).
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-batuta-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Nuscas triplo20 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
