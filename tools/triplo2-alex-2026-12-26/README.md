# Triplo2 do Alex — manifesto da rodada (2026-12-26, madrugada)

Rodada enxuta em silêncio, sem subir e sem CI. Está em 60%,
faltam 40%, gate fechado, Jhonatan fora. Alex passa a **72
poses novas distintas** (48 + 24). Folhas geradas das
referências aprovadas, sem aprovação do Guigo ainda; não é
desenho à mão literal nem igual ao vídeo.

## Auditoria e geração

- Alex Mobile antes: 61 clips, 918 slots, **533 slots blend
  `a_b_*`**, 24 poses `t_*` novas em tela. Maiores buracos:
  tonto/cair 20, andar trás 18, esquiva 17, sumiço curto/
  avanço baixo forte 15, vitória/entrada/levantar/empurrão
  14, derrota/rolamento/taunt/MAX/rasteira/chute baixo/chute
  aéreo 13, sumiço costas/rec aérea/soco aéreo 12, avanço
  baixo/correr/soco baixo 11, corte costas 10.
- 4 folhas chroma magenta #FF00FF × 6 poses em
  `opcoes/alex-triplo2-2026-12-26/folhas/`, da folha D
  aprovada + contato triplo, conferidas uma a uma, nenhuma
  descartada (contato e ressalvas no README de lá): sumiço
  com fantasmas afterimage; taunt aponta em vez de chamar com
  o dedo; MAX com aura grande; corte_costas de costas pra
  câmera; chute_baixo_prep lê prep genérica.

## Aplicação nas três (ticks/hitboxes intactos)

| Pose | Mobile clip/quadro (slot antigo) | 3DS slot | R36S slot |
|---|---|---|---|
| a2_tonto_cambaleio_lateral | TONTO_ALEX q17 (a_b_apanhar_idle33) | alex_var26 | tonto3_b |
| a2_cair_girando_costas | CAIR_ALEX q12 (a_b_cair_levantar33) | alex_var07 | cair15_c |
| a2_andartras_guarda_alta | ANDAR_TRAS_ALEX q9 (a_b_andar_andar267) | meio_alex_09 | andar_b |
| a2_esquiva_desvio_baixo | ESQUIVA_ALEX q13 (a_b_pular_pular267) | meio_alex_10 | esquiva3_b |
| a2_sumico_curto_meio | ALEX_SUMICO_CURTO q10 (a_b_entrada_idle33) | alex_var39 | dash4_b |
| a2_avanco_baixo_forte_meio | ALEX_AVANCO_BAIXO_FORTE q10 (a_b_idle_corte_costas67) | alex_var18 | dash_b |
| a2_vitoria_aponta_ceu | VITORIA_ALEX q16 (a_b_taunt_idle67) | meio_alex_18 | vitoria25_b |
| a2_entrada_passo_dramatico | ENTRADA_ALEX q11 (a_b_taunt_idle33) | meio_alex_20 | taunt15_c |
| a2_levantar_giro_guarda | LEVANTAR_ALEX q12 (a_b_cair_levantar33) | alex_var09 | levantar_b |
| a2_empurrao_palmas | ALEX_EMPURRAO_CD q9 (a_b_soco_prep_soco67) | meio_alex_11 | dash4_c |
| a2_derrota_joelhos_caindo | DERROTA_ALEX q18 (a_b_cair_levantar33) | meio_alex_14 | cair25_c |
| a2_rolamento_saida_guarda | ROLAMENTO_ALEX q19 (a_b_cair_levantar67) | meio_alex_25 | esquiva3_c |
| a2_taunt_apontando | TAUNT_ALEX q11 (a_b_taunt_idle67) | alex_var38 | taunt15_b |
| a2_max_carga_corte | MAX_ALEX q13 (a_b_idle_corte_costas67) | alex_var19 | especial_c |
| a2_rasteira_giro_baixo | ALEX_RASTEIRA q9 (a_b_chute_prep_chute67) | alex_var12 | agachar15_b |
| a2_chute_baixo_prep | ALEX_CHUTE_BAIXO q5 (a_b_chute_prep_chute33) | meio_alex_12 | chute2_c |
| a2_chute_aereo_mergulho | ALEX_CHUTE_AEREO q9 (a_b_chute_prep_chute67) | alex_var53 | chute3_b |
| a2_sumico_costas_meio | ALEX_SUMICO_COSTAS q10 (a_b_entrada_idle33) | meio_alex_17 | especial15_c |
| a2_rec_aerea_virando | REC_AEREA_ALEX q7 (a_b_idle2_agachar33) | alex_var08 | pular_b |
| a2_soco_aereo_descendente | ALEX_SOCO_AEREO q8 (a_b_soco_prep_soco67) | alex_var22 | soco25_c |
| a2_avanco_baixo_meio | ALEX_AVANCO_BAIXO q10 (a_b_idle_corte_costas67) | alex_var27 | andar2_b |
| a2_correr_impulso_baixo | CORRER_ALEX q8 (a_b_correr_pular67) | meio_alex_26 | correr25_b |
| a2_soco_baixo_prep | ALEX_SOCO_BAIXO q5 (a_b_idle2_agachar67) | alex_var24 | agachar25_b |
| a2_corte_costas_meio | ALEX_CORTE_COSTAS q12 (a_b_idle_corte_costas33) | alex_var41 | especial2_c |

