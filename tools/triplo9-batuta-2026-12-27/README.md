# Triplo 9 do Batuta — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `bt9_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, virar
  defesa, freada, ombrada prep, onda prep, sísmico prep,
  chute pesado prep, soco pesado prep, especial prep, recuo
  saída), 4 folhas chroma verde 1600×800 3×2 da folha D +
  contato triplo8, conferidas uma a uma, nenhuma descartada:
  barbudo, fade, alargador, braço tatuado, regata/bermuda
  cargo pretas, pulseiras de cravo, proporção do Darkness.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: braços definidos; taunt palma
  aberta; vitória sorriso; tonto mãos na cabeça; derrota
  rosto escondido; andar-trás lê andar frente; rolamento
  bola rosto escondido; esquiva lê recuo; cair horizontal;
  MAX aura roxa nos pés; virar costas parcial; freada
  poeira marrom/esverdeada; especial brilho roxo; poses
  ativas em slot sem `hit=`; onda prep em slot do fim do
  clip (único blend livre).
- Mobile 0.337.0/code400: cada `bt9_*` substitui slot blend
  `v_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **373→349/904**, Batuta 240→**264 poses
  novas distintas**, zips 77 partes/7.435 (rodolpho 771),
  fatorPoseBt9Batuta20261227 1.1818f, preload só rodolpho
  (Sombra sem duplicar).
- 3DS 0.321.0: **0/24 aplicadas** — atlas var/meio/f/extra
  do Batuta esgotado, precisa atlas novo em frente própria,
  declarado. gfx.zip inalterado, sem tocar levas anteriores
  nem tick/caixa.
- R36S 2.217.0: **24/24** em slot variante livre (rodolpho
  segue 187 PNG, ch=1), fit no canvas do slot, pés na base,
  sem LARG novo, 154 pinos de versão, zips rodolpho parte1/2
  remontados (114+73). Ressalva: poses largas menores no
  slot (rolamento/cair/freada/ombrada).
- Testes host (não é aparelho): frente
  `testar_triplo9_batuta.py` FALHAS 0; paridade R36S
  idempotente (md5 igual na reaplicação, backups em
  `backups/r36s-slots/`); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real Robolectric
  BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo9-batuta-2026-12-27/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  349/904 só no Batuta), atlas novo do Batuta no 3DS,
  voz gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
