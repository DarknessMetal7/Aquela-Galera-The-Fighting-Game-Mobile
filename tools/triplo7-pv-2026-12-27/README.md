# Triplo 7 do PV — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI. Com esta rodada o triplo7 fecha nos 9
(Darkness/Batuta já triplo8).

- 24 poses novas `pv8_*` das famílias fracas (entrada,
  taunt, vitória, tonto, derrota, andar, andar-trás,
  correr, pular, rolamento, esquiva, cair, levantar,
  rec aérea, MAX, dash frente, virar, freada, rasteira
  prep, soco prep, chute prep, empurrão CD prep, recuo
  prep, forte prep), 4 folhas chroma magenta 1600×800 3×2
  da direção aprovada 2026-12-24 + contato triplo6,
  conferidas uma a uma, nenhuma descartada: magro sem
  musculoso excessivo, degradê curto, bigode fino,
  cavanhaque curto, tatuagens, corrente dourada, camiseta
  bege lisa, calça verde escura, botas pretas, quicando
  estilo Joe, proporção do Darkness. Folha gerada, não
  desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: taunt aponta dedo sorriso largo; tonto mãos
  na cabeça; andar-trás lê guarda; rolamento bola rosto
  parcial; esquiva lê cair trás; cair horizontal; MAX
  chamas douradas nos pés; virar costas parciais; freada
  lê corrida; empurrão prep lê soco prep; recuo
  inclinado; dash frente em slot do clip correr (sem
  blend livre); poses ativas em slot sem `hit=`.
- Mobile 0.335.0/code398: cada `pv8_*` substitui slot
  blend `pv2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **358→334/918**,
  PV 192→**216 poses novas distintas**, 490→514
  sprites, zips 76 partes/7.387,
  fatorPosePv8Pv20261227 1.1818f, preload só pv
  (Sombra sem duplicar).
- 3DS 0.318.0: 24/24 em slot derivado pv_f livre
  (f30-f59/f159-f168, fit no canvas, semântica
  aproximada declarada); gfx.zip 2.252
  entradas/29.931.189 bytes, sha256 `ba0ae993…`, pinos de
  remontar_gfx atualizados.
- R36S 2.214.0: 24/24 em slot variante livre
  (paulo-vitor-pv segue 187 PNG, ch=10), fit no canvas
  sem LARG novo, 154 pinos de versão trocados, zips
  paulo-vitor-pv parte1/2 remontados. Ressalva: poses
  largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_pv.py` FALHAS 0; paridade idempotente
  (reaplicação sem regravados novos); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-pv-2026-12-27/` (Darkness × PV
  na Usina, PRIMEIRO GOLPE/CONTRA-ATAQUE, Darkness em
  flash de impacto, HUD/retratos sem caixa preta;
  seleção grade 11 com Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  334/918 só no PV), voz gravada, foto boa do Jhonatan,
  veredito lado a lado do Guigo, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
