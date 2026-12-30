# Triplo 8 do Nuscas — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `n8_*` das famílias fracas (esquiva, tonto,
  cair, rolamento saída, andar-trás, taunt, MAX, vitória,
  giro muda lado prep, rasteira saída, chute aéreo saída,
  empurrão CD saída, giro troca lado prep, chute rodado
  forte prep, giro samambaia total prep, levantar, giro
  avançando saída, giro recuo saída, rec aérea, derrota,
  soco aéreo saída, impacto guarda, bloquear, agachar),
  4 folhas chroma magenta 1600×800 3×2 da folha D + contato
  triplo7, conferidas uma a uma, nenhuma descartada: cabelo
  cacheado escuro, barba cheia, camiseta verde-oliva, cargo
  preta, tênis preto/branco, magro, proporção do Darkness,
  sem casaco/touca/computador. Folha gerada, não desenho à
  mão literal, sem aprovação do Guigo ainda. Ressalvas:
  braços definidos, taunt aceno palma aberta, vitória
  sorriso largo, cair/derrota horizontais, MAX aura verde
  nos pés, rec aérea braços abertos, impacto inclinado
  trás, bloquear aéreo leve; poses ativas em slot sem
  `hit=`.
- Mobile 0.338.0/code401: cada `n8_*` substitui slot blend
  `u_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **398→374/918**, Nuscas 216→**240 poses
  novas distintas**, 726→750 sprites, zips 77 partes/7.459,
  fatorPoseN8Nuscas20261227 1.1818f, preload só nuscas
  (Sombra sem duplicar).
- 3DS 0.323.0: **0/24 aplicadas** — atlas nuscas_f esgotado
  82/82, precisa atlas novo em frente própria, declarado;
  gfx.zip inalterado.
- R36S 2.218.0: 24/24 em slot variante da família (nuscas
  segue 187 PNG, ch=2), fit no canvas do slot sem LARG
  novo, 154 pinos de versão trocados, zips nuscas
  parte1/2/3 remontados. Ressalva: poses largas menores
  no slot.
- Testes host (não é aparelho): frente
  `testar_triplo8_nuscas.py` FALHAS 0; paridade R36S
  idempotente (md5 igual); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-nuscas-2026-12-27/` (Darkness ×
  Nuscas na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  374/918 só no Nuscas), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
