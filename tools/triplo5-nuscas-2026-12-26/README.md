# Triplo 5 do Nuscas — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `n5_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, chute
  rodado prep, rasteira, empurrão, giro avançando, chute
  rodado forte, giro samambaia total, giro troca de lado, giro
  recuo, soco giratório prep), 4 folhas chroma magenta
  1600×800 3×2 da folha D + contato triplo4, conferidas uma
  a uma, nenhuma descartada: cabelo cacheado escuro, barba
  cheia, camiseta verde-oliva, cargo preta, tênis preto/branco,
  magro, proporção do Darkness, sem casaco/touca/computador.
  Folha gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: taunt aponta dedo; vitória sorriso
  largo; tonto espirais; rolamento cabeça baixa; cair/rec
  aérea aéreos; MAX/giros aura verde grande; empurrão palmas
  abertas; chute forte/troca de lado costas parciais; poses
  ativas em slot sem `hit=`.
- Mobile 0.305.0/code368: cada `n5_*` substitui slot blend
  `u_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **470→446/918**, Nuscas 144→**168 poses
  novas distintas**, 654→678 sprites, zips 68 partes/6.667
  (parte nova sprites-nuscas-parte8), fatorPoseN5Nuscas20261226
  1.1818f, preload só nuscas (Sombra sem duplicar).
- 3DS 0.281.0: 24/24 em slot derivado nuscas_f00-f23 livre
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.428.238 bytes, sha256 `d6f80def…`, pinos de
  remontar_gfx atualizados. Ressalva: MAX/rasteira/giro
  canvas alargado até 1,80×.
- R36S 2.182.0: 24/24 em slot variante livre (nuscas segue
  187 PNG, ch=2), LARG 401→413, 154 pinos de versão
  trocados. Ressalva: giro samambaia total em slot pequeno
  agachar_e; rec aérea/giros canvas alargado.
- Testes host (não é aparelho): frente
  `testar_triplo5_nuscas.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK; Mobile
  captura real Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo5-nuscas-2026-12-26/` (Darkness ×
  Nuscas na Usina, PRIMEIRO GOLPE, HUD/retratos sem caixa
  preta; seleção grade 11 com Nuscas e Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  446/918 só no Nuscas), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
