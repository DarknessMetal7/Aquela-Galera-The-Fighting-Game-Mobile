# Triplo2 do Piu — manifesto da rodada (2026-12-26, manhã)

Rodada enxuta em silêncio, sem subir e sem CI. Está em 60%,
faltam 40%, gate fechado, Jhonatan fora. Piu passa a **72
poses novas distintas** (48 + 24). Folhas geradas das
referências aprovadas, sem aprovação do Guigo ainda; não é
desenho à mão literal nem igual ao vídeo.

## Auditoria e geração

- Piu Mobile antes: 61 clips, 918 slots, **484 slots blend
  `p_b_*`**. Maiores buracos: andar trás 18, esquiva/cair 16,
  tonto/vitória/rodado curto/levantar 14, derrota/rolamento/
  recuo 13, rodado forte/esforço 12, MAX/beat final/rec
  aérea/correr 11, taunt/entrada/rasteira/chute aéreo/apanhar
  aéreo/agachar 10, empurrão/chute rodado 9.
- 4 folhas chroma magenta #FF00FF × 6 poses em
  `opcoes/piu-triplo2-2026-12-26/folhas/`, da opção C aprovada
  + contato triplo, conferidas uma a uma, nenhuma descartada
  (contato e ressalvas no README de lá): cordão dourado reto/
  simétrico/centrado nas poses em pé; recuo lê queda pra trás
  com cordão balançando; chute aéreo cordão pendurado pelo
  lean; notas do rodado/MAX/beat roxas após despill magenta.

## Aplicação nas três (ticks/hitboxes intactos)

| Pose | Mobile clip/quadro (slot antigo) | 3DS slot | R36S slot |
|---|---|---|---|
| p2_andartras_guarda | ANDAR_TRAS_PIU q9 (p_b_andar_andar267) | meio_piu_09 | andar_b |
| p2_esquiva_desvio_baixo | ESQUIVA_PIU q13 (p_b_cair_levantar33) | meio_piu_10 | esquiva3_b |
| p2_cair_girando | CAIR_PIU q12 (p_b_cair_levantar33) | piu_var07 | cair15_c |
| p2_tonto_cambaleio | TONTO_PIU q17 (p_b_apanhar_idle67) | piu_var26 | tonto3_b |
| p2_vitoria_aponta_rima | VITORIA_PIU q15 (p_b_idle_aponta33) | meio_piu_18 | vitoria25_b |
| p2_rodado_curto_meio | PIU_RODADO_CURTO q11 (p_b_chute_prep_chute67) | piu_var39 | especial_b |
| p2_levantar_giro | LEVANTAR_PIU q12 (p_b_cair_levantar67) | piu_var09 | levantar_b |
| p2_derrota_joelhos | DERROTA_PIU q18 (p_b_cair_levantar33) | meio_piu_14 | cair25_c |
| p2_rolamento_saida | ROLAMENTO_PIU q19 (p_b_idle2_agachar33) | meio_piu_25 | esquiva3_c |
| p2_recuo_tropecando | PIU_RECUO_TROPECANDO q10 (p_b_idle_defender67) | piu_var27 | andar2_b |
| p2_rodado_forte_meio | PIU_RODADO_FORTE q11 (p_b_chute_prep_chute67) | piu_var18 | especial2_b |
| p2_esforco_carga | PIU_ESFORCO q10 (p_b_idle_aponta67) | piu_var24 | idle3_b |
| p2_max_carga | MAX_PIU q11 (p_b_idle_aponta67) | piu_var19 | especial_c |
| p2_beat_final_meio | PIU_BEAT_FINAL q11 (p_b_soco_prep_soco67) | piu_var41 | especial2_c |
| p2_rec_aerea_virando | REC_AEREA_PIU q9 (p_b_cair_levantar67) | piu_var08 | pular_b |
| p2_correr_impulso | CORRER_PIU q8 (p_b_correr_pular67) | meio_piu_26 | correr25_b |
| p2_taunt_apontando | TAUNT_PIU q11 (p_b_idle_aponta67) | piu_var38 | taunt15_b |
| p2_entrada_passo | ENTRADA_PIU q11 (p_b_idle_aponta33) | meio_piu_20 | taunt15_c |
| p2_rasteira_giro | PIU_RASTEIRA q9 (p_b_chute_prep_chute67) | piu_var12 | agachar15_b |
| p2_chute_aereo_mergulho | PIU_CHUTE_AEREO q9 (p_b_chute_prep_chute67) | piu_var22 | chute3_b |
| p2_apanhar_aereo | APANHAR_AEREO_PIU q9 (p_b_cair_levantar33) | piu_var28 | hit2_b |
| p2_agachar_descendo | AGACHAR_PIU q8 (p_b_idle2_agachar67) | meio_piu_12 | agachar25_b |
| p2_empurrao_palmas | PIU_EMPURRAO_CD q9 (p_b_soco_prep_soco67) | meio_piu_11 | dash4_c |
| p2_chute_rodado_meio | PIU_CHUTE_RODADO q9 (p_b_chute_prep_chute67) | piu_var51 | chute2_c |

