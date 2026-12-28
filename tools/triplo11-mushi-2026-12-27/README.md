# Triplo11 Mushi — 2026-12-27 (local, sem subir, não pronto)

**Correção primeiro:** defeito achado na rodada Piu — no 3DS o
carregamento do `extraAlex4` (triplo11 Alex) carregava
`extra_nuscas3` com o tamanho do alex4, então o atlas do Alex
nunca ficava residente e caía no fallback equivalente.
Conferidos os 90 `carregarAtlas` do main.c: só esse divergia
(dado/tamanho/var). Corrigido para
`extraAlex4=carregarAtlas(extra_alex4_t3x, extra_alex4_t3x_size)`
com condição/liberação no extraAlex4; depois da correção,
0 divergentes.

24 poses novas `mu11_*` do Mushi nos golpes registrados na
auditoria de movimentação/fluidez (avanço agarrão x3, judô
longe x4, postura recuo x4, palma judô x3, chute judô x2,
palma aérea x2, palma baixa x2, contra-ataque, projeção,
queda pesada e rasteira judô — meio/esticada/saída/
recuperação), 4 folhas chroma magenta 1600x800 3x2 da opção
E + contato triplo8, conferidas uma a uma, **nenhuma
descartada**, sem aprovação do Guigo ainda. Camiseta vermelha
lisa, cargo cinza-escuro, tênis azul, cabelo cacheado escuro,
bigode/cavanhaque pequeno, judô, proporção do Darkness, sem
avental/raio azul. Folhas geradas da referência aprovada,
**não é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.398.0/code461: canvas 520, pés na base, cada pose
  substituindo slot blend `m2_b_*` sem `hit=` do clip do golpe
  (palma judô no vizinho Empurrão CD, clip próprio sem blend),
  ticks/hitboxes/dano intactos. Blend Mushi **209->185/912**;
  Mushi **240->264 poses novas**; mushi 750->774 sprites; zips
  82 partes/7.843; fatorPoseMu1120261227 1.1818f; preload só
  mushi; Sombra sem duplicar.
- 3DS 0.373.0: 24/24 em atlas novo `extra_mushi3` (rgba5551,
  frames 1010-1033, tokens FR_XM3_00..23, dono 4), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 2727 entradas/34756197 bytes, sha256
  `9707c1ed8e71…`. Clips vizinhos declarados: avanço/judô
  longe/contra no AGARRAO, postura no POSTURA, palmas no
  SOCO, chute/rasteira no CHUTE, palma aérea no PULAR,
  projeção no ARREMESSO, queda no QUEDA_PEND.
- R36S 2.261.0: 24/24 `POSE_XMU11_*` com PNG próprio em mushi
  (NPOSE 390->414, TEX_MAX 593->617 pior par Darkness414+203,
  BASE_B 319->343, pose só-Mushi ch=4/9), token trocado em
  clip próprio/vizinho declarado, canvas/âncora da pose-base.
  Extras fora dos zips de sprites, igual às levas anteriores
  (subida em bloco inclui os PNG soltos).

## Ressalvas
Braços definidos em algumas; postura recuo lê empurrão/guarda
(não recuo); chute_judo_meio alto, lê estendido;
projecao_saida com dedos apontando pra baixo;
rasteira_judo_saida ajoelhado; saídas leem guarda; poses
ativas em slot sem `hit=` (o quadro do golpe em si segue o de
antes — a pose nova completa meio/saída do movimento, não o
impacto). Blend restante 185/912.

## Testes host (todos exit 0)
Frente (`testar_triplo11_mushi.py`, FALHAS 0, inclui blend
185 e extraAlex4 corrigido), idempotência (remapear/atlas/
empacotar reaplicados sem mudança), 3DS check_syntax OK,
R36S `make teste` headless **OK** (pinos TEX_MAX/NPOSE/cache
e conta Mushi 179->203 atualizados), Mobile captura real
Robolectric BUILD SUCCESSFUL (Darkness x Mushi na Usina +
seleção grade 11 com Sombra bloqueado, capturas em
`capturas-reais/triplo11-mushi-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora.
Espaços não atualizados (só nos 100%, como ele pediu).
Nada subido, sem CI.

## Próximo
Sombra nova leva nos golpes registrados, no mesmo método;
depois os demais, um por vez.
