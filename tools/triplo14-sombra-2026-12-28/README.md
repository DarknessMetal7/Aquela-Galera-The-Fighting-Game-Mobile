# Triplo14 Sombra — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `so14_*` do Sombra, preparação e volta dos
golpes (garra, garra baixa, chute, rasteira, agarrão,
teleporte, especial, super, MAX, empurrão CD, aéreo,
recuo), 4 folhas chroma verde 1600×800 3×2 da opção D +
contato triplo13, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Capuz roxo
rasgado, rosto vazio, olhos vermelhos, garras abertas,
proporção do Darkness, nada escrito do que copiou.
Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.432.0/code495: canvas 520, pés na base, cada
  pose substituindo slot blend `s2_b_*` sem `hit=` dos
  clips próprios (golpe do Sombra é cópia dos estilos,
  sem clip próprio de golpe; vizinhos declarados em
  trocas-clips.json: taunt, bloquear agachado, entrar
  guarda agachado, vitória, cair, levantar, entrada,
  esquiva, MAX, apanhar aéreo, rec aérea, rolamento,
  derrota), ticks/hitboxes/dano intactos. Blend Sombra
  **57→33/672**; Sombra **312→336 poses novas**; sombra
  790→814 sprites; zips 92 partes/8.659 (sem parte
  nova); fatorPoseSo14 1.1818f; preload só sombra;
  cópia de estilos sem duplicar. Corrigido no caminho:
  fator do Mushi (mu14) tinha sumido da cadeia de
  fatores e o do Piu duplicado; restaurado Mu14→So14.
- 3DS 0.407.0: 24/24 em atlas novo `extra_sombra8`
  (rgba5551, frames 1826–1849, tokens FR_XS8_00..23,
  dono 6), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 3577 entradas/43.001.684
  bytes, sha256 `094e186504a7…`. Clips
  genéricos/vizinhos declarados no manifesto-3ds.json
  (agachar/entrada/max/dash frente esgotados: vizinhos
  apanhar agachado/passo/teleporte/super/treva/garra3
  declarados).
- R36S 2.295.0: 24/24 `POSE_XSO14_*` com PNG próprio em
  sombra (NPOSE 1206→1230, TEX_MAX 1481→1505, BASE_B
  1135→1159, pose só-Sombra ch=11), token trocado em
  clip genérico/vizinho declarado (esquiva esgotado:
  teleporte no rolamento), canvas/âncora da pose-base.
  Corrigido no caminho: define VERSAO tinha ficado
  2.294.0 com pinos em 2.295.0 (154 falhas), igualado.

## Ressalvas
Braços definidos em algumas; aura/energia roxa grande
em especial/super/MAX; franja verde leve na fumaça do
teleporte; garra semicerrada em algumas; empurrão_prep
lê guarda; recuo_volta ereto; voltas leem guarda;
canvas-base baixo no R36S em garra baixa/rasteira
volta, teleporte e recuo (pose encaixada no molde);
ativas em slot sem `hit=` (completam preparação/volta,
não o impacto). Blend restante 33/672.

## Testes host (não é aparelho)
Frente (`testar_triplo14_sombra.py`, FALHAS 0, inclui
blend 33 contado), idempotência (remapear/empacotar/
atlas reaplicados sem mudança), 3DS `check_syntax.sh`
OK, R36S `make teste` headless **OK**. Mobile sem
Java/Gradle local, captura Robolectric não rodada;
contato das aplicadas (não é captura do jogo) em
`capturas-reais/triplo14-sombra-2026-12-28/`.
Host não é aparelho.

Está em 70%, faltam 30%. Nada subido, sem CI. Jhonatan fora.

## Próximo
Rafael/Gil/Jão/PV triplo14 no mesmo método, um por vez;
vereditos dele, voz gravada, foto do Jhonatan, aparelho
real e zerar conferindo; subida em bloco só quando ele
mandar.
