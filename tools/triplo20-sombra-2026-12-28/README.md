# Triplo20 Sombra — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `so20_*` do Sombra, preparação e volta de
max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma verde
1600×800 3×2 da opção D olhos vermelhos + contato triplo19,
conferidas uma a uma, **nenhuma descartada**, sem aprovação do
Guigo ainda. Capuz roxo rasgado, rosto vazio, olhos vermelhos,
garras abertas, proporção do Darkness, nada escrito do que
copiou. Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**. Subida em bloco só depois
de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.498.0/code561: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência repetida
  `s2_*` sem `hit=` nos clips próprios/vizinhos declarados
  (max no taunt, virar corrida no correr, rec_aerea no
  apanhar_aereo; ver trocas-clips.json), sem apagar pose
  nenhuma, ticks/hitboxes/dano intactos. Blend Sombra
  **0/672**; Sombra **456→480 poses novas**; sombra
  934→958 sprites; zips 111 partes/10.243 (nova parte14
  sombra); fatorPoseSo20 1.1818f; preload só sombra; cópia
  de estilos sem duplicar.
- 3DS 0.473.0: 24/24 em atlas novo `extra_sombra14`
  (rgba5551, frames 3410–3433, tokens FR_XS14_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 5227 entradas/59.367.244 bytes, sha256
  `c0c5bbf82f90…`. Clips genéricos DARK esgotaram slot livre
  em max/andar/bloquear/agachar/rec_aerea/virar/pouso:
  vizinhos declarados no manifesto-3ds.json (taunt, entrada,
  idle, apanh_agach, apanh_ar, correr, esquiva).
- R36S 2.361.0: 24/24 `POSE_XSO20_*` com PNG próprio em
  sombra (NPOSE 2790→2814, TEX_MAX 3209→3233, BASE_B
  2719→2743, pose só-Sombra ch=11), tokens trocados em
  clips genéricos DARK/vizinhos declarados (max/bloquear
  volta no taunt, levantar na vitória, rec_aerea no
  cair_chao, descer na guarda_entrada_baixa, pouso no
  correr — clips próprios esgotaram slot livre),
  canvas/âncora da pose-base. Pinos do teste atualizados no
  caminho: andar/correr/derrota comparam pela pose-base
  (so20_andar base ANDAR2, so20_pouso base CORRER2,
  so20_rec_aerea base CAIR2/LEVANTAR) e precedência da
  guarda entrada compara pose-base BLOQ25.

## Ressalvas
Braços definidos em algumas; max com aura roxa grande nos
pés; rec_aerea_prep cambalhota; voltas leem guarda;
levantar_prep mão no chão; canvas-base baixo no R36S em
bloquear_prep/subir_volta (171×244), bloquear_agachado_prep/
agachar/sair_guarda (170×204) e rec_aerea_prep (181×171);
ativas em slot sem `hit=` (completam preparação/volta, não
o impacto). Blend restante 0/672; total dos 11: 869.

## Testes host (não é aparelho)
Frente (`testar_triplo20_sombra.py`, FALHAS 0, inclui blend
0 e total 869 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo20-sombra-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal;
triplo19 fechou nos 11). Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo20 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
