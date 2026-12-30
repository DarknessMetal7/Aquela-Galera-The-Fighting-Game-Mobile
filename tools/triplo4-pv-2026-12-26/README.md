# Triplo 4 do PV — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI. Com esta rodada o triplo4 fecha nos 9
(Darkness/Batuta já triplo5).

- 24 poses novas `pv5_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, chute,
  rasteira, empurrão, especial, forte, único, frente, recuo,
  super), 4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo3, conferidas uma a
  uma, nenhuma descartada: magro sem musculoso excessivo,
  degradê curto, bigode fino, cavanhaque curto, tatuagens,
  corrente dourada, camiseta bege lisa, calça verde escura,
  botas pretas, quicando estilo Joe, proporção do Darkness.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: taunt/vitória sorriso largo;
  rolamento cabeça baixa; esquiva lê agachar; MAX/super aura
  roxa grande; empurrão palmas abertas; único chute
  altíssimo; poses ativas em slot sem `hit=`.
- Mobile 0.302.0/code365: cada `pv5_*` substitui slot blend
  `pv2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **430→406/918**, PV 120→**144 poses
  novas distintas**, 418→442 sprites, zips 67 partes/6.595,
  fatorPosePv5Pv20261226 1.1818f, preload só pv
  (Sombra sem duplicar).
- 3DS 0.278.0: slot derivado f60-f71/f162/f33/f35/f36/f38/
  f41/f42/f47-f51 (semântica aproximada declarada), gfx.zip
  1.962 entradas/27.458.191 bytes, sha256 `973613a9…`,
  pinos de remontar_gfx atualizados. Ressalva: f60-f71 canvas
  baixo, pose entra pequena.
- R36S 2.179.0: slots variante livres (paulo-vitor-pv segue
  187 PNG, ch=10). Ressalva: esquiva/levantar/rasteira em
  slot pequeno.
- Testes host (não é aparelho): frente
  `testar_triplo4_pv.py` FALHAS 0; 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo4-pv-2026-12-26/` (Darkness × PV na
  Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa preta;
  seleção grade 11, Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  406/918 só no PV), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
