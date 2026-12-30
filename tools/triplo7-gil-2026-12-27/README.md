# Triplo 7 do Gil — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `gl7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  prep, soco prep, chute prep, empurrão CD prep, recuo
  prep, forte prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo6,
  conferidas uma a uma, nenhuma descartada: cabelão
  castanho ondulado até os ombros, bigode/cavanhaque/barba
  curta, tatuagens, camiseta cinza-escuro, corrente
  prateada, cargo preta, magro, proporção do Darkness.
  Folha gerada, não desenho à mão literal, sem aprovação
  do Guigo ainda. Ressalvas: braços definidos; cabelo
  voando grande; tonto mãos na cabeça; derrota rosto
  escondido; andar-trás lê andar frente; rolamento bola
  rosto escondido; esquiva lê recuo; MAX aura roxa nos
  pés; freada lê apanhar; dash frente em slot do clip
  correr (sem blend livre); poses ativas em slot sem
  `hit=`.
- Mobile 0.333.0/code396: cada `gl7_*` substitui slot
  blend `g2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **365→341/918**,
  Gil 192→**216 poses novas distintas**, 490→514
  sprites, zips 76 partes/7.339,
  fatorPoseGl7Gil20261227 1.1818f, preload só gil
  (Sombra sem duplicar).
- 3DS 0.315.0: **24/24 aplicadas** em slot derivado
  gil_f livre (30-32/34/37/39/40/43-46/54/57-59/
  159-161/163-168, fit no canvas, semântica aproximada
  declarada). gfx.zip 2.227 entradas/29.676.241 bytes,
  sha256 `43952bc6…`, pinos de remontar_gfx atualizados.
- R36S 2.212.0: 24/24 em slot variante livre
  (gil-marvila segue 187 PNG, ch=9), fit no canvas
  sem LARG novo, 154 pinos de versão trocados, zips
  gil-marvila parte1/2 remontados. Ressalva: poses
  largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_gil.py` FALHAS 0; paridade
  idempotente (md5 igual na reaplicação); 3DS
  check_syntax + remontar_gfx OK; R36S `make teste`
  headless OK; Mobile captura real Robolectric BUILD
  SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-gil-2026-12-27/` (Darkness ×
  Gil na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  341/918 só no Gil), voz gravada, foto boa do
  Jhonatan, veredito lado a lado do Guigo, decisão
  tamanho Mobile, subida/CI quando ele mandar, aparelho
  real. Pacote Projetos atualizado, não aplicado.
