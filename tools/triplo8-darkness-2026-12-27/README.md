# Triplo 8 do Darkness — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `s_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  agachado, apanhar, apanhar aéreo, garra baixa prep,
  rasteira, dash trás, virar agachado, pouso, pouso
  agachado, entrar/sair guarda, subir, descer, pré-pulo,
  corrida início, andar início/fim, teleporte, rekka1 prep,
  empurrão CD prep), 4 folhas chroma verde 1600×800 3×2 da
  opção D + contato triplo7, conferidas uma a uma, nenhuma
  descartada: magrinho, cabelão cacheado roxo, bigode+
  cavanhaque, lápis nos olhos, garras sempre abertas. Folha
  gerada, não desenho à mão literal, sem aprovação do Guigo
  ainda. Ressalvas: braços definidos em algumas; dash trás
  aéreo inclinado; teleporte rosto escondido; sair guarda
  relaxado; subir lê agachar parcial; poses ativas em slot
  sem `hit=`.
- Mobile 0.325.0/code388: cada `s_*` substitui slot blend
  `w_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **438→414/952**, Darkness 216→**240
  poses novas distintas**, 706→730 sprites guigo, zips 74
  partes/7.147, fatorPoseS20261227 1.1818f, preload só
  guigo (Sombra sem duplicar).
- 3DS 0.303.0: **0/24 aplicadas** — atlas darkness
  var/meio/f esgotado, sem slot livre; as 24 ficam pra
  frente de atlas novo, declarado. gfx.zip inalterado.
- R36S 2.203.0: **0/24 aplicadas** — sem slot livre
  utilizável (bases idle/soco/taunt/vitória preservadas
  pelos pinos); as 24 ficam pra frente de atlas novo
  (POSE_XS), declarado. 154 pinos de versão trocados.
- Testes host (não é aparelho): frente
  `testar_triplo8.py` FALHAS 0; 3DS check_syntax OK;
  R36S `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-darkness-2026-12-27/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  414/952 só no Darkness), atlas novo 3DS/R36S pras 24
  poses sem slot, voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
