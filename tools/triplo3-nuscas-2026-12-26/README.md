# Triplo 3 do Nuscas — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada subido, sem CI.

- 24 poses novas `n3_*` das famílias fracas (esquiva, tonto, cair,
  rolamento, andar-trás, taunt, super/giro, vitória, levantar,
  derrota, entrada, virar, giro recuo, chute rodado forte prep),
  4 folhas chroma magenta 1600×800 3×2 da folha D, conferidas uma
  a uma, nenhuma descartada: cabelo cacheado escuro, barba cheia,
  camiseta verde-oliva, cargo preta, tênis preto/branco, magro,
  proporção do Darkness, sem casaco/touca/computador. Folha gerada,
  não desenho à mão literal, sem aprovação do Guigo ainda.
  Ressalvas: esquiva_saida lê guarda agachada; rolamento_entrada
  aéreo encolhido, rolamento_meio/giro_recuo/virar_meio de costas;
  taunt_riso sorriso largo, taunt_chamando mão aberta;
  vitoria_ajoelhado vizinha do levantar_apoio; chute_rodado_forte
  prep aéreo; franja rosa leve nas folhas de samambaia; poses
  ativas em slot sem `hit=`.
- Mobile 0.285.0/code348: cada `n3_*` substitui slot blend `u_b_*`
  sem `hit=` do clip semântico, ticks/hitboxes/save intactos, blend
  **518→494/918**, Nuscas 96→**120 poses novas distintas**,
  606→630 sprites, zips 64 partes/6.187, fatorPoseN3Nuscas20261226
  1.1818f, preload só nuscas (Sombra copiando lê a pasta nuscas,
  sem duplicar).
- 3DS 0.261.0: slots var/meio livres 12+12 (restam 8 var + 2 meio;
  semântica aproximada declarada), sem tocar levas anteriores nem
  ticks/caixas; 3 canvas alargados até 1,318×; gfx.zip 1.962
  entradas/29.623.233 bytes, sha256 `501aff52…`.
- R36S 2.162.0: slots variante livres (nuscas segue 187 PNG),
  bases intactas, LARG 259→266, 154 pinos de versão trocados.
  Ressalva: cair_b/cair_c/levantar25_b em slot pequeno (escala do
  molde).
- Testes host (não é aparelho): frente `testar_triplo3_nuscas.py`
  FALHAS 0; paridade 3DS/R36S idempotente (0 regravados); 3DS
  check_syntax OK; R36S `make teste` headless OK; Mobile captura
  real host (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-nuscas-2026-12-26/` (contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda maioria:
  494/918 só no Nuscas), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI quando
  ele mandar, aparelho real. Pacote Projetos atualizado, não aplicado.
