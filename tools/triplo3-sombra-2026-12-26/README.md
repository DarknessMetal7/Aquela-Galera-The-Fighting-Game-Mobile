# Triplo 3 do Sombra — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so3_*` das famílias fracas (vitória,
  esquiva, cair, levantar, rolamento, MAX, taunt, derrota,
  entrada, andar, correr, apanhar aéreo, rec aérea, apanhar,
  bloquear, bloquear agachado, pular, agachar, pouso
  agachado, impacto guarda agachado, sair guarda, entrar
  guarda agachado, dash trás, virar), 4 folhas chroma verde
  1600×800 3×2 da folha D, conferidas uma a uma, nenhuma
  descartada: capuz roxo rasgado, rosto vazio, olhos
  vermelhos, garras abertas, proporção do Darkness, sem
  texto do que copiou. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas: taunt
  garra semicerrada; MAX fumaça com franja verde leve;
  guardas em X vizinhas; impacto guarda agachado lê recuo
  em pé; entrar guarda semi-agachado; virar costas
  parciais.
- Mobile 0.289.0/code352: cada `so3_*` substitui slot blend
  `s2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **275→251/672**, Sombra 96→**120 poses
  novas distintas**, 574→598 sprites, zips 64 partes/6.283,
  fatorPoseSo3Sombra20261226 1.1818f, preload só sombra
  (cópia lê a pasta do copiado, sem duplicar).
- 3DS 0.265.0: slots meio livres 4 (17/18/20/21) + derivado
  f132–f151 (var/meio esgotados; semântica aproximada
  declarada), gfx.zip 1.962 entradas/28.997.008 bytes,
  sha256 `2b564c5b…`, pinos de remontar_gfx atualizados.
  Ressalva: f149/f150 canvas baixo (89/53), pose entra
  pequena no slot.
- R36S 2.166.0: slots variante livres (sombra segue 187 PNG,
  ch=11), bases intactas, LARG 296→307 (sombra 52→63),
  155 pinos de versão trocados, pino do autoteste de poses
  largas atualizado. Ressalva: cair/levantar/agachar15 em
  slot pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_sombra.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (1ª rodada
  pegou pino antigo de poses largas 52, corrigido pra 63 e
  verde); Mobile captura real host BUILD SUCCESSFUL
  (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-sombra-2026-12-26/` (luta na Usina
  Darkness × Batuta, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção com Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  251/672 só no Sombra), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
