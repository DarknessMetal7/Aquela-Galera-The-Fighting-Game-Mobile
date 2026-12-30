# Triplo 7 do Sombra — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `so7_*` das famílias fracas (entrada,
  taunt, vitória, MAX, andar, correr, pular, apanhar,
  apanhar aéreo, bloquear, bloquear agachado, agachar,
  cair, levantar, rolamento, esquiva, rec aérea, dash
  trás, virar, freada, pouso, impacto guarda, impacto
  guarda agachado, derrota), 4 folhas chroma verde
  1600×800 3×2 da folha D aprovada + contato triplo6,
  conferidas uma a uma, nenhuma descartada: capuz roxo
  rasgado, rosto vazio, olhos vermelhos, garras abertas,
  proporção do Darkness, sem texto do que copiou. Folha
  gerada, não desenho à mão literal, sem aprovação do
  Guigo ainda. Ressalvas: vitória aponta dedo; MAX aura
  roxa grande; rolamento bola sem olhos; cair horizontal;
  impacto agachado lê agachar; derrota de joelhos cabeça
  baixa; poses ativas em slot sem `hit=`.
- Mobile 0.331.0/code394: cada `so7_*` substitui slot
  blend `s2_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **179→155/672**,
  Sombra 192→**216 poses novas distintas**, 670→694
  sprites, zips 76 partes/7.291 (parte nova
  sprites-sombra-parte10), fatorPoseSo7Sombra20261227
  1.1818f, preload só sombra (cópia sem duplicar).
- 3DS 0.313.0: **24/24 aplicadas** em atlas novo
  `extra_sombra3` (rgba5551, frames 530-553, só no par
  solo/seleção igual extra_sombra2, fallback equivalente
  original, token trocado em quadro sem hitbox do clip
  semântico — agachar no CLIP_DARK_AGACHAR_TICK_Q e
  freada no CLIP_DARK_SKID_TICK_Q, clips genéricos sem
  candidato livre; ticks/caixas intactos; stub
  `tools/stubs/extra_sombra3_t3x.h` pro check_syntax;
  desenharSombraSpriteInt ganhou ramo frame>=530).
  gfx.zip 2.227 entradas/29.624.026 bytes, sha256
  `ffb5f43e…`, pinos de remontar_gfx atualizados.
  Medida real de heap/tex3ds do atlas novo só no
  aparelho.
- R36S 2.210.0: 24/24 em slot variante livre (sombra
  segue 187 PNG, ch=11), fit no canvas do slot sem LARG
  novo, 154 pinos de versão trocados, zips sombra
  parte1/2/3 remontados. Ressalva: poses largas menores
  no slot.
- Testes host (não é aparelho): frente
  `testar_triplo7_sombra.py` FALHAS 0; paridade
  idempotente (atlas extra_sombra3 já aplicado, R36S
  reaplicado sem mudança); 3DS check_syntax +
  remontar_gfx OK; R36S `make teste` headless OK;
  Mobile captura real Robolectric BUILD SUCCESSFUL
  (oponente Sombra bloqueado na seleção, captura
  Darkness × Batuta).
- Capturas reais host conferidas em
  `capturas-reais/triplo7-sombra-2026-12-27/` (luta na
  Usina, seleção grade 11 Sombra bloqueado; contato não
  é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  155/672 só no Sombra), voz gravada, foto boa do
  Jhonatan, veredito lado a lado, decisão tamanho
  Mobile, subida/CI quando ele mandar, aparelho real.
  Pacote Projetos atualizado, não aplicado.
