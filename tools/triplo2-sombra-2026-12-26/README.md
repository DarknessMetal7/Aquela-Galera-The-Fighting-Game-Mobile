# Triplo2 do Sombra — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do Sombra chefão (ordem Darkness, Batuta, Nuscas,
Alex, Piu, Mushi, **Sombra**, novos Rafael/Gil/Jão/PV). Sombra
48 → **72 poses novas distintas**. Versões locais NÃO subidas:
Mobile **0.269.0/code332**, 3DS **0.245.0**, R36S **2.146.0**.
Está em 60%, faltam 40%, gate fechado, Jhonatan fora. Folhas
geradas da opção D aprovada + contato triplo, conferidas uma a
uma, **sem aprovação do Guigo ainda**; não é desenho à mão
literal nem igual ao vídeo.

## Auditoria e escolha

Sombra Mobile: 48 clips próprios, 672 slots, 299 slots blend
`s2_b_*`. Maiores buracos: vitória/esquiva 15, cair 14,
MAX/levantar/rolamento 13, taunt/derrota 11,
entrada/andar/correr/apanhar aéreo/rec aérea 10,
apanhar/bloquear/bloquear agachado 9, pular/impacto guarda
agachado 7, agachar/pouso/impacto guarda 6, virar 5, tonto 4.
As 24 poses cobrem esses clips, incluindo transformação:
`transformacao_inicio` na entrada e `transformacao_meio`
(pernas dissolvendo em fumaça) no MAX, sem texto do que copiou.

Folhas chroma verde 3×2 em
`opcoes/sombra-triplo2-2026-12-26/folhas/`, nenhuma descartada.
Sombra: capuz pontudo, manto roxo rasgado, rosto em sombra
negra sem feições, olhos vermelhos, cabelo longo atrás dos
ombros, faixas antebraço/tornozelo, pés descalços, garras
sempre abertas, magrinho na proporção do Darkness.
Ressalvas: taunt garra semicerrada chamando;
bloquear/bloquear agachado/impacto agachado guardas em X
vizinhas; impacto guarda garras abertas sem cruzar; fumaça da
transformação com franja esverdeada leve do despill; virar de
costas parciais; no R36S `cair_b`/`levantar_b` são canvas
baixos (78/171) e a pose entra pequena no slot.

## Aplicação nas três (ticks/hitboxes intactos)

- **Mobile 0.269.0/code332:** 24 `so2_*` em
  `sprites/sombra/skin1/` (Sombra 526→550), cada pose num slot
  blend `s2_b_*` sem `hit=` do clip semântico, blend
  **299→275/672**. `fatorPoseSo2Sombra20261226` 1.1818f ligada
  após a do Mushi, preload só no sombra. Cópia/transformação
  intactas: copiando os outros ele lê a pasta do copiado
  (`defSprite=l.def`, `sombraProprio=false`, provado no teste);
  trava até zerar intacta. Zips 58 partes/5.803 sprites
  (`so2_*` em `sprites-sombra-parte7.zip`), workflow atualizado.
  Nota: numa primeira passada o empacotador antigo pôs os
  `so2_*` no zip do Mushi; removidos de lá e reempacotado certo
  (conteúdo do zip do Mushi restaurado, 44 entradas na parte6).
- **3DS 0.245.0:** 24 slots livres (14 var + 10 meio), nenhum
  slot `t_*` tocado, 8 canvas alargados até 1,839×
  (transformação início `sombra_var06`). `gfx.zip` 1.962
  entradas, 30.381.505 bytes, sha256
  `f86657e1b4ed400ce960c57b8b4865f11b53c35cdcde08749df8b78d69b0e27e`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.146.0:** 24 slots `_b`/`_c` livres (sombra segue
  187 PNG), 8 canvas alargados até 1,491× (tonto `tonto_b`),
  `LARG_POSE_LARGA` 192→200 (ch=11, sombra 38→46 entradas),
  zips sombra parte1/2/3 remontados (78/72/37 PNG), 154 pinos
  de versão, pino do autoteste de poses largas atualizado
  (200 entradas/sombra 46).

