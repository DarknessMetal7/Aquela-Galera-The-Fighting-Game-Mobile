# Triplo2 do Mushi — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do Mushi Sales Mushimba (ordem Darkness, Batuta,
Nuscas, Alex, Piu, **Mushi**, Sombra, novos). Mushi 48 → **72
poses novas distintas**. Versões locais NÃO subidas: Mobile
**0.268.0/code331**, 3DS **0.244.0**, R36S **2.145.0**. Está em
60%, faltam 40%, gate fechado, Jhonatan fora. Folhas geradas da
opção E aprovada + contato triplo, conferidas uma a uma,
**sem aprovação do Guigo ainda**; não é desenho à mão literal
nem igual ao vídeo.

## Auditoria e escolha

Mushi Mobile: 61 clips, 888 slots, 377 slots blend `m2_b_*`.
Maiores buracos: tonto 19, andar trás 18, cair 17,
vitória/entrada 15, taunt/MAX 14, esquiva 13, levantar 12,
correr 11, rec aérea/empurrão/chute judô/andar 10,
rolamento/rasteira/chute aéreo 9, derrota/queda pesada/
bloquear agachado 8, palma baixa/contra-ataque/agachar/
bloquear 7. As 24 poses novas cobrem esses 24 clips.

Folhas chroma magenta ×6 em
`opcoes/mushi-triplo2-2026-12-26/folhas/`, nenhuma descartada.
Mushi: cabelo cacheado escuro, bigode e cavanhaque pequeno,
camiseta vermelha lisa, cargo cinza-escuro, tênis azul,
judô/Daimon, sem avental, sem raio azul, proporção do
Darkness. Ressalvas: queda pesada lê puxada baixa;
contra-ataque lê agarrão alto; bloquear impacto com punhos;
poses ativas em slot sem `hit=`; folha2 sem pose em pé,
escala calibrada a 360px (demais 435px, canvas 520 pés na
base).

## Aplicação nas três (ticks/hitboxes intactos, Sombra sem duplicar)

- **Mobile 0.268.0/code331:** 24 `mu2_*` em
  `sprites/mushi/skin1/` (Mushi 558→582), cada pose num slot
  blend `m2_b_*` sem `hit=` do clip semântico, blend
  **377→353/888**. `fatorPoseMu2Mushi20261226` 1.1818f ligada
  após a do Piu, preload só no ramo mushi. Zips 58
  partes/5.779 sprites (`mu2_*` em
  `sprites-mushi-parte6.zip`), workflow atualizado.
- **3DS 0.244.0:** 24 slots livres (14 var + 10 meio), nenhum
  slot `t_*` tocado, 8 canvas alargados até 1,549×.
  `gfx.zip` 1.962 entradas, 30.423.138 bytes, sha256
  `ad61d8e44c08125c0bf864ca08ea5bac59fae9c10fab604f7734ae5528d45a77`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.145.0:** 24 slots `_b`/`_c` livres (mushi segue
  187 PNG), 7 canvas alargados até 1,387×,
  `LARG_POSE_LARGA` 185→192 (ch=4), zips mushi parte1/2/3
  remontados (81/69/37 PNG), 154 pinos de versão, pino do
  autoteste de poses largas atualizado pra 192.

