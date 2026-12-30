# História do Batuta — 24 poses de cena hb_* (2026-12-26, madrugada)

Rodada enxuta, local, **sem subir, nenhum CI, não pronto, não igual ao
vídeo**. **Está em 60%, faltam 40%.** Jhonatan fora. Folhas geradas da
folha D aprovada do Batuta + contato triplo4, conferidas uma a uma
(barba cheia, fade, alargador, braço direito tatuado, regata/bermuda
cargo pretas, pulseiras de cravo, proporção folha D); **nenhuma folha
descartada, sem aprovação do Guigo ainda, não é desenho à mão literal**.

## O que entrou
- 24 poses novas distintas `hb_*` (início 6: chega_passo, olha_cima,
  bracos_cruzados, estala_pescoco, punhos_batem, vira_guarda; rival 6:
  aponta_rival, mao_chamando, cabeca_baixa_respira, punho_peito,
  olhar_lateral, guarda_rival; penúltimo 6: cruzado_respiro,
  esfrega_punhos, respira_fundo, punho_levantado, passo_frente,
  guarda_baixa; chefão/final 6: sismico_prep_cena, recua_susto,
  avanca_punho, comemora_punhos_altos, alivio_maos_joelhos,
  acena_turma). Batuta 120 → **144 poses novas distintas**; blend de
  luta segue 469/904 (cena não mexe em slot de luta no Mobile).
- Mobile 0.265.0/code328: `CLIP_HISTORIA_BATUTA` 24×15 ticks = 6s nos
  mesmos pontos do Darkness (HISTORIA_INICIO, interlúdio líder/próximo,
  final cenas 1–3 do campeão com offset +4,5s), textos de história
  intactos (nenhuma fala nova), ticks/hitboxes/dano/save intactos,
  rodolpho 627 → 651 sprites, `fatorPoseHB20261226` 1.1818f, preload só
  no rodolpho (Sombra copiando lê a pasta, sem duplicar), zip novo
  `sprites-rodolpho-parte7.zip`, workflow 58 partes/5.707 sprites.
- 3DS 0.241.0: imagem nos slots derivados livres f30–f59/f159–f168
  (var/meio ocupados pelas levas t/x/z/q, trava contra os 4
  manifestos), `CLIP_CENA_HISTORIA_BATUTA`, mesmos pontos; na turma do
  final o atlas parcial cai no equivalente (heap Old), declarado, igual
  Darkness; cena solo residente. `gfx.zip` 1.962 entradas,
  30.514.476 bytes, sha256
  6cc811aaed07c5fa41ac61bb55c58658da8236b2d1d39003458f5a12dabfbe13.
- R36S 2.142.0: imagem em meios/variantes livres (rodolpho segue 187
  PNG), `CENA_HISTORIA_BATUTA` com a mesma compensação de altura do
  Darkness, cenas de captura host 23 (história) e 24 (final),
  `LARG_POSE_LARGA` 169 → 173, pinos do teste headless atualizados.
- Gerador: `3ds/tools/gerar_historia_batuta_paridade_2026_12_26.py`
  (historia-3ds|historia-r36s), manifestos
  `tools/historia-batuta-paridade-2026-12-26.json` em cada repo;
  reaplicação idempotente conferida: 0 slots regravados nas duas.
- Ressalvas: punhos_batem vizinho da guarda; olhar_lateral costas
  parciais; punho_levantado braço erguido sem tatuagem; acena_turma
  mão aberta de aceno; slots derivados declarados nos manifestos
  (aponta/mao_chamando etc. leem como intermediário na luta).

## Testes host (exit 0; host não é aparelho)
- `testar_historia_batuta.py` (nesta pasta): **100 checks, TUDO OK**
  (poses/canvas/pés, clip 24 ordem, wiring nas três, zips byte a byte,
  manifestos/slots imagem, gfx.zip íntegro/pinos, LARG 173).
- Mobile Robolectric Cenas11HostTest + ComprovacaoArcadeTest:
  **BUILD SUCCESSFUL** (11 lutadores história/interlúdio/cutscene/
  ending animando; Arcade zerado 3×, Sombra bloqueado→liberado,
  autosave/3 slots sem relock, 0 erros).
- 3DS: `check_syntax.sh` OK, `remontar_gfx.py` exit 0,
  `tools/captura-real/comprovacao.sh` exit 0 (zeradas=3, slots sem
  relock, Sombra liberado ao reabrir, falhas=0).
- R36S: `make teste CFLAGS=-O0` **TESTE HEADLESS: OK** (antes 154
  falhas só de pino de versão 2.141.0 + 1 de contagem LARG, atualizados).

## Capturas reais host conferidas (não aparelho)
- Mobile `mobile/capturas-reais/historia-batuta-2026-12-26/`:
  historia-batuta-inicio.png (cabeça baixa respirando, texto intacto),
  historia-batuta-final-turma.png (cena 2/4, Batuta cruzado no centro,
  balão existente), contato-batuta-hb-aplicadas.png (contato, não é
  captura).
- R36S `capturas-reais/historia-batuta-2026-12-26/`:
  historia-batuta-inicio.png (cena 23, mão chamando),
  historia-batuta-final-turma.png (cena 24, comemora punhos altos no
  centro). Final 3DS sem captura (harness de roteiro não zera o
  Arcade; comprovação host cobre o final sem foto).

## O que resta
História/final dos demais lutadores, final desenhado completo
Darkness/Batuta (16 cada) + vitória/K.O./entrada, triplo integral dos
11 aprovado lado a lado, voz gravada do narrador, decisão do tamanho
do lutador Mobile, foto boa do Jhonatan, vereditos visuais, subir em
bloco com CI verde quando o Guigo mandar e testar no aparelho
(celular → 3DS/R36S). Gate fechado: **60%/faltam 40%**.
