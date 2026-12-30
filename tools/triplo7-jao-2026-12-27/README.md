# Triplo 7 do Jão — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `j7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  prep, soco prep, chute prep, empurrão CD prep, recuo
  prep, forte prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo6,
  conferidas uma a uma, nenhuma descartada: rosto
  magro/alongado, barba curta rala + cavanhaque, brinco,
  gorro xadrez preto/branco, camiseta branca geek, jeans
  azul, magro braços finos, proporção do Darkness. Folha
  gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: braços definidos; taunt aponta
  dedo; tonto mãos na cabeça; andar-trás lê guarda;
  rolamento bola rosto escondido; esquiva lê recuo; cair
  horizontal; MAX aura roxa nos pés; virar de costas;
  freada sem poeira lê recuo; empurrão prep lê avanço
  agachado; forte costas parciais; dash frente em slot do
  clip correr (sem blend livre); poses ativas em slot sem
  `hit=`.
- Mobile 0.334.0/code397: cada `j7_*` substitui slot
  blend `j2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **362→338/918**,
  Jão 192→**216 poses novas distintas**, 490→514
  sprites, zips 76 partes/7.363,
  fatorPoseJ7Jao20261227 1.1818f, preload só joao
  (Sombra sem duplicar).
- 3DS 0.316.0: **0/24 aplicadas** — joao_f esgotado
  (82/82 com backup de levas anteriores), precisa atlas
  novo em frente própria, declarado; gfx.zip inalterado.
- R36S 2.213.0: 24/24 em slot variante livre
  (joao-sequela segue 187 PNG, ch=6), fit no canvas
  sem LARG novo, 154 pinos de versão trocados, zips
  joao-sequela parte1/2/3 remontados. Ressalva: poses
  largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_jao.py` FALHAS 0; paridade
  idempotente (reaplicação sem regravados novos); 3DS
  check_syntax OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-jao-2026-12-27/` (Darkness ×
  Jão na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  338/918 só no Jão), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado
  do Guigo, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
