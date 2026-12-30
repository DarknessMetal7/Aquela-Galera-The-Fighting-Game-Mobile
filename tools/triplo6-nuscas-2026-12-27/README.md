# Triplo 6 do Nuscas — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `n6_*` das famílias fracas (idle, bloquear,
  bloquear agachado, agachar, impacto guarda, impacto guarda
  agachado, apanhar, apanhar aéreo, soco baixo, soco aéreo,
  chute aéreo, dash trás, virar, virar agachado, pouso, pouso
  agachado, entrar guarda, sair guarda, subir, descer, dash
  frente, freada, giro muda lado, soco giratório prep), 4
  folhas chroma magenta 1600×800 3×2 da folha D + contato
  triplo5, conferidas uma a uma, nenhuma descartada: cabelo
  cacheado escuro, barba cheia, camiseta verde-oliva, cargo
  preta, tênis preto/branco, magro, proporção do Darkness,
  sem casaco/touca/computador. Folha gerada, não desenho à
  mão literal, sem aprovação do Guigo ainda. Ressalvas:
  impacto/apanhar com faísca, apanhar aéreo de costas,
  chute/giro aura verde grande, dash trás lê corrida, virar
  de costas, subir joelho no chão; poses ativas em slot sem
  `hit=`.
- Mobile 0.316.0/code379: cada `n6_*` substitui slot blend
  `u_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **446→422/918**, Nuscas 168→**192 poses
  novas distintas**, 678→702 sprites, zips 73 partes/6.931,
  fatorPoseN6Nuscas20261227 1.1818f, preload só nuscas
  (Sombra sem duplicar).
- 3DS 0.293.0: **20/24 aplicadas** em slot derivado
  nuscas_f24-f29/f35/f36/f38/f41/f42/f47-f53/f55/f56 livre
  (semântica aproximada declarada); 4 sem slot (dash_frente,
  freada, giro_muda_lado, soco_giratorio_prep) ficam pra
  atlas novo, declarado. gfx.zip 2.029 entradas/27.866.372
  bytes, sha256 `aee1e74f…`, pinos de remontar_gfx
  atualizados. Ressalva: soco_baixo canvas alargado 2,20×.
- R36S 2.194.0: 24/24 em slot variante livre (nuscas segue
  187 PNG, ch=2), LARG 484→493, 155 pinos de versão
  trocados; pinos de largura soco2/taunt2/vitoria2 do Nuscas
  atualizados. Ressalva: soco/freada/giro canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo6_nuscas.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric (ver capturas).
- Capturas reais host conferidas em
  `capturas-reais/triplo6-nuscas-2026-12-27/` (Darkness ×
  Nuscas na Usina; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  422/918 só no Nuscas), atlas novo 3DS pras 4 sem slot, voz
  gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
