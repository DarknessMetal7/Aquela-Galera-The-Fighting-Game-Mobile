# Triplo 4 do Mushi — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `mu4_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar aéreo, palma judô prep, palma
  baixa, palma aérea descendo, projeção prep, queda pesada
  prep, contra-ataque saída, dash trás, dash frente,
  virar, virar agachado, pouso, pouso agachado, entrar
  guarda, sair guarda, subir, descer, pré-pulo, idle
  quicando), 4 folhas chroma magenta 1600×800 3×2 da
  folha E aprovada + contato triplo3, conferidas uma a
  uma, nenhuma descartada: cabelo cacheado escuro,
  bigode/cavanhaque pequeno, camiseta vermelha lisa,
  cargo cinza-escuro, tênis azul, proporção do Darkness,
  sem avental/raio azul. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  bloquear/contra/subir com punhos fechados; impacto
  guarda cabeça pra trás; apanhar aéreo boca aberta;
  dash trás e pré-pulo aéreos; virar costas parciais;
  virar agachado/pouso agachado vizinhos mão no chão;
  dash frente e pré-pulo sem blend no clip próprio, slot
  corrida início/pular início declarado; poses ativas em
  slot sem `hit=`.
- Mobile 0.297.0/code360: cada `mu4_*` substitui slot
  blend `m2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **329→305/888**,
  Mushi 120→**144 poses novas distintas**, 630→654
  sprites do Mushi, zips 66 partes/6.475 (parte nova
  sprites-mushi-parte7), fatorPoseMu4Mushi20261226
  1.1818f, preload só mushi (Sombra copia lendo a pasta
  mushi, sem duplicar).
- 3DS 0.273.0: slots var/meio livres 9+3 + derivado
  mushi_f60-f71 (semântica aproximada declarada), sem
  tocar levas anteriores nem ticks/caixas; gfx.zip 1.962
  entradas/27.871.123 bytes, sha256 `4cab2ad4…`, pinos de
  remontar_gfx atualizados. Ressalva: palma_baixa canvas
  alargado 1,954×.
- R36S 2.174.0: slots variante livres (mushi segue 187
  PNG, ch=4), bases intactas, LARG 363→369, 154 pinos
  de versão trocados, pino do autoteste poses largas 369.
  Ressalva: palma_aerea/queda_pesada em slot pequeno
  (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo4_mushi.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pino LARG 363→369); Mobile captura real host
  BUILD SUCCESSFUL (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-mushi-2026-12-26/` (contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  305/888 só no Mushi), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