| Pose | Mobile (clip/quadro, slot antigo) | 3DS | R36S | Ressalva |
|---|---|---|---|---|
| so2_vitoria_garra_alta | CLIP_VITORIA_SOMBRA q15 (s2_b_vitoria_idle67) | sombra/sombra_var00 | vitoria_b | |
| so2_esquiva_manto | CLIP_ESQUIVA_SOMBRA q13 (s2_b_cair_levantar33) | sombra/meio_sombra_00 | esquiva_b | |
| so2_cair_costas | CLIP_CAIR_SOMBRA q12 (s2_b_cair_levantar33) | sombra/sombra_var02 | cair_b | |
| so2_max_trevas_carga | CLIP_MAX_SOMBRA q9 (s2_b_super_prep_super67) | sombra/sombra_var03 | especial_b | |
| so2_levantar_meio | CLIP_LEVANTAR_SOMBRA q11 (s2_b_cair_levantar67) | sombra/meio_sombra_01 | levantar_b | |
| so2_rolamento_saida | CLIP_ROLAMENTO_SOMBRA q20 (s2_b_cair_levantar33) | sombra/meio_sombra_04 | esquiva3_c | |
| so2_taunt_chamando | CLIP_TAUNT_SOMBRA q11 (s2_b_garra_prep_garra67) | sombra/sombra_var05 | taunt_b | garra semicerrada chamando |
| so2_derrota_joelhos | CLIP_DERROTA_SOMBRA q18 (s2_b_cair_levantar33) | sombra/meio_sombra_05 | cair25_c | |
| so2_transformacao_inicio | CLIP_ENTRADA_SOMBRA q7 (s2_b_entrada_idle33) | sombra/sombra_var06 | dash_b | fumaça com franja esverdeada leve |
| so2_andar_passada | CLIP_ANDAR_SOMBRA q10 (s2_b_andar_andar267) | sombra/meio_sombra_06 | andar_b | |
| so2_correr_manto | CLIP_CORRER_SOMBRA q11 (s2_b_correr_pular67) | sombra/sombra_var07 | correr_b | |
| so2_apanhar_aereo_girando | CLIP_APANHAR_AEREO_SOMBRA q9 (s2_b_cair_levantar33) | sombra/sombra_var08 | hit_b | |
| so2_rec_aerea_manto | CLIP_REC_AEREA_SOMBRA q9 (s2_b_pular_pular267) | sombra/meio_sombra_09 | pular_b | |
| so2_apanhar_barriga | CLIP_APANHAR_SOMBRA q9 (s2_b_apanhar_idle33) | sombra/sombra_var09 | hit2_b | |
| so2_bloquear_cruzado | CLIP_BLOQUEAR_SOMBRA q6 (s2_b_idle_defender33) | sombra/sombra_var10 | bloquear_b | |
| so2_bloquear_agachado_manto | CLIP_BLOQUEAR_AGACHADO_SOMBRA q6 (s2_b_idle2_agachar67) | sombra/meio_sombra_10 | agachar25_b | guarda em X vizinha das outras |
| so2_pular_descida_garra | CLIP_PULAR_SOMBRA q11 (s2_b_pular_pular267) | sombra/sombra_var11 | pular2_c | |
| so2_impacto_guarda_agachado | CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA q5 (s2_b_idle2_agachar67) | sombra/meio_sombra_11 | agachar25_c | guarda em X vizinha das outras |
| so2_agachar_manto | CLIP_AGACHAR_SOMBRA q9 (s2_b_idle2_agachar67) | sombra/sombra_var16 | agachar_c | |
| so2_pouso_meio | CLIP_POUSO_SOMBRA q5 (s2_b_pular_pular233) | sombra/meio_sombra_12 | pular2_b | |
| so2_impacto_guarda_aberto | CLIP_IMPACTO_GUARDA_SOMBRA q5 (s2_b_idle_defender67) | sombra/sombra_var17 | bloquear_c | garras abertas sem cruzar |
| so2_virar_manto | CLIP_VIRAR_SOMBRA q4 (s2_b_idle_idle267) | sombra/meio_sombra_13 | virar_b | costas parciais no virar |
| so2_transformacao_meio | CLIP_MAX_SOMBRA q16 (s2_b_super_prep_super33) | sombra/sombra_var18 | especial_c | pernas dissolvendo em fumaça; franja esverdeada leve |
| so2_tonto_cambaleio | CLIP_TONTO_SOMBRA q16 (s2_b_apanhar_idle67) | sombra/meio_sombra_14 | tonto_b | |

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_sombra.py`): 24/24 `so2_*`
  nos clips, blend 299→275, ticks/quadros/hit intactos vs
  backup, cópia provada no código, zips byte a byte, workflow,
  Jhonatan fora, FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_sombra_paridade_2026_12_26.py` em cada
  repo): 24/24, hashes, canvas, LARG 200, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK (1ª rodada pegou
  pino antigo de 192 entradas/sombra 38 no autoteste;
  corrigido pra 200/46 e verde).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL (Sombra bloqueado→liberado, autosave/3
  slots sem relock, narrador 3/5/7/10, log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-sombra/`;
  3DS comprovação host exit 0 (Sombra bloqueado no início,
  etapa final é o chefão) em
  `3ds/tools/captura-real/build/comprovacao-arcade-sombra.txt`.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-sombra-2026-12-26/captura-real-darkness-x-batuta-usina-0.269-pronto.png`
  — Darkness × Batuta na Usina do Metal (PRIMEIRO GOLPE!,
  retratos sem caixa preta, HUD menta/roxo). O Sombra não
  aparece lutando na captura porque está travado até zerar no
  harness de captura (tentativa com oponente 6 falhou na
  seleção, como manda a trava); as poses dele estão nos
  contatos abaixo.
- `3ds/capturas-reais/triplo2-sombra-2026-12-26/2026-12-26-3ds-0.245.0-triplo2-sombra-host-q198.png`
  — ASSALTO 1 Darkness × Batuta no 3DS host.
- `contato-sombra-so2-aplicadas.png` (Mobile),
  `contato-3ds-so2-aplicadas.png`,
  `contato-r36s-so2-aplicadas.png`: as 24 poses aplicadas em
  cada versão, consistentes (cair/levantar pequenos no R36S,
  declarado acima).

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada. Quando o Guigo mandar
subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada
repo, religar Actions, exatamente 1 CI por repo. Qualquer
edição nas árvores invalida hashes/manifesto — regenerar.

Próximo da ordem: novos **Rafael/Gil/Jão/PV** (triplo2).
Falta pro gate: triplo integral aprovado um a um (blend ainda
maioria: Sombra 275/672), história/final dos demais, voz
gravada, decisão do tamanho do lutador Mobile, foto boa do
Jhonatan, vereditos do Guigo, subida com CI verde quando ele
mandar, aparelho real celular → 3DS/R36S.
