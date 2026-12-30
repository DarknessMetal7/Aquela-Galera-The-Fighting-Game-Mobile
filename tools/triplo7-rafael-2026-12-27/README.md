# Triplo 7 do Rafael — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `rf7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  prep, soco cambaleio prep, chute cambaleio prep,
  empurrão CD prep, recuo cambaleio prep, forte prep),
  4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo6, conferidas uma
  a uma, nenhuma descartada: magro braços finos, topo
  descolorido, bigode fino + faixa no queixo, piercing,
  faixa vermelha na cintura, bêbado cambaleando,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  taunt aponta dedo; MAX aura vermelha nos pés;
  rolamento bola; cair/rec horizontais; virar costas
  parciais; freada aérea; empurrão palmas abertas;
  dash frente em slot do clip correr (sem blend livre);
  poses ativas em slot sem `hit=`.
- Mobile 0.332.0/code395: cada `rf7_*` substitui slot
  blend `r2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **390→366/918**,
  Rafael 192→**216 poses novas distintas**, 490→514
  sprites, zips 76 partes/7.315,
  fatorPoseRf7Rafael20261227 1.1818f, preload só rafael
  (Sombra sem duplicar).
- 3DS 0.314.0: **24/24 aplicadas** em slot derivado
  rafael_f livre (30-32/34/37/39/40/43-46/54/57-59/
  159-161/163-168, fit no canvas, semântica aproximada
  declarada). gfx.zip 2.227 entradas/29.644.456 bytes,
  sha256 `e41ee447…`, pinos de remontar_gfx atualizados.
- R36S 2.211.0: 24/24 em slot variante livre
  (rafael-nazario segue 187 PNG, ch=8), fit no canvas
  sem LARG novo, 154 pinos de versão trocados, zips
  rafael-nazario parte1/2 remontados. Ressalva: poses
  largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_rafael.py` FALHAS 0; paridade
  idempotente (md5 igual na reaplicação); 3DS
  check_syntax + remontar_gfx OK; R36S `make teste`
  headless OK; Mobile captura real Robolectric BUILD
  SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-rafael-2026-12-27/` (Darkness ×
  Rafael na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  366/918 só no Rafael), voz gravada, foto boa do
  Jhonatan, veredito lado a lado do Guigo, decisão
  tamanho Mobile, subida/CI quando ele mandar, aparelho
  real. Pacote Projetos atualizado, não aplicado.
