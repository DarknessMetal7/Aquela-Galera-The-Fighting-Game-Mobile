# Triplo19 Jão — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `j19_*` do Jão Sequela, preparação e volta
de tonto, impacto de guarda, impacto de guarda agachado,
cair, sumiço, vitória, recuo, apanhar aéreo, andar para
trás, pouso para andar, rolamento e esquiva, 4 folhas
chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo18, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda.
Rosto magro/alongado, barba curta rala + cavanhaque,
brinco, gorro xadrez preto/branco, camiseta branca geek,
jeans azul, magro braços finos, proporção igual aos
demais. Folhas geradas da referência aprovada, **não é
desenho à mão literal nem igual ao vídeo**. Subida em
bloco só depois de fechar tudo (autorizado 2026-12-28
20:13); nada subido nesta rodada.

## Aplicação
- Mobile 0.490.0/code553: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=` do clip próprio
  ou vizinho declarado (tonto no apanhar/cair, sumiço no
  virar_agachado/virar_defesa, recuo no andar_tras; ver
  trocas-clips.json), ticks/hitboxes/dano intactos. Blend Jão
  **106→82/942**; Jão **432→456 poses novas**; joao 730→754
  sprites; zips 109 partes/10.051 (sem parte nova);
  fatorPoseJ19 1.1818f; preload só joao; Sombra sem duplicar.
- 3DS 0.465.0: 24/24 em atlas novo `extra_jao12`
  (rgba5551, frames 3218–3241, tokens FR_XJ12_00..23, dono
  7), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 5027 entradas/57.309.849 bytes,
  sha256 `9208585edac9…`. Clips próprios (impacto agachado,
  cair/cair_chao, apanhar aéreo, rolamento, esquiva),
  genéricos DARK declarados (tonto, vitória) e vizinhos
  declarados (impacto guarda no bloquear genérico porque
  próprio/bloq_troca esgotaram, sumiço/pouso no
  virar_corrida porque virar_agachado/virar_andar esgotaram,
  recuo no correr próprio porque dash_tras esgotou,
  andar_tras no virar_andar genérico), no manifesto-3ds.json.
- R36S 2.353.0: 24/24 `POSE_XJ19_*` com PNG próprio em
  joao-sequela (NPOSE 2598→2622, TEX_MAX 2993→3017,
  BASE_B 2527→2551, pose só-Jão ch=6), token trocado nos
  clips próprios (tonto, vitória, recuo no taunt próprio) e
  vizinhos declarados (impacto/pouso na guarda_seg_pe,
  impacto agachado na guarda_seg_baixa, cair/apanhar_aereo
  no tonto próprio, sumiço/rolamento/esquiva no agachado,
  andar_tras na entrada), canvas/âncora da pose-base. Pinos
  NCHAR*NPOSE 28578→28842 e ultima 2597→2621 corrigidos no
  caminho; tHit mantido em 20.

## Ressalvas
Braços definidos em algumas; vitória sorriso largo; cair
horizontal/diagonal; sumiço de costas; voltas leem guarda;
rolamento sem bola; pouso_prep lê guarda; canvas-base
baixo no R36S em impacto agachado volta/sumiço/rolamento/
esquiva (170×204), pouso (171×244) e cair (259×400/
257×400); ativas em slot sem `hit=` (completam
preparação/volta, não o impacto). Blend restante 82/942;
total dos 11: 1.013.

## Testes host (não é aparelho)
Frente (`testar_triplo19_jao.py`, FALHAS 0, inclui blend
82 e total 1.013 contados), idempotência (remapear/
empacotar/atlas reaplicados sem mudança), 3DS
`check_syntax.sh` OK, R36S `make teste` headless **OK**.
Mobile sem Java/Gradle local, captura Robolectric não
rodada; contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo19-jao-2026-12-28/`. Host não é
aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI; subida
em bloco depois de fechar tudo, como o Guigo autorizou.
Jhonatan fora.

## Próximo
PV triplo19 no mesmo método, um por vez; vereditos
dele, voz gravada, foto do Jhonatan, aparelho real e
zerar conferindo; só depois subir tudo em bloco com
conferência verde.
