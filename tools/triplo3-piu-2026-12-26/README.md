# Triplo 3 do Piu — 2026-12-26 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `p3_*` das famílias fracas (andar-trás,
  esquiva, cair, tonto, vitória, rodado curto, levantar,
  derrota, rolamento, recuo, rodado forte, esforço, MAX,
  beat final, rec aérea, correr, taunt, entrada, rasteira,
  chute aéreo, apanhar, bloquear, empurrão, chute rodado),
  4 folhas chroma magenta 1600×800 3×2 da opção C + contato
  triplo2, conferidas uma a uma, nenhuma descartada: magro,
  boné azul-branco pra trás, camiseta/jeans azuis, cordão
  dourado reto centrado nas poses em pé, proporção do
  Darkness, sem pato/microfone. Folha gerada, não desenho à
  mão literal, sem aprovação do Guigo ainda. Ressalvas:
  notas roxas após despill; cair/recuo aéreos; rolamento
  bola sem rosto; esforço faíscas; MAX notas grandes;
  entrada aponta; rasteira lê agachar; chute aéreo joelho
  dobrado; apanhar cordão balança; chute rodado costas
  parciais; poses ativas em slot sem `hit=`.
- Mobile 0.287.0/code350: cada `p3_*` substitui slot blend
  `p_b_*` sem `hit=` do clip semântico, ticks/hitboxes/save
  intactos, blend **460→436/918**, Piu 96→**120 poses novas
  distintas**, 607→631 sprites, zips 64 partes/6.235,
  fatorPoseP3Piu20261226 1.1818f, preload só piu (Sombra
  copiando lê a pasta piu, sem duplicar).
- 3DS 0.263.0: slots var/meio livres 12+12 (restam 8 var +
  3 meio; semântica aproximada declarada), sem tocar levas
  anteriores nem ticks/caixas; gfx.zip 1.962 entradas/
  29.415.272 bytes, sha256 `4e19280b…`, pinos de
  remontar_gfx atualizados.
- R36S 2.164.0: slots variante livres (piu segue 187 PNG,
  ch=3), bases intactas, LARG 280→292, 155 pinos de versão
  trocados. Ressalva: levantar/rasteira/bloquear em slot
  pequeno (escala do molde).
- Testes host (não é aparelho): frente
  `testar_triplo3_piu.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK (pino LARG
  280→292 atualizado); Mobile captura real host BUILD
  SUCCESSFUL (compila o MainActivity real).
- Capturas reais host conferidas em
  `capturas-reais/triplo3-piu-2026-12-26/` (contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  maioria: 436/918 só no Piu), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
