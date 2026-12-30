# Triplo15 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so15_*` do Sombra, preparação e volta de
reação/movimentação (tonto, esquiva, cair, vitória, rolamento,
levantar, MAX, andar, apanhar aéreo, recuperação aérea,
derrota, bloquear), 4 folhas chroma verde 1600×800 3×2 da
opção D + contato triplo14, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Capuz roxo
rasgado, rosto vazio, olhos vermelhos, garras abertas,
proporção do Darkness, nada escrito do que copiou.
Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.443.0/code506: canvas 520, pés na base, cada
  pose substituindo slot blend `s2_b_*` sem `hit=` dos
  clips próprios/vizinhos declarados em trocas-clips.json
  (tonto/vitória/max/andar/bloquear esgotados: vizinhos
  derrota/levantar/rolamento/rec aérea/sair guarda/pouso
  andar/descer-subir defesa; esquiva_volta e derrota_volta
  em rolamento/cair), ticks/hitboxes/dano intactos.
  Blend Sombra **33→9/672**; Sombra **336→360 poses
  novas**; sombra 814→838 sprites; zips 95 partes/8.923
  (nova parte12 do Sombra); fatorPoseSo15 1.1818f;
  preload só sombra; cópia de estilos sem duplicar.
  Corrigido no caminho: workflow tinha "Mushi 870 PNGs"
  duplicado no lugar do Sombra; agora "Sombra 838 PNGs".
- 3DS 0.418.0: 24/24 em atlas novo `extra_sombra9`
  (rgba5551, frames 2090–2113, tokens FR_XS9_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3852 entradas/45.805.298
  bytes, sha256 `b5e73393ae9f…`. Clips genéricos/vizinhos
  declarados no manifesto-3ds.json (vitória no esquiva,
  levantar no cair chão, andar no virar andar, max no
  treva; derrota no clip próprio do Sombra).
- R36S 2.306.0: 24/24 `POSE_XSO15_*` com PNG próprio em
  sombra (NPOSE 1470→1494, TEX_MAX 1769→1793, BASE_B
  1399→1423, pose só-Sombra ch=11), token trocado em
  clip genérico/vizinho declarado (esquiva/rec/levantar
  esgotados: rolamento/apanhar aéreo/cair chão),
  canvas/âncora da pose-base. Corrigido no caminho:
  pino tBloq 14→15 nos testes 1.24.0/1.37.0 (pose nova
  de bloquear no clip genérico = +1 tempo distinto).

## Ressalvas
Braços definidos em algumas; franja verde leve em
algumas bordas; MAX com aura roxa grande; esquiva_prep
lê agachar/dash; vitória_volta com braço estendido;
rolamento_prep engatinhando sem bola; bloquear_prep com
mãos altas; voltas leem guarda; canvas-base baixo no
R36S em cair_volta/levantar_prep (281×78), esquiva/
rolamento (240×260/238×340) e bloquear_prep (171×244);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 9/672.

## Testes host (não é aparelho)
Frente (`testar_triplo15_sombra.py`, FALHAS 0, inclui
blend 9 contado), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh`
OK, R36S `make teste` headless **OK** (pino tBloq
acompanhado). Mobile sem Java/Gradle local, captura
Robolectric não rodada; contato das aplicadas (não é
captura do jogo) em
`capturas-reais/triplo15-sombra-2026-12-28/`.
Host não é aparelho.

Está em 71%, faltam 29%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo15 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
