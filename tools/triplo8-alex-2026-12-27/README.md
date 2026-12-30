# Triplo 8 do Alex — 2026-12-27 (local, sem subir)

Está em 60%, faltam 40%. Gate fechado, Jhonatan fora. Nada
subido, sem CI.

- 24 poses novas `a8_*` das famílias fracas (esquiva,
  tonto, cair, rolamento saída, andar-trás, taunt, MAX,
  vitória, avanço rápido saída, rasteira saída, chute
  aéreo saída, empurrão CD saída, sumiço curto saída,
  corte costas saída, avanço baixo forte prep, levantar,
  avanço baixo saída, sumiço costas saída, rec aérea,
  derrota, soco aéreo saída, impacto guarda, bloquear,
  agachar), 4 folhas chroma magenta 1600×800 3×2 da
  folha D + contato triplo7, conferidas uma a uma,
  nenhuma descartada: careca, bandana azul royal,
  camiseta preta, cargo azul royal, munhequeiras pretas,
  não musculoso, proporção do Darkness, sem paletó/
  chapéu/jaqueta/gravata/chama. Folha gerada, não desenho
  à mão literal, sem aprovação do Guigo ainda. Ressalvas:
  braços definidos, sorriso largo, taunt aponta dedo,
  cair/derrota horizontais, MAX aura azul nos pés, corte
  arco azul grande, sumiços rastros roxos, impacto palmas
  abertas, bloquear aéreo leve; poses ativas em slot sem
  `hit=`.
- Mobile 0.339.0/code402: cada `a8_*` substitui slot
  blend `a_b_*` sem `hit=` do clip semântico,
  ticks/hitboxes/save intactos, blend **389→365/918**,
  Alex 216→**240 poses novas distintas**, 732→756
  sprites, zips 78 partes/7.483 (parte nova
  sprites-alex-parte9), fatorPoseA8Alex20261227 1.1818f,
  preload só alex (Sombra sem duplicar).
- 3DS 0.325.0: **0/24 aplicadas** — atlas alex_f
  esgotado, precisa atlas novo em frente própria,
  declarado; gfx.zip inalterado.
- R36S 2.219.0: 24/24 em slot variante da família
  (alex segue 187 PNG, ch=5), fit no canvas do slot sem
  LARG novo, 154 pinos de versão trocados, zips alex
  parte1/2/3 remontados. Ressalva: poses largas menores
  no slot.
- Testes host (não é aparelho): frente
  `testar_triplo8_alex.py` FALHAS 0; paridade R36S
  idempotente (md5 igual); 3DS check_syntax OK; R36S
  `make teste` headless OK; Mobile captura real
  Robolectric BUILD SUCCESSFUL.
- Capturas reais host conferidas em
  `capturas-reais/triplo8-alex-2026-12-27/` (Darkness ×
  Alex na Usina, HUD/retratos sem caixa preta; seleção
  grade 11, Sombra bloqueado; contato não é captura).
- Falta: triplo integral aprovado um a um (blend ainda
  365/918 só no Alex), atlas novo 3DS pras 24 sem slot,
  voz gravada, foto boa do Jhonatan, veredito lado a
  lado, decisão tamanho Mobile, subida/CI quando ele
  mandar, aparelho real. Pacote Projetos atualizado, não
  aplicado.
