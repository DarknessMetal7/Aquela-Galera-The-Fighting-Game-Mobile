# Triplo 4 do Rafael — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `rf4_*` das famílias fracas (entrada, taunt,
  vitória, tonto, derrota, andar, andar-trás, correr, pular,
  rolamento, esquiva, cair, levantar, rec aérea, MAX, chute,
  rasteira, empurrão, especial, forte, único, frente, recuo,
  super), 4 folhas chroma magenta 1600×800 3×2 da direção
  aprovada 2026-12-24 + contato triplo3, conferidas uma a
  uma, nenhuma descartada: magro braços finos, topo
  descolorido, bigode fino + faixa no queixo, piercing, faixa
  vermelha na cintura, bêbado cambaleando, proporção do
  Darkness. Folha gerada, não desenho à mão literal, sem
  aprovação do Guigo ainda. Ressalvas: taunt aponta dedo;
  vitória sorriso largo; tonto olhos em espiral; rolamento lê
  agachar mão no chão; esquiva lê agachar; rec_aerea lê
  pulo; empurrão palmas abertas; único chute altíssimo;
  franja rosa leve; poses ativas em slot sem `hit=`.
- Mobile 0.299.0/code362: cada `rf4_*` substitui slot blend
  `r2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **462→438/918**, Rafael 120→**144 poses
  novas distintas**, 418→442 sprites, zips 66 partes/6.523,
  fatorPoseRf4Rafael20261226 1.1818f, preload só rafael
  (Sombra sem duplicar).
- 3DS 0.275.0: slots var livres 23 + derivado f36
  (semântica aproximada declarada), gfx.zip 1.962
  entradas/27.559.308 bytes, sha256 `f0676c96…`, pinos de
  remontar_gfx atualizados. Ressalva: especial/forte/único/
  frente canvas alargado até 1,819×.
- R36S 2.176.0: slots variante livres (rafael-nazario segue
  187 PNG, ch=8), LARG 377→384, 155 pinos de versão
  trocados. Ressalva: levantar/empurrão em slot pequeno.
- Testes host (não é aparelho): frente
  `testar_triplo4_rafael.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (pino LARG
  377→384 corrigido após 1 falha); Mobile captura real
  Robolectric BUILD SUCCESSFUL (compila o MainActivity real;
  1ª tentativa com oponente 8 = Jhonatan fora, refeita com
  9 = Rafael).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-rafael-2026-12-26/` (Darkness ×
  Rafael na Usina, HUD/retratos sem caixa preta; seleção
  grade 11 com Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  438/918 só no Rafael), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
