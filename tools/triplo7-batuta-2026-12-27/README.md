# Triplo 7 do Batuta — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `bt7_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, dash
  frente, virar, freada, ombrada/onda/sísmico/chute pesado/
  soco pesado prep, especial saída), 4 folhas chroma verde
  1600×800 3×2 da folha D + contato triplo6, conferidas uma
  a uma, nenhuma descartada: barbudo, fade, alargador, braço
  tatuado, regata/bermuda cargo pretas, pulseiras de cravo,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas: taunt
  aponta; tonto olhos em espiral; rolamento bola; esquiva lê
  recuo; MAX aura roxa grande; freada poeira esverdeada;
  onda palmas abertas; chute joelho alto; soco pesado prep
  em slot meio do clip; poses ativas em slot sem `hit=`.
- Mobile 0.315.0/code378: cada `bt7_*` substitui slot blend
  `v_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **421→397/904**, Batuta 192→**216 poses
  novas distintas**, zips 73 partes/6.907 (rodolpho 723),
  fatorPoseBt7Batuta20261227 1.1818f, preload só rodolpho
  (Sombra sem duplicar).
- 3DS 0.291.0: **0/24 aplicadas** — atlas var/meio/f do
  Batuta esgotado desde o triplo6 (precedente Sombra
  triplo5), precisa atlas novo em frente própria, declarado.
  gfx.zip inalterado, sem tocar levas anteriores nem
  tick/caixa.
- R36S 2.192.0: **24/24** em slot variante livre (rodolpho
  segue 187 PNG, ch=1), fit no canvas do slot, pés na base,
  sem LARG novo, 154 pinos de versão, zips rodolpho parte1/2
  remontados. Ressalva: vitória/virar/freada em slot
  aproximado (especial25_b/dash3_b/agachar2_b), poses largas
  menores no slot (rolamento/levantar/ombrada).
- Testes host (não é aparelho): frente
  `testar_triplo7_batuta.py` FALHAS 0; paridade R36S
  idempotente (reaplicar sem divergência, backups em
  `backups/r36s-slots/`); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real Robolectric
  BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo7-batuta-2026-12-27/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  397/904 só no Batuta), atlas novo do Batuta no 3DS,
  voz gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
