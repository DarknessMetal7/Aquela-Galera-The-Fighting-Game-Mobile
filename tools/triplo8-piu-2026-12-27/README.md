# Triplo 8 do Piu — 2026-12-27 (local, sem subir)

Está em 64%, faltam 36% (recalculado em 2026-12-27 08:37;
a tarefa desta rodada ainda citava 60%/40%). Gate fechado,
Jhonatan fora. Nada subido, sem CI.

- 24 poses novas `p8_*` das famílias fracas (esquiva,
  tonto, cair, rolamento saída, andar-trás, taunt, MAX,
  vitória, chute rodado saída, rasteira saída, chute
  aéreo saída, empurrão CD saída, rodado curto saída,
  rodado forte prep, beat final prep, levantar, rodado
  esforçado saída, recuo tropeçando saída, rec aérea,
  derrota, soco aéreo saída, impacto guarda, bloquear,
  agachar), 4 folhas chroma magenta 1600×800 3×2 da
  opção C aprovada + contato triplo7, conferidas uma a
  uma, nenhuma descartada: magro, boné azul-branco pra
  trás, camiseta/jeans azuis, cordão dourado reto
  centrado nas poses em pé, proporção do Darkness, sem
  pato/microfone/notas. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  braços definidos; taunt aponta dedo; vitória olhos
  fechados; MAX aura azul grande; chute rodado saída lê
  corrida; beat final prep lê guarda quicando; recuo lê
  apanhar; derrota deitado horizontal; impacto/agachar
  rosto escondido; bloquear braços altos; poses ativas
  em slot sem `hit=`.
- Mobile 0.340.0/code403: cada `p8_*` substitui slot
  blend `p_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **340→316/918**,
  Piu 216→**240 poses novas distintas**, 727→751 sprites
  do Piu, zips 79 partes/7.507 (parte nova
  sprites-piu-parte8), fatorPoseP8Piu20261227 1.1818f,
  preload só piu (Sombra sem duplicar).
- 3DS 0.327.0: **0/24 aplicadas** — piu_f esgotado,
  precisa atlas novo em frente própria, declarado;
  gfx.zip inalterado.
- R36S 2.220.0: 24/24 em slot variante da família (piu
  segue 187 PNG, ch=3), fit no canvas do slot sem LARG
  novo, 154 pinos de versão trocados, zips piu parte1/2
  remontados. Ressalva: poses largas menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo8_piu.py` FALHAS 0; paridade R36S
  idempotente (md5 igual); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-piu-2026-12-27/` (Darkness ×
  Piu na Usina; seleção grade 11, Sombra bloqueado;
  contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  316/918 só no Piu), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado,
  não aplicado.
