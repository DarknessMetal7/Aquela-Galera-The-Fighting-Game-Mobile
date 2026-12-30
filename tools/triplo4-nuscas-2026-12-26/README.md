# Triplo 4 do Nuscas — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `n4_*` das famílias fracas (chute aéreo
  descendo, apanhar aéreo, apanhar, agachar, impacto guarda
  agachado, bloquear, bloquear agachado, soco baixo, impacto
  guarda, pouso agachado, soco aéreo, soco giratório prep,
  dash trás, virar, virar agachado, sair guarda agachado,
  pouso, virar corrida, subir, entrar guarda agachado, descer,
  dash frente, pré-pulo, idle quicando), 4 folhas chroma
  magenta 1600×800 3×2 da folha D + contato triplo3,
  conferidas uma a uma, nenhuma descartada: cabelo cacheado
  escuro, barba cheia, camiseta verde-oliva, cargo preta,
  tênis preto/branco, magro, proporção do Darkness, sem
  casaco/touca/computador. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  impacto_guarda lê recuo aéreo; soco_baixo lê soco em
  avanço; virar de costas; virar_agachado lê rasteira;
  subir/entrar/descer/sair vizinhos; franja rosa leve nas
  samambaias; poses ativas em slot sem `hit=`.
- Mobile 0.294.0/code357: cada `n4_*` substitui slot blend
  `u_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **494→470/918**, Nuscas 120→**144 poses
  novas distintas**, 630→654 sprites, zips 64 partes/6.403,
  fatorPoseN4Nuscas20261226 1.1818f, preload só nuscas
  (Sombra copia lendo a pasta nuscas, sem duplicar).
- 3DS 0.270.0: slots var/meio livres 8+2 + derivado
  nuscas_f60-f71/f162/f33 (semântica aproximada declarada),
  gfx.zip 1.962 entradas/28.603.803 bytes, sha256
  `eb20d54f…`, pinos de remontar_gfx atualizados.
- R36S 2.171.0: slots variante livres (nuscas segue 187 PNG,
  ch=2), bases intactas, LARG 334→340, 155 pinos de versão
  trocados, autoteste poses largas 340. Ressalva:
  agachar/bloquear em slot pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo4_nuscas.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-nuscas-2026-12-26/` (luta na Usina
  Darkness × Batuta, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11 com Nuscas e Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  470/918 só no Nuscas), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