- **Mobile 0.266.0/code329**: prefixo `a2_*`, canvas 520 pés
  na base, Alex 564→**588 sprites**, blend **533→509/918**,
  `fatorPoseA2Alex20261226` 1.1818f ×24 ligada após
  `fatorPoseHB20261226`, preload só no ramo alex, 58 partes /
  5.731 sprites nos zips (parte6 nova do Alex), workflow
  atualizado. Sombra sem duplicar: copia lê a pasta do copiado
  (`defSprite=l.def`, `sombraProprio=false`), nenhum `a2_*` na
  pasta sombra — provado no teste da frente.
- **3DS 0.242.0**: 24 poses em slots var/meio livres (15 var +
  9 meio, nenhum `t_*` tocado), 5 canvas alargados até 1,687×
  (rasteira `alex_var12` 52→88), `gfx.zip` 1.962 entradas,
  30.487.320 bytes, sha256
  `9b1a6e24cdf5b500f3c14e94e62bc26d1a3449d8adada131243b8401d98306d4`,
  partes repartidas, pinos de `remontar_gfx.py` atualizados.
  Manifesto: `3ds/tools/triplo2-alex-paridade-2026-12-26.json`.
- **R36S 2.143.0**: 24 poses em slots `_b`/`_c` livres (alex
  segue 187 PNG, ch=5), 6 canvas alargados até 1,412×
  (rasteira `agachar15_b`), `LARG_POSE_LARGA` **173→179**,
  zips do Alex remontados (78/73/36 PNG), 154 pinos de versão
  trocados, autoteste de poses largas atualizado pra 179.
  Manifesto:
  `r36s/tools/triplo2-alex-paridade-2026-12-26.json`.

## Testes host (essenciais, todos exit 0)

- Frente Mobile `testar_triplo2_alex.py`: 24/24 nos clips,
  blend 533→509, canvas/pés/chroma, ticks/quadros/hit
  intactos vs backup, zips byte a byte, workflow 58/5.731,
  Sombra sem duplicar + prova no código, Jhonatan fora.
- Paridade 3DS e R36S
  (`testar_triplo2_alex_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 179, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas; remapeamento Mobile idempotente ("ja aplicado").
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste` headless OK (após atualizar o pino do
  autoteste de poses largas 173→179).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  (Sombra bloqueado→liberado, autosave/3 slots sem relock,
  narrador 3/5/7+, log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-alex/`;
  3DS comprovação host exit 0
  (`3ds/tools/captura-real/build/comprovacao-arcade-alex.txt`);
  R36S travessia/auditoria do headless OK. Host não é
  aparelho.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-alex-2026-12-26/aquela-2026-12-26-mobile-0.266-darkness-alex-usina.png`
  (+ variantes `-antes42`/`-selecao`/`-dificuldade`): Darkness
  × Alex na Usina, "PELAS COSTAS!", retratos nos cantos sem
  caixa preta, proporção lado a lado coerente, botões
  SOCO/CHUTE/ESPECIAL/TAUNT.
- `contato-alex-a2-aplicadas.png` (Mobile),
  `contato-3ds-a2-aplicadas.png`, `contato-r36s-a2-aplicadas.png`:
  as 24 poses aplicadas em cada versão, bandana azul royal,
  camiseta preta, cargo azul, sem itens proibidos.

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada. Quando o Guigo mandar
subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada
repo, religar Actions, exatamente 1 CI por repo. Qualquer
edição nas árvores invalida hashes/manifesto — regenerar.

## Falta

Triplo desenhado integral aprovado um a um no padrão do
vídeo (blend ainda é maioria: Alex 509/918), história/final
do Alex e dos demais, voz gravada do narrador, decisão do
tamanho do lutador Mobile, foto boa do Jhonatan, vereditos
do Guigo lado a lado, subir em bloco quando ele mandar,
aparelho real celular→3DS/R36S. Próximo da ordem: Piu.
