# Triplo19 Sombra — 2026-12-28 (local, sem subir ainda, não pronto)

24 poses novas `so19_*` do Sombra, preparação e volta de
tonto, impacto de guarda, impacto de guarda agachado, cair,
sumiço, vitória, recuo, apanhar aéreo, andar para trás, pouso
para andar, rolamento e esquiva, 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo18, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Capuz roxo rasgado, rosto vazio, olhos vermelhos, garras
abertas, proporção do Darkness, nada escrito do que copiou.
Folhas geradas da referência aprovada, **não é desenho à mão
literal nem igual ao vídeo**. Subida em bloco só depois de
fechar tudo (autorizado 2026-12-28 20:13).

## Aplicação
- Mobile 0.487.0/code550: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência repetida
  `s2_*` sem `hit=` nos clips próprios/vizinhos declarados
  (sumiço no virar_agachado, recuo na entrada, andar_tras no
  andar; ver trocas-clips.json), sem apagar pose nenhuma,
  ticks/hitboxes/dano intactos. Blend Sombra **0/672**;
  Sombra **432→456 poses novas**; sombra 910→934 sprites;
  zips 109 partes/9.979 (sem parte nova); fatorPoseSo19
  1.1818f; preload só sombra; cópia de estilos sem duplicar.
- 3DS 0.462.0: 24/24 em atlas novo `extra_sombra13`
  (rgba5551, frames 3146–3169, tokens FR_XS13_00..23, dono 6),
  só no par solo/seleção, fallback equivalente, sem apagar
  nada; gfx.zip 4952 entradas/56.671.031 bytes, sha256
  `fd310cba26c6…`. Clips genéricos DARK declarados no
  manifesto-3ds.json (bloquear/skid/pouso esgotaram slot sem
  hit: impacto guarda no bloq_troca, recuo/pouso_andar no
  andar; sumiço_volta no virar_agachado).
- R36S 2.350.0: 24/24 `POSE_XSO19_*` com PNG próprio em
  sombra (NPOSE 2526→2550, TEX_MAX 2921→2945, BASE_B
  2455→2479, pose só-Sombra ch=11), tokens trocados em
  clips genéricos DARK/vizinhos declarados (cair/rolamento
  no agachado, sumiço no virar_agachado, recuo no taunt,
  apanhar_aereo no apanhar, andar_tras/esquiva na entrada,
  impacto/pouso na guarda_seg_pe — clips próprios
  esgotaram slot livre), canvas/âncora da pose-base.

## Ressalvas
Braços definidos em algumas; sumiço com fumaça roxa grande;
cair_prep horizontal de costas; recuo_prep baixo lê
agachar; rolamento_prep bola de capa sem rosto claro;
voltas leem guarda; canvas-base baixo no R36S em impacto
agachado/sumiço/rolamento_prep (170×204) e impacto
guarda volta/pouso_andar (171×244); ativas em slot sem
`hit=` (completam preparação/volta, não o impacto).
Blend restante 0/672; total dos 11: 1.085.

## Testes host (não é aparelho)
Frente (`testar_triplo19_sombra.py`, FALHAS 0, inclui blend 0
e total 1.085 contados), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh` OK,
R36S `make teste` headless **OK**. Mobile sem Java/Gradle
local, captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo19-sombra-2026-12-28/`.
Host não é aparelho.

Está em 75%, faltam 25%. Nada subido ainda, sem CI.
Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo19 no mesmo método, um por vez;
vereditos dele, voz gravada, aparelho real e zerar
conferindo; subir tudo em bloco só depois de fechar tudo.
