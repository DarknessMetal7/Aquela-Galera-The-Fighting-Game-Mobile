# Triplo11 Darkness — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `dk11_*` do Darkness nos golpes registrados na
auditoria de movimentação/fluidez (cruzada, gancho, rasteira,
rekka1/2/3, teleporte, aérea, aérea cruzada, descendente,
empurrão CD, largo, especial, baixa, recuo — meio e saída de
cada um), 4 folhas chroma verde 1600×800 3×2 da opção D +
contato triplo10, conferidas uma a uma, **nenhuma descartada**,
sem aprovação do Guigo ainda. Magrinho, cabelão cacheado roxo,
bigode+cavanhaque, lápis nos olhos, mãos sempre em garra, nunca
punho nem projétil. Folhas geradas da referência aprovada, **não
é desenho à mão literal nem igual ao vídeo**.

## Aplicação
- Mobile 0.393.0/code456: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Darkness **345→321/976**;
  Darkness **288→312 poses novas**; guigo 778→802 sprites; zips
  81 partes/7.723; fatorPoseDk1120261227 1.1818f; preload só
  guigo; Sombra sem duplicar.
- 3DS 0.368.0: 24/24 em atlas novo `extra_darkness5` (rgba5551,
  frames 890–913, tokens FR_XD5_00..23, dono 0), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  2602 entradas/33468550 bytes, sha256 `a39ff9ec446f…`.
  Clips vizinhos declarados: cruzada/rekka1 no GARRA1,
  rekka2 no GARRA2, rekka3 no GARRA3, gancho/largo no SOCO,
  rasteira no CHUTE, baixa no AGACHAR, empurrão no DASH_FRENTE,
  recuo no DASH_TRAS, especial no MAX, aérea/descendente no
  PULAR, pousos no POUSO, teleporte no ESQUIVA.
- R36S 2.256.0: 24/24 `POSE_XD11_*` com PNG próprio (NPOSE
  270→294, TEX_MAX 450→474, BASE_B 199→223, pose só-Darkness),
  token trocado em clip próprio/vizinho declarado, canvas/âncora
  da pose-base.

## Ressalvas
`gancho_saida2` lê idle (fraca); teleporte/especial com aura
roxa grande nos pés; descendente horizontal; empurrão com
palmas em garra (não palma aberta) e fit estreito no canvas do
R36S; braços definidos em algumas; poses ativas em slot sem
`hit=` (o quadro do golpe em si segue o de antes — a pose nova
completa o meio/saída do movimento, não o impacto).

## Testes host (todos exit 0)
Frente (`testar_triplo11.py`, FALHAS 0, inclui blend 321),
idempotência (remapear/atlas/empacotar reaplicados sem mudança),
3DS check_syntax OK, R36S `make teste` headless **OK**, Mobile
captura real Robolectric BUILD SUCCESSFUL (Darkness × Batuta na
Usina + seleção grade 11 com Sombra bloqueado, capturas em
`capturas-reais/triplo11-darkness-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 67%, faltam 33%, gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%, como ele pediu). Nada subido, sem CI.

## Próximo
Batuta nova leva nos golpes registrados (ativo 3/5 e 4/5), no
mesmo método; depois Nuscas/Alex e os demais, um por vez.
