# Triplo 4 do Gil — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `gl4_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, chute,
  rasteira, empurrão, especial, forte, único, frente, recuo,
  super), 4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo3, conferidas uma a
  uma, nenhuma descartada: cabelão castanho ondulado até os
  ombros, bigode/cavanhaque, tatuagens, camiseta cinza-escuro,
  corrente prateada, cargo preta, magro, proporção do
  Darkness. Folha gerada, não desenho à mão literal, sem
  aprovação do Guigo ainda. Ressalvas: taunt palma aberta;
  vitória sorriso largo; rolamento cabeça baixa; MAX/super
  aura roxa grande; empurrão palmas abertas; único chute
  altíssimo; franja rosa leve; poses ativas em slot sem `hit=`.
- Mobile 0.300.0/code363: cada `gl4_*` substitui slot blend
  `g2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **437→413/918**, Gil 120→**144 poses
  novas distintas**, 418→442 sprites, zips 66 partes/6.547,
  fatorPoseGl4Gil20261226 1.1818f, preload só gil
  (Sombra sem duplicar).
- 3DS 0.276.0: slots var livres 23 + derivado f36
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.541.386 bytes, sha256 `290b2e19…`, pinos de
  remontar_gfx atualizados. Ressalva: especial/único
  canvas alargado até 1,908×.
- R36S 2.177.0: slots variante livres (gil-marvila segue
  187 PNG, ch=9), LARG 384→391, 156 pinos de versão
  trocados. Ressalva: levantar/rasteira em slot pequeno.
- Testes host (não é aparelho): frente
  `testar_triplo4_gil.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo4-gil-2026-12-26/` (Darkness ×
  Gil na Usina, HUD/retratos sem caixa preta; contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  413/918 só no Gil), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
