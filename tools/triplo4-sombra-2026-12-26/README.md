# Triplo 4 do Sombra — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so4_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar aéreo, tonto, andar-trás, dash
  frente, dash trás, virar, virar agachado, pouso, pouso
  agachado, entrar guarda, sair guarda agachado, subir,
  descer, pré-pulo, idle, apanhar, esquiva, correr, pular
  descendo), 4 folhas chroma verde 1600×800 3×2 da folha
  D aprovada + contato triplo3, conferidas uma a uma,
  nenhuma descartada: capuz roxo rasgado, rosto vazio,
  olhos vermelhos, garras abertas, proporção do Darkness,
  sem texto do que copiou. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  dash_tras aéreo inclinado; virar manto girando;
  esquiva manto em espiral; apanhar costas parciais;
  andar_tras sem blend no clip próprio, slot andar
  declarado; poses ativas em slot sem `hit=`.
- Mobile 0.298.0/code361: cada `so4_*` substitui slot
  blend `s2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **251→227/672**,
  Sombra 120→**144 poses novas distintas**, 598→622
  sprites, zips 66 partes/6.499,
  fatorPoseSo4Sombra20261226 1.1818f, preload só sombra
  (cópia sem duplicar).
- 3DS 0.274.0: **17/24 aplicadas** em slot derivado livre
  f152-f158/f169-f178 (semântica aproximada declarada);
  **7 sem slot** (descer, pré-pulo, idle, apanhar,
  esquiva, correr, pular descendo) — atlas var/meio/f do
  Sombra esgotado, precisa slot/atlas novo numa frente
  própria. gfx.zip 1.962 entradas/27.630.796 bytes,
  sha256 `23cc9a46…`, pinos de remontar_gfx atualizados.
- R36S 2.175.0: slots variante livres (sombra segue 187
  PNG, ch=11), bases intactas, LARG 369→377 (sombra
  63→71), 156 pinos de versão trocados. Ressalva: slot
  pequeno cair/pouso (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo4_sombra.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-sombra-2026-12-26/` (contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  227/672 só no Sombra), atlas/slot novo no 3DS pras 7
  poses, voz gravada, foto boa do Jhonatan, veredito lado
  a lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
