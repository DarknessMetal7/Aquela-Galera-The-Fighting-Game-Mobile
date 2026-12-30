# Triplo 3 do Alex — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a3_*` das famílias fracas (tonto, cair,
  andar-trás, esquiva, sumiço curto, avanço baixo forte,
  vitória, entrada, levantar, empurrão, derrota, rolamento,
  taunt, MAX, rasteira, chute baixo, chute aéreo, sumiço
  costas, rec aérea, soco aéreo, avanço baixo, correr,
  andar, apanhar aéreo), 4 folhas chroma magenta 1600×800
  3×2 da folha D + contato triplo2, conferidas uma a uma,
  nenhuma descartada: careca, bandana azul royal, camiseta
  preta, cargo azul royal, não musculoso, proporção do
  Darkness, sem paletó/chapéu/jaqueta/gravata/chama. Folha
  gerada, não desenho à mão literal, sem aprovação do Guigo
  ainda. Ressalvas: tonto olhos em espiral; andar trás
  aéreo ponta do pé; sumiço aura grande roxa-azul; empurrão
  recua lê empurrão; taunt riso largo; MAX arco grande;
  chute baixo lê chute médio; rolamento cabeça no chão;
  poses ativas em slot sem `hit=`.
- Mobile 0.286.0/code349: cada `a3_*` substitui slot blend
  `a_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **509→485/918**, Alex 96→**120 poses
  novas distintas**, 612→636 sprites, zips 64 partes/6.211,
  fatorPoseA3Alex20261226 1.1818f, preload só alex (Sombra
  copiando lê a pasta alex, sem duplicar).
- 3DS 0.262.0: slots var/meio livres 12+12 (restam 9 var +
  2 meio; semântica aproximada declarada), sem tocar levas
  anteriores nem ticks/caixas; 1 canvas alargado 1,647×;
  gfx.zip 1.962 entradas/29.522.538 bytes, sha256
  `65aa9f5b…`, pinos de remontar_gfx atualizados.
- R36S 2.163.0: slots variante livres (alex segue 187 PNG,
  ch=5), bases intactas, LARG 266→280, 154 pinos de versão
  trocados. Ressalva: cair_b/levantar25_b em slot pequeno
  (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_alex.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real host BUILD SUCCESSFUL (compila o
  MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-alex-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  maioria: 485/918 só no Alex), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
