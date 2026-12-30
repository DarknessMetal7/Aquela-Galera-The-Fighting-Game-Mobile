# Triplo 6 do Alex — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a6_*` das famílias fracas (idle, bloquear,
  bloquear agachado, agachar, impacto guarda, impacto guarda
  agachado, apanhar, apanhar aéreo, soco baixo, soco aéreo,
  chute aéreo, dash trás, virar, virar agachado, pouso, pouso
  agachado, entrar guarda, sair guarda, subir, descer, dash
  frente, freada, corte costas prep, soco preciso prep), 4
  folhas chroma magenta 1600×800 3×2 da folha D + contato
  triplo5, conferidas uma a uma, nenhuma descartada: careca,
  bandana azul royal, camiseta preta, cargo azul royal,
  munhequeiras pretas, não musculoso, proporção do Darkness,
  sem paletó/chapéu/jaqueta/gravata/chama. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: sorriso largo; impacto com faísca; virar de
  costas; dash frente rastros azuis; freada poeira grande;
  subir mão no chão lê pouso; poses ativas em slot sem
  `hit=`.
- Mobile 0.317.0/code380: cada `a6_*` substitui slot blend
  `a_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **437→413/918**, Alex 168→**192 poses
  novas distintas**, zips 73 partes/6.955,
  fatorPoseA6Alex20261227 1.1818f, preload só alex
  (Sombra sem duplicar).
- 3DS 0.294.0: **17/24 aplicadas** em slot derivado
  alex_f24-f29/f42/f47-f53/f55/f56/f162 livre (semântica
  aproximada declarada); 7 sem slot (sair_guarda, subir,
  descer, dash_frente, freada, corte_costas, soco_preciso)
  ficam pra atlas novo, declarado. gfx.zip 2.029
  entradas/27.820.085 bytes, sha256 `d6ac0e58…`, pinos de
  remontar_gfx atualizados. Ressalva: soco_baixo canvas
  alargado 1,83×.
- R36S 2.195.0: 24/24 em slot variante livre (alex segue
  187 PNG, ch=5), LARG 493→504, 155 pinos de versão
  trocados; pinos de largura soco2 e hit2 do Alex
  atualizados (78→121, 120→135). Ressalva:
  soco_baixo/corte canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo6_alex.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pinos soco2/hit2); Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-alex-2026-12-27/` (Darkness ×
  Alex na Usina; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  413/918 só no Alex), atlas novo 3DS pras 7 sem slot, voz
  gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
