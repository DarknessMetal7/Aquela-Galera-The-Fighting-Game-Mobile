# Triplo 7 do Alex — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a7_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  prep, avanço rápido prep, sumiço curto prep, sumiço
  costas prep, empurrão CD prep, avanço baixo prep), 4
  folhas chroma magenta 1600×800 3×2 da folha D +
  contato triplo6, conferidas uma a uma, nenhuma
  descartada: careca, bandana azul royal, camiseta preta,
  cargo azul royal, munhequeiras pretas, não musculoso,
  proporção do Darkness, sem paletó/chapéu/jaqueta/
  gravata/chama. Folha gerada, não desenho à mão literal,
  sem aprovação do Guigo ainda. Ressalvas: braços
  definidos, sorriso largo, taunt aponta dedo, tonto lê
  queda trás, rolamento bola, cair horizontal, MAX aura
  azul grande, virar de costas, freada lê queda sentado
  sem poeira, empurrão palmas abertas, avanço baixo mão
  aberta; poses ativas em slot sem `hit=`.
- Mobile 0.328.0/code391: cada `a7_*` substitui slot
  blend `a_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **413→389/918**,
  Alex 192→**216 poses novas distintas**, 708→732
  sprites, zips 75 partes/7.219, fatorPoseA7Alex20261227
  1.1818f, preload só alex (Sombra sem duplicar).
- 3DS 0.308.0: **0/24 aplicadas** — atlas alex_f
  esgotado, sem slot livre; as 24 ficam pra frente de
  atlas novo, declarado. gfx.zip inalterado.
- R36S 2.207.0: 24/24 em slot variante livre (alex segue
  187 PNG, ch=5), fit no canvas do slot sem LARG novo,
  154 pinos de versão trocados, zips alex parte1/2/3
  remontados. Ressalva: poses largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_alex.py` FALHAS 0; paridade R36S
  idempotente (fit a partir do backup); 3DS check_syntax
  OK; R36S `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-alex-2026-12-27/` (Darkness ×
  Alex na Usina, HUD/retratos sem caixa preta; seleção
  grade 11, Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  389/918 só no Alex), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
