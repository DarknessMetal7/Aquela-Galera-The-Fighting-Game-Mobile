# Triplo 6 do Batuta — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `bt6_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto guarda
  agachado, apanhar, apanhar aéreo, esquiva, rec aérea, dash
  trás, pouso agachado, pouso, entrar guarda, sair guarda,
  entrar guarda agachado, sair guarda agachado, subir,
  descer, pré-pulo, idle, soco baixo prep, rasteira prep,
  recuo guarda, especial prep), 4 folhas chroma verde
  1600×800 3×2 da folha D + contato triplo5, conferidas uma
  a uma, nenhuma descartada: barbudo, fade, alargador, braço
  tatuado, regata/bermuda cargo pretas, pulseiras de cravo,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  bloquear/impacto rosto escondido; agachar/pouso/rasteira
  mão no chão; esquiva lê queda sentada; rec aérea cabeça
  pra baixo; dash trás inclinado; sair guarda braços baixos;
  especial aura roxa; poses ativas em slot sem `hit=`.
- Mobile 0.304.0/code367: cada `bt6_*` substitui slot blend
  `v_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **445→421/904**, Batuta 168→**192 poses
  novas distintas**, 675→699 sprites, zips 67 partes/6.643,
  fatorPoseBt6Batuta20261226 1.1818f, preload só rodolpho
  (Sombra sem duplicar).
- 3DS 0.280.0: **20/24 aplicadas** em slot derivado
  batuta_f25-f29/f33/f35/f38/f60-f71 (semântica aproximada
  declarada); atlas esgotado — soco_baixo/rasteira/recuo/
  especial sem slot, frente de atlas novo. gfx.zip 1.962
  entradas/27.344.936 bytes, sha256 `8ac67d19…`, pinos de
  remontar_gfx atualizados. Ressalva: esquiva canvas
  alargado 2,2×.
- R36S 2.181.0: 24/24 em slot livre (rodolpho segue 187
  PNG, ch=1), LARG 398→401, 154 pinos. Bases pinadas
  bloquear/bloquear2/agachar2/andar/hit2 restauradas após
  4 falhas do autoteste, poses movidas pra variante livre
  (tonto2_c/agachar2_c/correr3_b/cair2/hit15).
- Testes host (não é aparelho): frente
  `testar_triplo6_batuta.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo6-batuta-2026-12-26/` (Darkness ×
  Batuta na Usina, HUD/retratos sem caixa preta; seleção
  grade 11, Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  421/904 só no Batuta), atlas novo do Batuta no 3DS
  (4 poses), voz gravada, foto boa do Jhonatan, veredito
  lado a lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
