# História/final do Rafael Magrão — 2026-12-26 (local, sem subir)

Está em **60%, faltam 40%**, gate fechado, Jhonatan fora.
Versões locais: **Mobile 0.279.0/code342, 3DS 0.255.0,
R36S 2.156.0**. Nada subido, sem CI (decisão do Guigo:
continuar local, subir depois).

## O que entrou

- 24 poses novas de cena `hr_*` distintas (início 6, rival 6,
  penúltimo 6, chefão/final 6), folhas chroma magenta 3×2 da
  direção aprovada em 2026-12-24 + contato triplo2, conferidas
  uma a uma, **nenhuma folha descartada**: magro, cabelo curto
  cacheado topo descolorido, bigode fino + faixa no queixo,
  piercing, regata preta, faixa vermelha, cargo preta, tênis
  vermelho/preto, bêbado cambaleando. Folha gerada da direção
  aprovada: não é desenho à mão, **sem aprovação do Guigo ainda**.
- Ressalvas: `mao_chamando` aponta; `olhar_lateral` costas
  parciais; `comemora_bracos_altos` sorriso largo com punhos;
  `avanca_palma` mão grande em perspectiva.
- Rafael: 72 → **96 poses novas distintas**; Mobile 370 → 394
  sprites (canvas 520, pés na base), zips 63 partes/6.043.
- Aplicadas nas três nos mesmos pontos dos anteriores
  (HISTORIA_INICIO/interlúdio/final, clip 24×15 ticks), textos
  intactos, nenhuma fala nova, ticks/hitboxes/save intactos.
  Sombra copiando lê a pasta do Rafael, sem duplicar.
- 3DS: imagem em slot derivado livre `rafael_f30-f59/f159-f168`,
  `CLIP_CENA_HISTORIA_RAFAEL` (quem 9), `gfx.zip` 1.962
  entradas/29.815.279 bytes, pinos atualizados.
- R36S: slot meio/variante livre (ch=8, segue 187 PNG),
  `CENA_HISTORIA_RAFAEL`, cenas de captura host 35/36,
  LARG_POSE_LARGA 239 → 244.

## Testes host (não é aparelho/CI)

- Frente `testar_historia_rafael.py`: TUDO OK.
- Paridade 3DS/R36S idempotente (0 slots regravados).
- 3DS `check_syntax.sh` OK; `remontar_gfx.py` OK.
- R36S `make teste` headless OK (poses largas 239 → 244).
- Mobile Cenas11 Robolectric BUILD SUCCESSFUL (11 lutadores).

## Capturas reais host conferidas

- Mobile início/final turma:
  `mobile/capturas-reais/historia-rafael-2026-12-26/historia-rafael-inicio.png`
  e `historia-rafael-final-turma.png` (+ contato das 24).
- R36S início/final:
  `r36s-ports/aquela-galera/capturas-reais/historia-rafael-2026-12-26/`.
- 3DS sem captura de harness (limitação conhecida).

## Falta

História/final: Gil, Jão, PV (um por vez). Depois: triplo
desenhado integral um a um, intro/final desenhados, voz
gravada, foto boa do Jhonatan, aparelho real, veredito do
Guigo, subida em bloco + CI quando ele mandar. Pacote
Projetos atualizado, **não aplicado**.
