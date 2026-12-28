# Triplo11 Piu — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `p11_*` do Piu nos golpes registrados na
auditoria de movimentação/fluidez (beat final, chute
aéreo, chute rodado, esforço, rasteira, recuo
tropeçando, rodado curto, rodado esforçado, rodado
forte, soco aéreo, soco baixo e soco esforçado — meio
e saída de cada um), 4 folhas chroma magenta 1600×800
3×2 da opção C + contato triplo8, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo
ainda. Azul detalhado, boné azul-branco pra trás,
camiseta/jeans azuis, cordão dourado reto centrado
nas poses em pé, rap, magro, proporção do Darkness,
sem pato/microfone/notas. Folhas geradas da referência
aprovada, **não é desenho à mão literal nem igual ao
vídeo**.

## Aplicação
- Mobile 0.397.0/code460: canvas 520, pés na base, cada
  pose substituindo slot blend `p_b_*` sem `hit=` do clip
  do golpe, ticks/hitboxes/dano intactos. Blend Piu
  **306→282/942**; Piu **240→264 poses novas**; piu
  751→775 sprites; zips 82 partes/7.819;
  fatorPoseP1120261227 1.1818f; preload só piu; Sombra
  sem duplicar.
- 3DS 0.372.0: 24/24 em atlas novo `extra_piu4`
  (rgba5551, frames 986–1009, tokens FR_XP4_00..23, dono
  3), só no par solo/seleção, fallback equivalente, sem
  apagar nada; gfx.zip 2702 entradas/34502555 bytes,
  sha256 `0a9e67739fa2…`. Clips vizinhos declarados:
  beat final no SUPER, chutes aéreos/soco aéreo no
  PULAR, chute rodado/rasteira no CHUTE, esforço/soco
  esforçado no SOCO, recuo no DASH_TRAS, rodado curto
  no RIMA, rodado esforçado no PANDEIRO, rodado forte
  no TROMPETE, soco baixo no AGACHAR.
- R36S 2.260.0: 24/24 `POSE_XP11_*` com PNG próprio em
  piu (NPOSE 366→390, TEX_MAX 569→593 pior par
  Darkness390+203, BASE_B 295→319, pose só-Piu
  ch=3/9), token trocado em clip próprio/vizinho
  declarado, canvas/âncora da pose-base. Extras fora
  dos zips de sprites, igual às levas anteriores
  (subida em bloco inclui os PNG soltos).

## Ressalvas
Braços definidos em algumas; cordão nem sempre reto
nem visível (beat_final_meio/esforço/socos de perfil);
`recuo_tropecando_meio` lê queda com olhos arregalados;
`chute_rodado_saida` de costas com cordão perto da
boca; `soco_baixo_meio` lê soco médio agachado;
`rodado_curto_meio` aéreo; saídas leem guarda; poses
ativas em slot sem `hit=` (o quadro do golpe em si
segue o de antes — a pose nova completa o meio/saída
do movimento, não o impacto). Blend restante 282/942.
Defeito pré-existente achado e **não** mexido nesta
rodada: no 3DS o carregamento do `extraAlex4`
(triplo11 Alex) carrega `extra_nuscas3` com o tamanho
do alex4, então o atlas do Alex nunca residente cai no
fallback equivalente.

## Testes host (todos exit 0)
Frente (`testar_triplo11_piu.py`, FALHAS 0, inclui
blend 282), idempotência (remapear/atlas/empacotar
reaplicados sem mudança), 3DS check_syntax OK, R36S
`make teste` headless **OK** (pinos TEX_MAX/NPOSE/
cache da pior dupla atualizados; 5 falhas de pino
corrigidas na rodada), Mobile captura real
Robolectric BUILD SUCCESSFUL (Darkness × Piu na Usina
+ seleção grade 11 com Sombra bloqueado, capturas em
`capturas-reais/triplo11-piu-2026-12-27/`; contato não
é captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Mushi nova leva nos golpes registrados, no mesmo
método; depois os demais, um por vez.
