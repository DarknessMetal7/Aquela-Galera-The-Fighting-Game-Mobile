# Triplo 5 do Batuta — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido, sem CI.

- 24 poses novas `k_*` das famílias fracas (tonto, andar-trás, virar,
  rolar, K.O./derrota, entrada, vitória, onda gigante, punho sísmico),
  4 folhas chroma verde 1600×800 3×2 da folha D + contato triplo4,
  conferidas uma a uma, nenhuma descartada: barba cheia, fade,
  alargador, braço tatuado, regata/bermuda cargo pretas, pulseiras de
  cravo, proporção do Darkness. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas: virar_meio_perfil/
  vitoria_costas de costas, rolar_meio_costas bola sem rosto,
  onda_disparo palmas abertas, poses ativas em slot sem `hit=`.
- Mobile 0.284.0/code347: cada `k_*` substitui slot blend `v_b_*` sem
  `hit=` do clip semântico, ticks/hitboxes/save intactos, blend
  **469→445/904**, Batuta 144→**168 poses novas distintas**, 651→675
  sprites, zips 64 partes/6.163, fatorPoseKB20261226 1.1818f, preload
  só rodolpho (Sombra copiando lê a pasta rodolpho, sem duplicar).
- 3DS 0.260.0: slots derivados livres `batuta_f00-f17/f19-f24`
  (f18 ocupado; semântica aproximada declarada), sem tocar levas
  anteriores nem ticks/caixas; gfx.zip 1.962 entradas/29.642.042
  bytes, sha256 `31eacd55…`.
- R36S 2.161.0: slots livres da família (rodolpho segue 187 PNG);
  bases andar/cair/cair2/levantar/taunt/vitoria restauradas e poses
  movidas pra variantes livres (bloquear_e/agachar_e/correr_d/
  taunt2_b/taunt2_c/correr_e) porque os pinos de corpo/taunt-vitória
  quebraram — corrigido, headless verde; LARG 251→259, 154 pinos.
  Ressalva: ko em slot bloquear_e/agachar_e.
- Testes host (não é aparelho): frente `testar_triplo5_batuta.py`
  FALHAS 0; paridade 3DS/R36S idempotente (0 regravados); 3DS
  check_syntax + remontar_gfx OK; R36S `make teste` headless OK;
  Mobile comprovação Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-batuta-2026-12-26/` (contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda maioria:
  445/904 só no Batuta), voz gravada, foto boa do Jhonatan, veredito
  lado a lado, decisão tamanho Mobile, subida/CI quando ele mandar,
  aparelho real. Pacote Projetos atualizado, não aplicado.