- **Mobile 0.267.0/code330**: prefixo `p2_*`, canvas 520 pés
  na base, Piu 559→**583 sprites**, blend **484→460/918**,
  `fatorPoseP2Piu20261226` 1.1818f ×24 ligada após
  `fatorPoseA2Alex20261226`, preload só no ramo piu, 58 partes /
  5.755 sprites nos zips (`p2_*` na parte6 do Piu), workflow
  atualizado. Sombra sem duplicar: copia lê a pasta do copiado,
  nenhum `p2_*` na pasta sombra — provado no teste da frente.
- **3DS 0.243.0**: 24 poses em slots var/meio livres (15 var +
  9 meio, nenhum `t_*` tocado; chute rodado em `piu_var51`
  livre porque var29/var53 são `t_*`), 6 canvas alargados até
  1,610×, `gfx.zip` 1.962 entradas, 30.464.675 bytes, sha256
  `5b0b9c421e6f8effb89fce1e4a22435932be4825bb10f8f3fd0c8ff5765ada37`,
  partes repartidas, pinos de `remontar_gfx.py` atualizados.
  Manifesto: `3ds/tools/triplo2-piu-paridade-2026-12-26.json`.
- **R36S 2.144.0**: 24 poses em slots `_b`/`_c` livres (piu
  segue 187 PNG, ch=3), 6 canvas alargados até 1,398×,
  `LARG_POSE_LARGA` **179→185**, zips do Piu remontados
  (113/74 PNG), 154 pinos de versão trocados.
  Manifesto: `r36s/tools/triplo2-piu-paridade-2026-12-26.json`.

## Testes host (essenciais, todos exit 0)

- Frente Mobile `testar_triplo2_piu.py`: 24/24 nos clips,
  blend 484→460, canvas/pés/chroma, ticks/quadros/hit
  intactos vs backup, zips byte a byte, workflow 58/5.755,
  Sombra sem duplicar + prova no código, Jhonatan fora.
- Paridade 3DS e R36S
  (`testar_triplo2_piu_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 185, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas; remapeamento Mobile idempotente ("ja aplicado").
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK.
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL (Sombra bloqueado→liberado, autosave/3
  slots sem relock, narrador 3/5/7/10, log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-piu/`; 3DS
  comprovação host exit 0 (falhas=0,
  `3ds/tools/captura-real/build/comprovacao-arcade-piu.txt`);
  R36S travessia/auditoria do headless OK. Host não é aparelho.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-piu-2026-12-26/aquela-2026-12-26-mobile-0.267-darkness-piu-usina.png`
  — Darkness × Piu na Usina do Metal.
- `contato-piu-p2-aplicadas.png` (Mobile),
  `contato-3ds-p2-aplicadas.png`, `contato-r36s-p2-aplicadas.png`:
  as 24 poses aplicadas em cada versão, boné azul-branco pra
  trás, camiseta/jeans azuis, cordão reto nas poses em pé.

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada. Quando o Guigo mandar
subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada
repo, religar Actions, exatamente 1 CI por repo. Qualquer
edição nas árvores invalida hashes/manifesto — regenerar.

## Falta

Triplo desenhado integral aprovado um a um no padrão do
vídeo (blend ainda é maioria: Piu 460/918), história/final
do Piu e dos demais, voz gravada do narrador, decisão do
tamanho do lutador Mobile, foto boa do Jhonatan, vereditos
do Guigo lado a lado, subir em bloco quando ele mandar
(workflow por último), aparelho real celular→3DS/R36S.
Próximo da ordem: Mushi.
