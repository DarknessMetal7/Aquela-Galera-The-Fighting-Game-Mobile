# Triplo25 Piu — 2026-12-29 (local, sem subir ainda, não pronto)

24 poses novas `p25_*` do Piu: meio/saída/subida/descida/
preparação/volta de soco_baixo, soco_aereo, chute_aereo,
empurrao_cd, rodado_forte, esforco, beat_final, apanhar,
tonto, cair, rec_aerea, virar_agachado, pouso_andar,
pouso_agachado, corrida_inicio, andar_tras e
impacto_guarda_agachado, 4 folhas chroma magenta 1600×800
3×2 da opção C cordão reto + contato triplo24, conferidas
uma a uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Boné azul-branco pra trás, azul detalhado, cordão
dourado reto centrado, magro, sem pato/microfone/notas.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13); nada subido.

## Aplicação
- Mobile 0.551.0/code614: canvas 520, pés na base, 24 poses
  substituindo referência repetida sem `hit=` (derivados
  zerados) do clip próprio/vizinho declarado (corrida_inicio
  e andar_tras no ENTRADA, pois os clips próprios esgotaram
  referência repetida; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Piu **0→0/942**;
  total dos 11 segue **70**; Piu **576→600 poses novas**;
  piu 1087→1111 sprites; zips 124 partes/11.515 sem parte
  nova; fatorPoseP25 1.1818f; preload só piu; Sombra sem
  duplicar.
- 3DS 0.526.0: 24/24 em atlas novo `extra_piu18`
  (rgba5551, frames 4682–4705, tokens FR_XP18_00..23, dono 3),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 6552 entradas/71.877.450 bytes, sha256
  `7306879e3fdc…`. Vizinhos declarados onde o clip próprio
  não existe/esgotou: soco_baixo/rodado_forte/impacto no IDLE
  (SOCO/CHUTE/BLOQUEAR_AGACH/AGACHAR esgotaram),
  empurrao_cd no DASH_FRENTE, esforco no MAX, pouso no PULAR
  (POUSO esgotou); demais nos clips próprios (ver
  manifesto-3ds.json).
- R36S 2.414.0: 24/24 `POSE_XP25_*` com PNG próprio em
  piu (NPOSE 4062→4086, TEX_MAX 4601→4625, BASE_B
  3991→4015, pose só-Piu ch=3/9, espelho 515→539),
  token trocado nos clips próprios (ver manifesto-r36s.json),
  canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; cordão com medalhão nem sempre
reto; voltas leem guarda; beat_final_prep aura azul nos pés;
tonto com espirais e mãos na cabeça; cair diagonal;
impacto_guarda_agachado rosto coberto pelos braços;
canvas-base baixo/estreito no R36S em virar_agachado/
pouso_agachado/impacto (170×204), cair (320×300),
empurrao/rec_aerea (207×307) e soco_aereo_descida/apanhar
(199×440); ativas em slot sem `hit=` (completam
meio/saída/preparação/volta, não o impacto). Blend restante
Piu 0/942; total dos 11: 70.

## Testes host (não é aparelho)
Frente (`testar_triplo25.py`, FALHAS 0, inclui blend 0 e
total 70 contados e cadeias dono/atlas/índice),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste`
headless **OK**. Mobile sem Java/Gradle local; contato das
aplicadas (não é captura do jogo) em
`capturas-reais/triplo25-piu-2026-12-29/`. Host não é aparelho.

Está em 81%, faltam 19% (recálculo é da conversa principal).
Nada subido ainda, sem CI. Jhonatan fora.

## Próximo
Mushi triplo25 no mesmo método, depois os demais, um por
vez; vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
