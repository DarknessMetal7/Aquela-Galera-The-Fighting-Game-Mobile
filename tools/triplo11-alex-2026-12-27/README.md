# Triplo11 Alex — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `a11_*` do Alex nos golpes registrados na
auditoria de movimentação/fluidez (avanço baixo, avanço
baixo forte, avanço rápido, corte costas, sumiço costas,
sumiço curto, soco baixo, soco preciso, chute baixo,
rasteira, chute aéreo e empurrão CD — meio e saída de
cada um), 4 folhas chroma magenta 1600×800 3×2 da opção
D + contato triplo8, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Careca,
bandana azul royal, camiseta preta, cargo azul royal,
munhequeiras pretas, não musculoso, proporção do
Darkness, sem paletó/chapéu/jaqueta/gravata/chama.
Folhas geradas da referência aprovada, **não é desenho
à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.396.0/code459: canvas 520, pés na base, cada
  pose substituindo slot blend `a_b_*` sem `hit=` do clip
  do golpe, ticks/hitboxes/dano intactos. Blend Alex
  **361→337/942**; Alex **240→264 poses novas**; alex
  756→780 sprites; zips 82 partes/7.795;
  fatorPoseA1120261227 1.1818f; preload só alex; Sombra
  sem duplicar.
- 3DS 0.371.0: 24/24 em atlas novo `extra_alex4`
  (rgba5551, frames 962–985, tokens FR_XA4_00..23, dono
  5), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 2677 entradas/34269531 bytes,
  sha256 `580d94118967…`. Clips vizinhos declarados:
  avanços no AVANCO, corte no COSTAS, sumiços no SUMICO,
  soco baixo no AGACHAR, preciso/empurrão no SOCO,
  chute baixo/rasteira no CHUTE, aéreo no PULAR.
- R36S 2.259.0: 24/24 `POSE_XA11_*` com PNG próprio em
  alex (NPOSE 342→366, TEX_MAX 522→569 pior par
  Darkness366+Alex203, BASE_B 271→295, pose só-Alex
  ch=5/9), token trocado em clip próprio/vizinho
  declarado (avanços/corte/sumiços no COSTAS), canvas/
  âncora da pose-base. Extras fora dos zips de sprites,
  igual às levas anteriores (subida em bloco inclui os
  PNG soltos).

## Ressalvas
Braços definidos em algumas; sorriso largo; rastros
azuis nos avanços e roxos nos sumiços; corte com arco
azul grande; empurrão palmas abertas com brilho;
`chute_baixo_meio` lê chute alto; saídas leem guarda;
poses ativas em slot sem `hit=` (o quadro do golpe em
si segue o de antes — a pose nova completa o meio/saída
do movimento, não o impacto). Blend restante 337/942.

## Testes host (todos exit 0)
Frente (`testar_triplo11_alex.py`, FALHAS 0, inclui
blend 337), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS check_syntax OK, R36S
`make teste` headless **OK** (pinos TEX_MAX/NPOSE/
preload/cache da pior dupla Darkness+Alex atualizados),
Mobile captura real Robolectric BUILD SUCCESSFUL
(Darkness × Alex na Usina, PRIMEIRO GOLPE + seleção
grade 11 com Sombra bloqueado, capturas em
`capturas-reais/triplo11-alex-2026-12-27/`; contato não
é captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Piu nova leva nos golpes registrados, no mesmo método;
depois Mushi e os demais, um por vez.
