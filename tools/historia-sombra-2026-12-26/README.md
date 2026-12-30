# História/final do Sombra — manifesto (2026-12-26)

Rodada enxuta local, sem subir, sem CI. Está em 60%, faltam 40%,
gate fechado, Jhonatan fora. Folha gerada da folha D aprovada:
não é desenho à mão literal nem aprovação do Guigo ainda.

## O que entrou

- 24 poses novas de cena `hs_*` (início/rival/penúltimo/
  chefão-final, incl. transformação início/meio), 4 folhas
  chroma verde 1600×800 grade 3×2 conferidas uma a uma,
  nenhuma descartada (`opcoes/sombra-historia-2026-12-26/`).
  Capuz roxo escuro rasgado, rosto vazio, olhos vermelhos,
  garras abertas, proporção do Darkness, sem texto do que
  copiou. Ressalvas: aponta com dedo estendido, olhar_lateral
  costas parciais, acena mão aberta, franja verde leve na fumaça.
- Sombra: 72 → 96 poses novas distintas.
- Textos intactos, nenhuma fala nova. Trava/autosave intactos:
  cena dele só com ele selecionado já liberado (zerando); como
  próximo chefão segue entrada/idle, sem vazar a cena dele.

## Versões locais

- Mobile **0.278.0/code341**: `CLIP_HISTORIA_SOMBRA` 24×15
  ticks, preload/fator 1.1818, Sombra 574 sprites, zips
  63 partes/6.019 sprites (nova `sprites-sombra-parte8.zip`).
- 3DS **0.254.0**: `hs_*` na imagem de slot derivado livre
  var/meio (22 var + meio_sombra_15/16), cena lê tokens
  `FR_SD_*` próprios (var não carrega na cena por heap do Old,
  declarado), clip 24×15 início/interlúdio-líder/final,
  gfx.zip 1.962 entradas/29.860.576 bytes.
- R36S **2.155.0**: `hs_*` em slots derivados livres (ch=11),
  `CENA_HISTORIA_SOMBRA` no corpo encapuzado próprio quando
  jogável liberado, próximo chefão entrada/idle trevas,
  correção irmã da cena do Mushi (ch=4 nunca tocava),
  LARG_POSE_LARGA 233 → 239 (Sombra 46 → 52), cenas de
  captura host 33/34.

## Testes host (não é aparelho)

- Frente `testar_historia_sombra.py`: TUDO OK (versões, 24
  poses distintas canvas 520 pés na base, clips/wiring nas
  três, zips byte a byte, gfx.zip íntegro/pinos, LARG 239,
  trava Mobile/3DS, Jhonatan fora).
- Paridade 3DS/R36S idempotente (reaplicar: 0 slots regravados).
- 3DS `check_syntax.sh` OK.
- R36S `make teste` headless OK (teste poses largas atualizado
  233/46 → 239/52).
- Mobile Cenas11 Robolectric BUILD SUCCESSFUL (11 lutadores,
  história/interlúdio/cutscene/ending animando) + comprovação
  Arcade (ver `tools/captura-real/comprovacao-historia-sombra/`).

## Capturas reais host conferidas

- Mobile início/final turma:
  `mobile/capturas-reais/historia-sombra-2026-12-26/historia-sombra-inicio.png`
  e `historia-sombra-final-turma.png` (+ contato das 24).
- R36S início/final:
  `r36s-ports/aquela-galera/capturas-reais/historia-sombra-2026-12-26/`.
- 3DS sem captura de harness (limitação conhecida).

## Falta

História/final: Rafael, Gil, Jão, PV (um por vez). Depois:
triplo desenhado integral um a um, intro/final desenhados,
voz gravada, aparelho real, veredito do Guigo. Pacote Projetos
atualizado, **não aplicado**.