| Pose `mu2_*` | Mobile (clip/quadro, slot antigo) | 3DS | R36S |
|---|---|---|---|
| tonto_cambaleio | CLIP_TONTO_MUSHI q17 (m2_b_apanhar_idle67) | mushi/mushi_var26 | tonto3_b |
| andartras_guarda | CLIP_ANDAR_TRAS_MUSHI q9 (m2_b_andar_andar267) | mushi/meio_mushi_09 | andar_b |
| cair_girando | CLIP_CAIR_MUSHI q12 (m2_b_cair_levantar33) | mushi/mushi_var07 | cair15_c |
| vitoria_fala | CLIP_VITORIA_MUSHI q15 (m2_b_vitoria_idle67) | mushi/meio_mushi_18 | vitoria25_b |
| entrada_passo | CLIP_ENTRADA_MUSHI q11 (m2_b_entrada_idle33) | mushi/meio_mushi_20 | taunt15_c |
| taunt_falando | CLIP_TAUNT_MUSHI q11 (m2_b_taunt_idle33) | mushi/mushi_var38 | taunt15_b |
| max_carga | CLIP_MAX_MUSHI q11 (m2_b_super_prep_super67) | mushi/mushi_var19 | especial_c |
| esquiva_desvio | CLIP_ESQUIVA_MUSHI q13 (m2_b_cair_levantar67) | mushi/meio_mushi_10 | esquiva3_b |
| levantar_apoio | CLIP_LEVANTAR_MUSHI q13 (m2_b_cair_levantar33) | mushi/mushi_var09 | levantar_b |
| correr_impulso | CLIP_CORRER_MUSHI q8 (m2_b_correr_pular67) | mushi/meio_mushi_26 | correr25_b |
| rec_aerea_virando | CLIP_REC_AEREA_MUSHI q9 (m2_b_cair_levantar33) | mushi/mushi_var08 | pular_b |
| empurrao_palmas | CLIP_MUSHI_EMPURRAO_CD q9 (m2_b_chute_prep_chute67) | mushi/meio_mushi_11 | dash4_c |
| chute_judo_meio | CLIP_MUSHI_CHUTE_JUDO q11 (m2_b_chute_prep_chute33) | mushi/mushi_var53 | chute2_b |
| andar_passo | CLIP_ANDAR_MUSHI q10 (m2_b_andar_andar267) | mushi/mushi_var27 | andar2_b |
| rolamento_saida | CLIP_ROLAMENTO_MUSHI q19 (m2_b_idle2_agachar33) | mushi/meio_mushi_25 | esquiva3_c |
| rasteira_judo_meio | CLIP_MUSHI_RASTEIRA_JUDO q9 (m2_b_chute_prep_chute67) | mushi/mushi_var12 | agachar15_b |
| chute_aereo_mergulho | CLIP_MUSHI_CHUTE_AEREO q11 (m2_b_chute_prep_chute33) | mushi/mushi_var22 | chute3_b |
| derrota_joelhos | CLIP_DERROTA_MUSHI q18 (m2_b_cair_levantar33) | mushi/meio_mushi_14 | cair25_c |
| queda_pesada_meio | CLIP_MUSHI_QUEDA_PESADA q11 (m2_b_idle_idle233) | mushi/mushi_var40 | especial2_b |
| bloquear_agachado | CLIP_BLOQUEAR_AGACHADO_MUSHI q7 (m2_b_idle2_agachar67) | mushi/meio_mushi_12 | agachar25_b |
| palma_baixa_meio | CLIP_MUSHI_PALMA_BAIXA q11 (m2_b_idle_idle267) | mushi/mushi_var24 | soco2_b |
| contra_ataque_meio | CLIP_MUSHI_CONTRA_ATAQUE q5 (m2_b_idle_defender33) | mushi/mushi_var28 | hit2_b |
| agachar_descendo | CLIP_AGACHAR_MUSHI q8 (m2_b_idle2_agachar67) | mushi/meio_mushi_13 | agachar_b |
| bloquear_impacto | CLIP_BLOQUEAR_MUSHI q6 (m2_b_idle_defender33) | mushi/mushi_var11 | bloquear_b |

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_mushi.py`): 24/24 `mu2_*`
  nos clips, blend 377→353, ticks/quadros/hit intactos vs
  backup, zips byte a byte, workflow, Jhonatan fora,
  FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_mushi_paridade_2026_12_26.py` em cada
  repo): 24/24, hashes, canvas, LARG 192, pinos 154,
  versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha
  acima).
- R36S `make teste CFLAGS=-O0` headless OK (1ª rodada pegou
  pino antigo de 185 entradas no autoteste; corrigido pra
  192 e verde).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL (Sombra bloqueado→liberado, autosave/3
  slots sem relock, narrador 3/5/7/10, log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-mushi/`;
  3DS comprovação host exit 0 (falhas=0,
  `3ds/tools/captura-real/build/comprovacao-arcade-mushi.txt`);
  R36S travessia/auditoria do headless OK.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-mushi-2026-12-26/captura-real-darkness-x-mushi-usina-0.268.png`
  — Darkness × Mushi na Usina do Metal (PRIMEIRO GOLPE!,
  Mushi de camiseta vermelha em guarda de judô, retratos sem
  caixa preta, HUD menta/roxo).
- `contato-mushi-mu2-aplicadas.png` (Mobile),
  `contato-3ds-mu2-aplicadas.png`,
  `contato-r36s-mu2-aplicadas.png`: as 24 poses aplicadas em
  cada versão, consistentes.

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada. Quando o Guigo mandar
subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada
repo, religar Actions, exatamente 1 CI por repo. Qualquer
edição nas árvores invalida hashes/manifesto — regenerar.

Próximo da ordem: **Sombra** (triplo2), depois novos
Rafael/Gil/Jão/PV. Falta pro gate: triplo integral aprovado
um a um (blend ainda maioria: Mushi 353/888), história/final
dos demais, voz gravada, decisão do tamanho do lutador
Mobile, foto boa do Jhonatan, vereditos do Guigo, subida com
CI verde quando ele mandar, aparelho real celular → 3DS/R36S.
