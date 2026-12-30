# Triplo17 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so17_*` do Sombra, preparação e volta de
ombrada, agarrão, especial, super, MAX, empurrão, recuo,
aéreo, vitória, andar, tonto e esquiva, 4 folhas chroma
verde 1600×800 3×2 da opção D + contato triplo16,
conferidas uma a uma, **nenhuma descartada**, sem aprovação
do Guigo ainda. Capuz roxo rasgado, rosto vazio, olhos
vermelhos, garras abertas, proporção do Darkness, nada
escrito do que copiou. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.465.0/code528: canvas 520, pés na base.
  Derivados já zerados: as 24 substituem referência
  repetida `s2_*` sem `hit=` nos clips próprios/vizinhos
  declarados (golpe do Sombra é cópia dos estilos, sem
  clip próprio de golpe; ver trocas-clips.json), sem
  apagar pose nenhuma, ticks/hitboxes/dano intactos.
  Blend Sombra **0/672**; Sombra **384→408 poses novas**;
  sombra 862→886 sprites; zips 103 partes/9.451 (nova
  parte13 do Sombra); fatorPoseSo17 1.1818f; preload só
  sombra; cópia de estilos sem duplicar.
- 3DS 0.440.0: 24/24 em atlas novo `extra_sombra11`
  (rgba5551, frames 2618–2641, tokens FR_XS11_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 4402 entradas/51.357.027
  bytes, sha256 `87fd03c5344f…`. Clips genéricos DARK
  declarados no manifesto-3ds.json (ombrada_volta e
  recuo_volta no correr, empurrão no taunt, recuo_prep
  no rolamento, porque dash frente/soco/dash trás
  esgotaram slot sem hit).
- R36S 2.328.0: 24/24 `POSE_XSO17_*` com PNG próprio em
  sombra (NPOSE 1998→2022, TEX_MAX 2345→2369, BASE_B
  1927→1951, pose só-Sombra ch=11), tokens trocados em
  clips genéricos DARK/vizinhos declarados (MAX no
  super, recuo/andar no idle — andar/correr quebravam o
  ciclo, corrigido e retestado —, aéreo no cair_ar,
  esquiva no assenta_esquiva, porque MAX/dash
  trás/pulo/rec aérea/esquiva esgotaram), canvas/âncora
  da pose-base.

## Ressalvas
Braços definidos em algumas; especial/super/MAX com
energia/aura roxa grande; empurrão com uma garra à
frente; vitória_volta ereto; tonto com mão no capuz;
esquiva_prep lê agachar; voltas leem guarda; canvas-base
baixo no R36S em aereo_prep (281×78 achatado) e
aereo_volta (320×300); ativas em slot sem `hit=`
(completam preparação/volta, não o impacto). Blend
restante 0/672.

## Testes host (não é aparelho)
Frente (`testar_triplo17_sombra.py`, FALHAS 0, inclui
blend 0 contado), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh`
OK, R36S `make teste` headless **OK** (corrigido no
caminho: andar/recuo fora dos clips de andar/correr,
que quebravam os ciclos). Mobile sem Java/Gradle local,
captura Robolectric não rodada; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo17-sombra-2026-12-28/`.
Host não é aparelho.

Está em 73%, faltam 27%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo17 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
