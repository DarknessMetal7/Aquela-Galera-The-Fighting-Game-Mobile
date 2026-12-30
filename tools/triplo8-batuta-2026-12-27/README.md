# Triplo 8 do Batuta — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `bt8_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  agachado, apanhar, apanhar aéreo, soco baixo prep,
  rasteira, dash trás, virar agachado, pouso, pouso
  agachado, entrar/sair guarda, subir, descer, pré-pulo,
  corrida início, andar início/fim, recuo guarda, agarrão
  prep, empurrão CD prep), 4 folhas chroma verde
  1600×800 3×2 da folha D + contato triplo7, conferidas uma
  a uma, nenhuma descartada: barbudo, fade, alargador, braço
  tatuado, regata/bermuda cargo pretas, pulseiras de cravo,
  proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas: braços
  definidos; apanhar dente rangendo; dash trás lê avanço
  aéreo; virar costas parcial; sair guarda relaxado;
  subir/descer vizinhos; pré-pulo em slot do clip pular
  (clip pré-pulo sem blend); agarrão/empurrão palmas
  abertas; poses ativas em slot sem `hit=`.
- Mobile 0.326.0/code389: cada `bt8_*` substitui slot blend
  `v_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **397→373/904**, Batuta 216→**240 poses
  novas distintas**, zips 75 partes/7.171 (rodolpho 747,
  parte nova sprites-rodolpho-parte8),
  fatorPoseBt8Batuta20261227 1.1818f, preload só rodolpho
  (Sombra sem duplicar).
- 3DS 0.305.0: **0/24 aplicadas** — atlas var/meio/f/extra
  do Batuta esgotado, precisa atlas novo em frente própria,
  declarado. gfx.zip inalterado, sem tocar levas anteriores
  nem tick/caixa.
- R36S 2.205.0: **24/24** em slot variante livre (rodolpho
  segue 187 PNG, ch=1), fit no canvas do slot, pés na base,
  sem LARG novo, 154 pinos de versão, zips rodolpho parte1/2
  remontados (114+73). Ressalva: poses largas menores no
  slot (apanhar aéreo/rasteira/subir).
- Testes host (não é aparelho): frente
  `testar_triplo8_batuta.py` FALHAS 0; paridade R36S
  idempotente (reaplicar sem divergência, backups em
  `backups/r36s-slots/`); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real Robolectric
  BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-batuta-2026-12-27/` (Darkness ×
  Batuta na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  373/904 só no Batuta), atlas novo do Batuta no 3DS,
  voz gravada, foto boa do Jhonatan, veredito lado a lado,
  decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
