# Triplo 8 do Sombra — 2026-12-27 (local, sem subir)

Está em 64%, faltam 36%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so8_*` das famílias fracas (esquiva,
  taunt, vitória, MAX, entrada, andar, correr, pular,
  apanhar, apanhar aéreo, bloquear, bloquear agachado,
  cair, levantar, rolamento, rec aérea, virar defesa,
  freada, pouso corrida, pouso agachado, impacto guarda,
  derrota, sair guarda, entrar guarda agachado), 4 folhas
  chroma verde 1600×800 3×2 da folha D aprovada + contato
  triplo7, conferidas uma a uma, nenhuma descartada:
  capuz roxo rasgado, rosto vazio, olhos vermelhos,
  garras abertas, proporção do Darkness, sem texto do
  que copiou. Folha gerada, não desenho à mão literal,
  sem aprovação do Guigo ainda. Ressalvas: braços
  definidos; MAX aura roxa nos pés; freada lê deslize
  baixo; derrota horizontal no chão; sombra no chão em
  algumas; poses ativas em slot sem `hit=`.
- Mobile 0.342.0/code405: cada `so8_*` substitui slot
  blend `s2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **155→131/672**,
  Sombra 216→**240 poses novas distintas**, 694→718
  sprites, zips 80 partes/7.555 (parte10 do sombra
  cresceu), fatorPoseSo8Sombra20261227 1.1818f, preload
  só sombra (cópia sem duplicar).
- 3DS 0.331.0: **24/24 aplicadas** em atlas novo
  `extra_sombra4` (rgba5551, frames 722–745, só no par
  solo/seleção, fallback equivalente original, token
  trocado em quadro sem hitbox do clip semântico — virar
  defesa no CLIP_VIRAR_ANDAR_Q e freada no
  CLIP_DARK_SKID_TICK_Q, clips genéricos esgotados,
  declarado; ticks/caixas intactos; stub
  `tools/stubs/extra_sombra4_t3x.h` pro check_syntax;
  desenharSombraSpriteInt ganhou ramo frame>=722).
  gfx.zip 2.427 entradas/31.706.992 bytes, sha256
  `c1d897fb…`, pinos de remontar_gfx atualizados.
  Medida real de heap/tex3ds do atlas novo só no
  aparelho.
- R36S 2.222.0: 24/24 em slot variante da família
  (sombra segue 187 PNG, ch=11), fit no canvas do slot
  sem LARG novo, 154 pinos de versão trocados, zips
  sombra parte1/2/3 remontados. Ressalva: poses largas
  menores no slot.
- Testes host (não é aparelho): frente
  `testar_triplo8_sombra.py` FALHAS 0; paridade
  idempotente (atlas extra_sombra4 já aplicado, R36S
  reaplicado sem mudança de versão); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL
  (oponente Sombra bloqueado na seleção, captura
  Darkness × Batuta).
- Capturas reais host conferidas em
  `capturas-reais/triplo8-sombra-2026-12-27/` (luta na
  Usina PRIMEIRO GOLPE, seleção grade 11 Sombra
  bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  131/672 só no Sombra), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
