# Triplo 4 do Jão — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `j4_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, chute,
  rasteira, empurrão, especial, forte, único, frente, recuo,
  super), 4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo3, conferidas uma a
  uma, nenhuma descartada: rosto magro/alongado, barba curta
  rala + cavanhaque, brinco, gorro xadrez preto/branco,
  camiseta branca geek, jeans azul, magro braços finos,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  taunt/vitória sorriso largo; rolamento cabeça baixa sem
  rosto; esquiva lê agachar; rec aérea lê cair; MAX/super
  aura roxa grande; especial lê chute aéreo; empurrão
  palmas abertas; único chute altíssimo; poses ativas em
  slot sem `hit=`.
- Mobile 0.301.0/code364: cada `j4_*` substitui slot blend
  `j2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **434→410/918**, Jão 120→**144 poses
  novas distintas**, 418→442 sprites, zips 67 partes/6.571,
  fatorPoseJ4Jao20261226 1.1818f, preload só joao
  (Sombra sem duplicar).
- 3DS 0.277.0: slots var livres 8 + derivado
  f60-f71/f162/f33/f35/f36 (semântica aproximada declarada),
  gfx.zip 1.962 entradas/27.470.031 bytes, sha256
  `07a34ea6…`, pinos de remontar_gfx atualizados. Ressalva:
  f60-f71 canvas baixo, pose entra pequena.
- R36S 2.178.0: slots variante livres (joao-sequela segue
  187 PNG, ch=6), LARG 391→396, 154 pinos de versão
  trocados. Ressalva: levantar/rasteira/empurrão em slot
  pequeno.
- Testes host (não é aparelho): frente
  `testar_triplo4_jao.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (assert
  LARG 391→396 corrigido); Mobile captura real Robolectric
  BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo4-jao-2026-12-26/` (Darkness × Jão
  na Usina, HUD/retratos sem caixa preta; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  410/918 só no Jão), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
