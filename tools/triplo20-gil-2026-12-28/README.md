# Triplo20 Gil — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `gl20_*` do Gil Kurtinho, preparação e volta
de max, andar, bloquear, bloquear agachado, agachar, levantar,
recuperação aérea, virar corrida, descer defesa, subir defesa,
pouso corrida e sair guarda agachado, 4 folhas chroma magenta
1600×800 3×2 da direção aprovada 2026-12-24 + contato
triplo19, conferidas uma a uma, **nenhuma descartada**, sem
aprovação do Guigo ainda. Cabelão castanho ondulado até os
ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro,
proporção do Darkness. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.500.0/code563: canvas 520, pés na base, cada pose
  substituindo slot blend `g2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (bloquear no cair/andar_tras, agachar
  no andar_tras/vitória; ver trocas-clips.json),
  ticks/hitboxes/dano intactos. Blend Gil **90→66/942**; Gil
  **456→480 poses novas**; gil 754→778 sprites; zips 111
  partes/10.291 (sem parte nova); fatorPoseGl20 1.1818f;
  preload só gil; Sombra sem duplicar.
- 3DS 0.475.0: 24/24 em atlas novo `extra_gil12`
  (rgba5551, frames 3458–3481, tokens FR_XG12_00..23, dono
  10), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5277 entradas/59.821.216 bytes,
  sha256 `0871793cbd26…`. Clips próprios (bloquear agachado,
  levantar, virar corrida no correr próprio, pouso na
  esquiva própria) e vizinhos declarados onde o próprio/
  genérico esgotou (max no taunt, andar na entrada, bloquear/
  descer/subir no idle, agachar/sair no apanh_agach,
  rec_aerea no apanh_ar), no manifesto-3ds.json.
- R36S 2.363.0: 24/24 `POSE_XGL20_*` com PNG próprio em
  gil-marvila (NPOSE 2838→2862, TEX_MAX 3257→3281,
  BASE_B 2767→2791, pose só-Gil ch=9), token trocado nos
  clips próprios/vizinhos declarados (max/andar/bloquear/
  subir_volta/pouso_volta no taunt próprio — andar fora do
  ciclo de andar, assenta_block/entrada_pe/virar_correr
  esgotados —, bloquear agachado/sair no apanhar_baixo,
  agachar/rec_aerea no tonto próprio, levantar na vitória
  própria, virar/pouso_prep no virar_correr, descer/subir_prep
  nas guardas de entrada), canvas/âncora da pose-base.
  Corrigido no caminho: andar fora do clip andar (quebrava o
  ciclo de andar do teste) para o vizinho taunt próprio.

## Ressalvas
Braços definidos em algumas; max com aura roxa grande nos
pés; voltas leem guarda; rec_aerea_prep horizontal de costas;
subir_defesa_prep braços altos; levantar_prep mão no chão;
canvas-base baixo no R36S em bloquear agachado_prep/descer_prep/
sair_prep (170×204), bloquear agachado_volta/descer_volta/
sair_volta (327×360), virar/pouso_prep (258×360) e
agachar/rec_aerea (257×400); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend restante
66/942; total dos 11: 821.

## Testes host (não é aparelho)
Frente (`testar_triplo20_gil.py`, FALHAS 0, inclui blend 66
e total 821 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK** (corrigido no caminho:
andar fora do clip andar, que derrubava o ciclo de andar).
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo20-gil-2026-12-28/`.
Host não é aparelho.

Está em 76%, faltam 24% (recálculo é da conversa principal).
Nada subido ainda, sem CI; subida em bloco depois de fechar
tudo, como o Guigo autorizou. Jhonatan fora.

## Próximo
Jão/PV triplo20 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e zerar
conferindo; só depois subir tudo em bloco com conferência
verde.
