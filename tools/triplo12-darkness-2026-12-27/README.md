# Triplo12 Darkness — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `dk12_*` do Darkness, preparação e volta dos
golpes registrados (cruzada, baixa, gancho, rasteira,
rekka1/2/3, teleporte, aérea, aérea cruzada, descendente,
empurrão CD, largo, especial, recuo), 4 folhas chroma verde
1600×800 3×2 da opção D + contato triplo11, conferidas uma a
uma, **nenhuma descartada**, sem aprovação do Guigo ainda.
Magrinho, cabelão cacheado roxo, bigode+cavanhaque, lápis nos
olhos, mãos sempre em garra, nunca punho nem projétil. Folhas
geradas da referência aprovada, **não é desenho à mão literal
nem igual ao vídeo**.

## Aplicação
- Mobile 0.404.0/code467: canvas 520, pés na base, cada pose
  substituindo slot blend `w_b_*` sem `hit=` do clip do golpe,
  ticks/hitboxes/dano intactos. Blend Darkness **321→297/976**;
  Darkness **312→336 poses novas**; guigo 802→826 sprites; zips
  85 partes/7.987; fatorPoseDk1220261227 1.1818f; preload só
  guigo; Sombra sem duplicar.
- 3DS 0.379.0: 24/24 em atlas novo `extra_darkness6` (rgba5551,
  frames 1154–1177, tokens FR_XD6_00..23, dono 0), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  2877 entradas/36231766 bytes, sha256 `3c1f4e70eceb…`.
  Clips vizinhos declarados: cruzada/rekka1 no GARRA1, rekka2
  no GARRA2, rekka3 no GARRA3, gancho/largo no SOCO, rasteira
  no CHUTE, baixa no AGACHAR, empurrão no DASH_FRENTE, recuo
  no DASH_TRAS, especial no MAX, aérea/descendente no PULAR,
  teleporte no ESQUIVA.
- R36S 2.267.0: 24/24 `POSE_XD12_*` com PNG próprio (NPOSE
  534→558, TEX_MAX 737→761, BASE_B 463→487, pose só-Darkness),
  token trocado em clip vizinho declarado, canvas/âncora da
  pose-base. Extras fora dos zips de sprites, igual às levas
  anteriores.

## Ressalvas
Braços definidos em algumas; voltas leem guarda; teleporte e
especial com aura roxa grande; descendente horizontal;
cruzada/largo prep em slot tardio do clip (só restavam 2 slots
blend em cada um); baixa_volta e gancho_prep leem guarda;
ativas em slot sem `hit=` (o quadro do golpe em si segue o de
antes — a pose nova completa a preparação/volta do movimento,
não o impacto). Blend restante 297/976.

## Testes host (não é aparelho)
Frente (`testar_triplo12.py`, FALHAS 0, inclui blend 297),
idempotência (remapear/atlas/empacotar reaplicados sem mudança),
3DS check_syntax OK, R36S `make teste` headless **OK**, Mobile
captura real Robolectric BUILD SUCCESSFUL (Darkness × Batuta na
Usina + seleção grade 11 com Sombra bloqueado, capturas em
`capturas-reais/triplo12-darkness-2026-12-27/`; contato não é
captura). Host não é aparelho.

Está em 68%, faltam 32%, gate fechado, Jhonatan fora. Espaços
não atualizados (só nos 100%, como ele pediu). Nada subido, sem CI.

## Próximo
Batuta nova leva no mesmo método (preparação/volta e blend
restante), depois os demais, um por vez; vereditos dele, voz
gravada, aparelho real e zerar conferindo; subida em bloco só
quando ele mandar.
