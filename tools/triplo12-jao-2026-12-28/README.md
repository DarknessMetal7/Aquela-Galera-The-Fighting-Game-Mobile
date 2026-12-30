# Triplo12 Jão — 2026-12-28 (local, sem subir, não pronto)

24 poses novas `j12_*` do Jão Sequela, preparação e volta dos
golpes (soco, soco baixo, soco aéreo, chute, chute aéreo,
rasteira, empurrão CD, especial, forte, frente, recuo, super),
4 folhas chroma magenta 1600×800 3×2 da direção aprovada
2026-12-24 + contato triplo11, conferidas uma a uma,
**nenhuma descartada**, sem aprovação do Guigo ainda. Rosto
magro/alongado, barba curta rala + cavanhaque, brinco, gorro
xadrez preto/branco, camiseta branca geek, jeans azul, magro
braços finos, proporção igual aos demais sem desproporção.
Folhas geradas da direção aprovada, **não é desenho à mão
literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.413.0/code476: canvas 520, pés na base, cada pose
  substituindo slot blend `j2_b_*` sem `hit=`, ticks/hitboxes/
  dano intactos. Blend Jão **274→250/942**; Jão **264→288
  poses novas**; joao 562→586 sprites; zips 87 partes/8.203;
  fatorPoseJ1220261228 1.1818f; preload só joao; Sombra sem
  duplicar. Vizinhos declarados: soco prep/volta no FORTE e
  soco_aereo prep/volta no PULAR (clips do golpe sem blend
  livre).
- 3DS 0.388.0: 24/24 em atlas novo `extra_jao5` (rgba5551,
  frames 1370–1393, tokens FR_XJ5_00..23, dono 7), só no par
  solo/seleção, fallback equivalente, sem apagar nada;
  gfx.zip 3102 entradas/38233293 bytes, sha256
  `a6f0a31aec98…`. Clips genéricos/vizinhos declarados no
  manifesto-3ds.json (especial/super no CLIP_SUPER_TICK_Q,
  frente no CLIP_JAO_CORRER_TICK_Q).
- R36S 2.276.0: 24/24 `POSE_XJ12_*` com PNG próprio em
  joao-sequela (NPOSE 750→774, TEX_MAX 977→1001 pior par
  774+227, BASE_B 679→703, pose só-Jão ch=6), token trocado
  em clip genérico/vizinho declarado (soco/empurrão no
  VIRAR_GUARDA, soco_aereo no APANHAR_AEREO, chute_aereo_volta
  no POUSO, recuo_volta no VIRAR — genéricos esgotados),
  canvas/âncora da pose-base. Extras fora dos zips de sprites,
  igual às levas anteriores.

## Ressalvas
Braços definidos em algumas; `soco_baixo_prep` lê soco aéreo
ativo e `soco_baixo_volta` lê soco baixo ativo (ordem da
folha); `empurrao_prep` palmas abertas atrás; `recuo_prep` lê
avanço; especial/super com aura roxa grande; voltas leem
guarda; `super_volta` em pé relaxado mais alto (462px);
ativas em slot sem `hit=` (o quadro do golpe em si segue o de
antes — a pose nova completa a preparação/volta do movimento,
não o impacto). Blend restante 250/942.

## Testes host (não é aparelho)
Frente (`testar_triplo12_jao.py`, FALHAS 0, inclui blend 250),
idempotência (remapear/empacotar/atlas reaplicados sem
mudança), 3DS `check_syntax.sh` OK, R36S `make teste` headless
**OK**. Mobile sem Java/Gradle local; contato das aplicadas
(não é captura do jogo) em
`capturas-reais/triplo12-jao-2026-12-28/contato-jao-j12-aplicadas.png`.
Host não é aparelho. Nada subido, sem CI. Jhonatan fora.

## Próximo
PV triplo12 no mesmo método; depois recálculo da porcentagem
pela conversa principal.
