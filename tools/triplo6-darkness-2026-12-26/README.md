# Triplo 6 do Darkness — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `q_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto guarda
  agachado, apanhar, apanhar aéreo, esquiva, rec aérea, dash
  trás, pouso agachado, pouso, entrar guarda, sair guarda,
  entrar guarda agachado, sair guarda agachado, subir,
  descer, pré-pulo, idle, garra baixa prep, rasteira, garra
  recuo, especial prep), 4 folhas chroma verde 1600×800 3×2
  da opção D + contato triplo5, conferidas uma a uma,
  nenhuma descartada: magrinho, cabelão cacheado roxo,
  bigode+cavanhaque, lápis nos olhos, garras sempre abertas.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: bloquear/impacto rosto escondido;
  agachar mão no chão; rec aérea cabeça pra baixo; dash
  trás aéreo inclinado; pré-pulo cabelo no rosto; rasteira
  perna esticada; poses ativas em slot sem `hit=`.
- Mobile 0.303.0/code366: cada `q_*` substitui slot blend
  `w_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **486→462/952**, Darkness 168→**192 poses
  novas distintas**, 658→682 sprites, zips 67 partes/6.619,
  fatorPoseQ20261226 1.1818f, preload só guigo (Sombra sem
  duplicar).
- 3DS 0.279.0: slot derivado darkness_f24-f37/f39-f45/f48/
  f50/f51 (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.510.317 bytes, sha256 `16905dc8…`, pinos de
  remontar_gfx atualizados. Ressalva: rasteira/garra baixa
  canvas alargado até 1,975×.
- R36S 2.180.0: slot livre da família/base semântica (guigo
  segue 187 PNG, ch=0), LARG 396→398, 155 pinos. Ressalva:
  idle/soco15 base restaurados (pinos de proporção), poses
  q_idle/q_garra_baixa em variante correr_e/agachar_e.
- Testes host (não é aparelho): frente `testar_triplo6.py`
  FALHAS 0; paridade 3DS/R36S idempotente (0 regravados);
  3DS check_syntax + remontar_gfx OK; R36S `make teste`
  headless OK; Mobile captura real Robolectric BUILD
  SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-darkness-2026-12-26/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  462/952 só no Darkness), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
