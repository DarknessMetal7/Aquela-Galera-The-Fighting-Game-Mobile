# Triplo 5 do Darkness — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido,
sem CI (decisão do Guigo: continuar local, subir depois).

- 24 poses novas de luta `z_*` das famílias mais fracas
  (tonto, andar-trás, virar, rolar, K.O./derrota, entrada,
  vitória, rekka2, rekka3, chute baixo de verdade — buraco
  aberto desde a triplo4), folhas chroma verde 1600×800 grade
  3×2 da opção D + contato triplo4, conferidas uma a uma,
  nenhuma descartada: magrinho, cabelão cacheado roxo,
  bigode+cavanhaque, lápis nos olhos, garras sempre abertas.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ordem da folha4 ajustada ao que saiu
  (chute baixo prep/extensão antes da recuperação rekka3).
  Ressalvas: andar_tras_passo_longo mão perto do queixo
  enrolada; virar_meio_perfil/vitoria_costas_casaco costas
  parciais; rolar_meio_costas bola sem rosto;
  vitoria_ajoelhado cabelo cobre o rosto; poses ativas
  (rekka/chute) em slot sem `hit=` pela regra da leva.
- Mobile 0.283.0/code346: cada `z_*` substitui um slot blend
  `w_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **510→486/952**, Darkness 144→**168 poses
  novas distintas**, 634→658 sprites, zips 64 partes/6.139,
  `fatorPoseZ20261226` 1.1818f, preload só no guigo (Sombra
  copiando lê a pasta guigo, sem duplicar).
- 3DS 0.259.0: slots derivados livres `darkness_f00-f23`
  (var/meio livres = 0; semântica aproximada declarada), sem
  tocar levas t/x/y/k/h nem ticks/caixas; gfx.zip 1.962
  entradas/29.626.874 bytes, sha256 `1f823e1f…`.
- R36S 2.160.0: slots da família (guigo segue 187 PNG);
  taunt/vitória/soco base restaurados e poses movidas pra
  variantes livres (bloquear2_b/cair2_b/cair2_c/correr2_b/
  correr3_b/dash4_c) porque os pinos antigos de largura
  quebraram — corrigido e headless verde; LARG 250→251,
  154 pinos. Ressalva: slot `cair` pequeno (185×78).
- Testes host (não é aparelho): frente `testar_triplo5.py`
  FALHAS 0; 3DS check_syntax + remontar_gfx OK; R36S
  `make teste` headless OK; Mobile comprovação Robolectric
  (ver abaixo).
- Capturas reais de host conferidas: ver pasta
  `capturas-reais/triplo5-darkness-2026-12-26/` (contato das
  aplicadas não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  maioria: 486/952 só no Darkness), voz gravada, foto boa
  do Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
