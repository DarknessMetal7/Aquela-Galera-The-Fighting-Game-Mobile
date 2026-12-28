# Triplo10 Darkness — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `dk10_*` do Darkness (esquiva saída, tonto mãos na cabeça,
cair rolando, rolamento saída, andar-trás passo, taunt garra levantada,
entrada salto, MAX explosão, vitória garras alto, garra baixa prep,
rasteira prep, garra cruzada saída, empurrão CD prep, garra recuo saída,
especial saída, levantar giro, rec aérea pouso, derrota caído,
garra aérea saída, impacto guarda, bloquear firme, agachar guarda,
rekka1 prep, teleporte prep), 4 folhas chroma verde 1600×800 3×2 da
opção D + contato triplo9, conferidas uma a uma, nenhuma descartada,
sem aprovação do Guigo ainda. Magrinho, cabelão cacheado roxo,
bigode+cavanhaque, lápis nos olhos, garras sempre abertas.

## Aplicação
- Mobile 0.347.0/code410: canvas 520, pés na base, cada pose substituindo
  slot blend `w_b_*` sem `hit=` do clip semântico, ticks/hitboxes/dano
  intactos. Blend luta Darkness **390→366/952**; Darkness
  **264→288 poses novas**; guigo 754→778 sprites; zips 81 partes/7.675;
  fatorPoseDk1020261227 1.1818f; preload só guigo; Sombra sem duplicar.
- 3DS 0.336.0: 24/24 em atlas novo `extra_darkness4` (rgba5551,
  frames 842–865, tokens FR_XD4_00..23, dono 0), só no par
  solo/seleção, fallback equivalente, sem apagar nada; gfx.zip
  2552 entradas/32785042 bytes, sha256 `416ad3a9f296…`.
  Clips vizinhos declarados: andar-trás no andar, garra baixa no
  agachar, rasteira no chute, empurrão no dash-frente, recuo no
  dash-trás, especial no MAX, aérea no pular, impacto/bloquear no
  bloquear, teleporte na esquiva.
- R36S 2.227.0: 24/24 `POSE_XD10_*` com PNG próprio (NPOSE 246→270,
  TEX_MAX 426→450, BASE_B 175→199, poseSemArquivo só-Darkness),
  token trocado em clip próprio, canvas/âncora da pose-base.
  Ressalva: cair/MAX/derrota substituíram quadro dk9 no clip
  (override de canvas alto).

## Ressalvas
Braços definidos em algumas; cair/derrota horizontais;
MAX/especial/teleporte aura roxa grande; bloquear braços cruzados
garra pouco visível; agachar mãos na cabeça; rasteira sentado;
poses ativas em slot sem `hit=`. Folhas geradas da referência
aprovada, não desenho à mão literal nem igual ao vídeo.

## Testes host (todos exit 0)
Frente (`testar_triplo10.py`, FALHAS 0), idempotência
(remapear/atlas/empacotar reaplicados sem mudança), 3DS
check_syntax OK + remontar_gfx ok (2552 entradas), R36S
`make teste` headless **OK** (após atualizar expectativa tBloq
13→14 nos testes 1.24.0/1.37.0 pela pose nova de bloquear),
Mobile captura real Robolectric BUILD SUCCESSFUL (Darkness × Batuta
na Usina, PRIMEIRO GOLPE, seleção grade 11 com Sombra bloqueado,
captura `capturas-reais/triplo10-darkness-2026-12-27/`,
HUD/retratos sem caixa preta; contato não é captura).
Host não é aparelho.

Está em 65%, faltam 35%, gate fechado, Jhonatan fora. Pacote
Projetos atualizado sem aplicar. Nada subido, sem CI.
