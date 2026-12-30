# Triplo 4 do Piu — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `p4_*` das famílias fracas (bloquear,
  bloquear agachado, agachar, impacto guarda, impacto
  guarda agachado, apanhar aéreo, soco esforçado prep,
  soco baixo, soco aéreo descendo, rodado esforçado prep,
  chute rodado prep, beat final saída, dash trás, dash
  frente, virar, virar agachado, pouso, pouso agachado,
  entrar guarda, sair guarda, subir, descer, pré-pulo,
  idle quicando), 4 folhas chroma magenta 1600×800 3×2 da
  opção C aprovada + contato triplo3, conferidas uma a
  uma, nenhuma descartada: magro, boné azul-branco pra
  trás, camiseta/jeans azuis, cordão dourado reto
  centrado nas poses em pé, proporção do Darkness, sem
  pato/microfone/notas. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  impacto guarda braços altos; soco baixo lê soco médio;
  rodado esforçado prep agachado aéreo; beat final palmas
  abertas; dash trás aéreo inclinado; virar costas
  parciais; virar agachado lê rasteira; sair guarda braços
  baixos; subir/descer vizinhos; poses ativas em slot sem
  `hit=`.
- Mobile 0.296.0/code359: cada `p4_*` substitui slot blend
  `p_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **436→412/918**, Piu 120→**144 poses
  novas distintas**, 631→655 sprites do Piu, zips 65
  partes/6.451 (parte nova sprites-piu-parte7),
  fatorPoseP4Piu20261226 1.1818f, preload só piu (Sombra
  copia lendo a pasta piu, sem duplicar).
- 3DS 0.272.0: slots var/meio livres 8+3 + derivado
  piu_f55/f60-f71 (semântica aproximada declarada), sem
  tocar levas anteriores nem ticks/caixas; gfx.zip 1.962
  entradas/28.101.461 bytes, sha256 `3147d869…`, pinos de
  remontar_gfx atualizados.
- R36S 2.173.0: slots variante livres (piu segue 187 PNG,
  ch=3), bases intactas, LARG 352→363, pinos de versão
  trocados, pino do autoteste poses largas 363. Ressalva:
  agachar/descer em slot pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo4_piu.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (após
  atualizar pino LARG 352→363); Mobile captura real host
  BUILD SUCCESSFUL (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo4-piu-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  412/918 só no Piu), voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile, subida/CI
  quando ele mandar, aparelho real. Pacote Projetos
  atualizado, não aplicado.
