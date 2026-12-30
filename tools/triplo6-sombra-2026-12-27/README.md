# Triplo 6 do Sombra — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so6_*` das famílias fracas (bloquear
  agachado, impacto guarda agachado, virar agachado,
  pouso agachado, entrar guarda, sair guarda, subir,
  descer, dash frente, pré-pulo, andar início, andar
  fim, virar defesa, descer defesa, subir defesa,
  entrar guarda agachado, sair guarda agachado, pouso
  andar, pouso corrida, corrida início, corrida início
  parado, sair guarda passo, virar corrida, tonto), 4
  folhas chroma verde 1600×800 3×2 da folha D aprovada +
  contato triplo5, conferidas uma a uma, nenhuma
  descartada: capuz roxo rasgado, rosto vazio, olhos
  vermelhos, garras abertas, proporção do Darkness, sem
  texto do que copiou. Folha gerada, não desenho à mão
  literal, sem aprovação do Guigo ainda. Ressalvas:
  bloquear manto escudo sem garras; impacto lê guarda;
  virar manto espiral; subir/descer vizinhos; dash/pouso
  aéreo; sair guarda relaxado; tonto rosto parcial;
  poses ativas em slot sem `hit=`.
- Mobile 0.320.0/code383: cada `so6_*` substitui slot
  blend `s2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **203→179/672**,
  Sombra 168→**192 poses novas distintas**, 646→670
  sprites, zips 73 partes/7.027,
  fatorPoseSo6Sombra20261227 1.1818f, preload só sombra
  (cópia sem duplicar).
- 3DS 0.297.0: **24/24 aplicadas** em atlas novo
  `extra_sombra2` (rgba5551, frames 370-393, só no par
  solo/seleção igual extra_sombra, fallback equivalente
  original, token trocado em quadro sem hitbox do clip
  semântico, ticks/caixas intactos; stub
  `tools/stubs/extra_sombra2_t3x.h` pro check_syntax).
  gfx.zip 2.054 entradas/28.019.378 bytes, sha256
  `eabd3f5c…`, pinos de remontar_gfx atualizados.
  Medida real de heap/tex3ds do atlas novo só no
  aparelho.
- R36S 2.198.0: 24/24 em slot variante livre (sombra
  segue 187 PNG, ch=11), LARG 517→527 (sombra 84→94),
  154 pinos de versão trocados + pinos LARG/sombra do
  autoteste atualizados após 1 falha. Ressalva: dash
  slot pequeno canvas alargado até 1,43×.
- Testes host (não é aparelho): frente
  `testar_triplo6_sombra.py` FALHAS 0; paridade 3DS/R36S
  idempotente (0 regravados); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL
  (oponente Sombra bloqueado na seleção, captura
  Darkness × Batuta).
- Capturas reais host conferidas em
  `capturas-reais/triplo6-sombra-2026-12-27/` (luta na
  Usina PRIMEIRO GOLPE, HUD/retratos sem caixa preta;
  seleção grade 11, Sombra bloqueado; contato não é
  captura).
- Falta: triplo integral aprovado um a um (blend ainda
  179/672 só no Sombra), atlas novo 3DS pras poses sem
  slot dos demais, voz gravada, foto boa do Jhonatan,
  veredito lado a lado, decisão tamanho Mobile,
  subida/CI quando ele mandar, aparelho real. Pacote
  Projetos atualizado, não aplicado.
