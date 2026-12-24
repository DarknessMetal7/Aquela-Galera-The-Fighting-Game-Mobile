# Inventario quadro a quadro — Mobile 0.161.0 (antes 0.160.0)

Classificacao: **distinto** = poses sprite unicas no clip; **derivado** = subquadros que repetem a pose anterior (so transformacao de codigo interpolada); **reuso** = poses do clip usadas em mais de um clip; **transf.** = campos dx/dy/escX/escY/rot/smear/ghost no clip.

- antes (0.160.0): 433 clips, 6630 subquadros, transicoes na mesma pose 3724/6197 (60.1%)
- depois (0.161.0): 433 clips, 6630 subquadros, transicoes na mesma pose 3597/6197 (58.0%)

Sprites: 65 PNGs por personagem (455), nenhum PNG alterado na 0.161.0. Duplicatas byte a byte: cair6=levantar nos seis; no Sombra d_garra=especial, d_guarda2=especial2, idle2=vitoria2. cair6 era o unico asset fora de qualquer clip; agora esta ligado no levantar.

Clips genericos compartilhados (fallback/Sombra copiando): 46 — CLIP_IDLE, CLIP_ANDAR, CLIP_CORRER, CLIP_PULAR, CLIP_SOCO, CLIP_CHUTE, CLIP_ESPECIAL, CLIP_APANHAR, CLIP_TONTO, CLIP_BLOQUEAR, CLIP_AGACHAR, CLIP_CAIR, CLIP_LEVANTAR, CLIP_TAUNT, CLIP_VITORIA, CLIP_ROLAMENTO, CLIP_ESQUIVA, CLIP_REC_AEREA, CLIP_MAX, CLIP_DASH_TRAS, CLIP_BLOQUEAR_AGACHADO, CLIP_APANHAR_AEREO, CLIP_VIRAR, CLIP_VIRAR_AGACHADO, CLIP_VIRAR_DEFESA, CLIP_VIRAR_CORRIDA, CLIP_DESCER, CLIP_SUBIR, CLIP_DESCER_DEFESA, CLIP_SUBIR_DEFESA, CLIP_DASH_FRENTE, CLIP_FREDA, CLIP_PRE_PULO, CLIP_POUSO, CLIP_POUSO_CORRIDA, CLIP_POUSO_ANDAR, CLIP_POUSO_AGACHADO, CLIP_ANDAR_INICIO, CLIP_ANDAR_FIM, CLIP_ENTRAR_GUARDA, CLIP_SAIR_GUARDA, CLIP_SAIR_GUARDA_PASSO, CLIP_ENTRAR_GUARDA_AGACHADO, CLIP_SAIR_GUARDA_AGACHADO, CLIP_CORRIDA_INICIO, CLIP_CORRIDA_INICIO_PARADO

## Darkness (folha D) — pasta guigo

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 58; subquadros 905 -> 905; soma de poses distintas por clip 264 -> 271
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (14), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_GARRA_CRUZADA | golpes | 16 | 5->5 | 8 | 5 | 95 | 5 |
| CLIP_GARRA_BAIXA | golpes | 16 | 2->3 | 10 | 3 | 101 | 5 |
| CLIP_GARRA_GANCHO | golpes | 18 | 4->4 | 11 | 4 | 108 | 5 |
| CLIP_GARRA_RASTEIRA | golpes | 18 | 2->3 | 12 | 3 | 112 | 5 |
| CLIP_GARRAS_REKKA2 | golpes | 21 | 4->4 | 14 | 4 | 137 | 5 |
| CLIP_GARRAS_REKKA3 | golpes | 21 | 5->5 | 13 | 5 | 136 | 5 |
| CLIP_GARRA_RECUO | golpes | 21 | 5->5 | 15 | 5 | 136 | 5 |
| CLIP_GARRA_REKKA1 | golpes | 21 | 5->5 | 13 | 5 | 134 | 5 |
| CLIP_TELEPORTE_SOMBRIO | golpes | 21 | 5->5 | 15 | 5 | 125 | 5 |
| CLIP_GARRA_AEREA | golpes | 16 | 4->4 | 9 | 4 | 98 | 5 |
| CLIP_GARRA_AEREA_CRUZADA | golpes | 18 | 4->4 | 11 | 4 | 103 | 5 |
| CLIP_GARRA_EMPURRAO_CD | golpes | 18 | 6->6 | 11 | 6 | 91 | 5 |
| CLIP_GARRA_DESCENDENTE | golpes | 16 | 4->4 | 9 | 4 | 98 | 5 |
| CLIP_GARRA_LARGO | golpes | 18 | 4->4 | 11 | 4 | 110 | 5 |
| CLIP_ENTRADA_DARKNESS | entrada | 22 | 6->6 | 12 | 6 | 32 | 0 |
| CLIP_TAUNT_DARKNESS | taunt | 22 | 6->6 | 12 | 6 | 58 | 0 |
| CLIP_VITORIA_DARKNESS | vitoria | 26 | 5->5 | 19 | 5 | 71 | 0 |
| CLIP_MAX_DARKNESS | max | 22 | 6->6 | 14 | 6 | 100 | 0 |
| CLIP_IDLE_DARKNESS | idle | 40 | 2->3 | 29 | 3 | 120 | 0 |
| CLIP_ANDAR_DARKNESS | andar | 30 | 6->6 | 0 | 6 | 120 | 0 |
| CLIP_CORRER_DARKNESS | correr | 18 | 6->6 | 0 | 6 | 108 | 0 |
| CLIP_PULAR_DARKNESS | pular | 16 | 4->4 | 12 | 4 | 75 | 0 |
| CLIP_APANHAR_DARKNESS | apanhar | 17 | 6->6 | 11 | 6 | 89 | 0 |
| CLIP_APANHAR_AEREO_DARKNESS | apanhar | 17 | 7->7 | 10 | 7 | 93 | 0 |
| CLIP_TONTO_DARKNESS | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_DARKNESS | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_DARKNESS | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_DARKNESS | agachar | 15 | 2->3 | 10 | 3 | 45 | 0 |
| CLIP_CAIR_DARKNESS | cair | 26 | 5->5 | 21 | 5 | 84 | 0 |
| CLIP_LEVANTAR_DARKNESS | levantar | 20 | 4->5 | 15 | 5 | 58 | 0 |
| CLIP_ROLAMENTO_DARKNESS | cair | 24 | 5->5 | 16 | 5 | 113 | 0 |
| CLIP_ESQUIVA_DARKNESS | esquiva | 27 | 7->7 | 17 | 7 | 128 | 0 |
| CLIP_REC_AEREA_DARKNESS | esquiva | 18 | 6->6 | 12 | 6 | 83 | 0 |
| CLIP_DASH_TRAS_DARKNESS | dash | 12 | 6->6 | 3 | 6 | 51 | 0 |
| CLIP_VIRAR_DARKNESS | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_AGACHADO_DARKNESS | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_DEFESA_DARKNESS | virar | 8 | 3->3 | 1 | 3 | 30 | 0 |
| CLIP_VIRAR_CORRIDA_DARKNESS | correr | 10 | 6->6 | 0 | 6 | 50 | 0 |
| CLIP_DESCER_DARKNESS | agachar | 8 | 3->4 | 4 | 4 | 30 | 0 |
| CLIP_SUBIR_DARKNESS | agachar | 8 | 3->4 | 4 | 4 | 30 | 0 |
| CLIP_DESCER_DEFESA_DARKNESS | agachar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_SUBIR_DEFESA_DARKNESS | agachar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_DASH_FRENTE_DARKNESS | dash | 11 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_FREDA_DARKNESS | dash | 10 | 6->6 | 4 | 6 | 36 | 0 |
| CLIP_PRE_PULO_DARKNESS | pular | 5 | 2->2 | 3 | 2 | 13 | 0 |
| CLIP_POUSO_DARKNESS | pular | 11 | 3->3 | 8 | 3 | 37 | 0 |
| CLIP_POUSO_CORRIDA_DARKNESS | correr | 11 | 7->7 | 4 | 7 | 41 | 0 |
| CLIP_POUSO_ANDAR_DARKNESS | andar | 11 | 6->6 | 5 | 6 | 38 | 0 |
| CLIP_POUSO_AGACHADO_DARKNESS | pular | 11 | 5->5 | 6 | 5 | 36 | 0 |
| CLIP_ANDAR_INICIO_DARKNESS | andar | 8 | 6->6 | 2 | 6 | 26 | 0 |
| CLIP_ANDAR_FIM_DARKNESS | andar | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_ENTRAR_GUARDA_DARKNESS | bloquear | 8 | 3->3 | 3 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_DARKNESS | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_PASSO_DARKNESS | bloquear | 8 | 6->6 | 1 | 6 | 29 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_DARKNESS | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_CORRIDA_INICIO_DARKNESS | correr | 10 | 6->6 | 0 | 6 | 43 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_DARKNESS | correr | 10 | 7->7 | 2 | 7 | 41 | 0 |

## Batuta (folha D) — pasta rodolpho

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 57; subquadros 862 -> 862; soma de poses distintas por clip 250 -> 261
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (8), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (12), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_BATUTA_SOCO_PESADO | golpes | 16 | 5->5 | 11 | 5 | 101 | 5 |
| CLIP_BATUTA_SOCO_BAIXO | golpes | 16 | 2->3 | 10 | 3 | 101 | 5 |
| CLIP_BATUTA_SOCO_AEREO | golpes | 16 | 2->4 | 9 | 4 | 100 | 5 |
| CLIP_BATUTA_CHUTE_PESADO | golpes | 18 | 3->3 | 14 | 3 | 114 | 5 |
| CLIP_BATUTA_RASTEIRA | golpes | 18 | 2->3 | 12 | 3 | 114 | 5 |
| CLIP_BATUTA_CHUTE_AEREO | golpes | 18 | 2->4 | 11 | 4 | 112 | 5 |
| CLIP_BATUTA_EMPURRAO_CD | golpes | 18 | 3->3 | 14 | 3 | 114 | 5 |
| CLIP_BATUTA_PUNHO_SISMICO | golpes | 16 | 5->5 | 11 | 5 | 100 | 5 |
| CLIP_BATUTA_PUNHO_SISMICO_FORTE | golpes | 16 | 4->4 | 12 | 4 | 101 | 5 |
| CLIP_BATUTA_AGARRAO_FORTE | golpes | 16 | 4->4 | 12 | 4 | 100 | 5 |
| CLIP_BATUTA_OMBRADA | golpes | 16 | 4->4 | 12 | 4 | 101 | 5 |
| CLIP_BATUTA_RECUO_GUARDA | bloquear | 16 | 3->3 | 13 | 3 | 99 | 5 |
| CLIP_BATUTA_ONDA_GIGANTE | golpes | 16 | 5->5 | 11 | 5 | 101 | 5 |
| CLIP_ENTRADA_BATUTA | entrada | 22 | 6->6 | 15 | 6 | 64 | 0 |
| CLIP_TAUNT_BATUTA | taunt | 22 | 6->6 | 15 | 6 | 64 | 0 |
| CLIP_VITORIA_BATUTA | vitoria | 26 | 6->6 | 19 | 6 | 76 | 0 |
| CLIP_MAX_BATUTA | max | 22 | 6->6 | 15 | 6 | 103 | 0 |
| CLIP_IDLE_BATUTA | idle | 40 | 2->3 | 32 | 3 | 119 | 0 |
| CLIP_ANDAR_BATUTA | andar | 30 | 6->6 | 0 | 6 | 88 | 0 |
| CLIP_CORRER_BATUTA | correr | 18 | 6->6 | 0 | 6 | 96 | 0 |
| CLIP_PULAR_BATUTA | pular | 16 | 4->4 | 12 | 4 | 65 | 0 |
| CLIP_APANHAR_BATUTA | apanhar | 17 | 6->6 | 11 | 6 | 88 | 0 |
| CLIP_APANHAR_AEREO_BATUTA | apanhar | 17 | 7->7 | 10 | 7 | 89 | 0 |
| CLIP_TONTO_BATUTA | tonto | 36 | 2->2 | 0 | 2 | 155 | 0 |
| CLIP_BLOQUEAR_BATUTA | bloquear | 13 | 3->3 | 8 | 3 | 58 | 0 |
| CLIP_BLOQUEAR_AGACHADO_BATUTA | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_BATUTA | agachar | 15 | 2->3 | 10 | 3 | 44 | 0 |
| CLIP_CAIR_BATUTA | cair | 26 | 5->5 | 21 | 5 | 112 | 0 |
| CLIP_LEVANTAR_BATUTA | levantar | 20 | 4->5 | 15 | 5 | 57 | 0 |
| CLIP_ROLAMENTO_BATUTA | cair | 24 | 5->5 | 16 | 5 | 115 | 0 |
| CLIP_ESQUIVA_BATUTA | esquiva | 27 | 7->7 | 17 | 7 | 132 | 0 |
| CLIP_REC_AEREA_BATUTA | esquiva | 18 | 6->6 | 12 | 6 | 85 | 0 |
| CLIP_DASH_TRAS_BATUTA | dash | 12 | 6->6 | 3 | 6 | 51 | 0 |
| CLIP_VIRAR_BATUTA | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_AGACHADO_BATUTA | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_DEFESA_BATUTA | virar | 8 | 3->3 | 1 | 3 | 30 | 0 |
| CLIP_VIRAR_CORRIDA_BATUTA | correr | 10 | 6->6 | 0 | 6 | 42 | 0 |
| CLIP_DESCER_BATUTA | agachar | 8 | 3->4 | 4 | 4 | 32 | 0 |
| CLIP_SUBIR_BATUTA | agachar | 8 | 3->4 | 4 | 4 | 32 | 0 |
| CLIP_DESCER_DEFESA_BATUTA | agachar | 8 | 5->5 | 3 | 5 | 32 | 0 |
| CLIP_SUBIR_DEFESA_BATUTA | agachar | 8 | 5->5 | 3 | 5 | 32 | 0 |
| CLIP_DASH_FRENTE_BATUTA | dash | 11 | 7->7 | 3 | 7 | 52 | 0 |
| CLIP_FREDA_BATUTA | dash | 10 | 6->6 | 4 | 6 | 40 | 0 |
| CLIP_PRE_PULO_BATUTA | pular | 5 | 2->2 | 3 | 2 | 17 | 0 |
| CLIP_POUSO_BATUTA | pular | 11 | 3->3 | 8 | 3 | 34 | 0 |
| CLIP_POUSO_CORRIDA_BATUTA | correr | 11 | 7->7 | 4 | 7 | 42 | 0 |
| CLIP_POUSO_ANDAR_BATUTA | andar | 11 | 6->6 | 5 | 6 | 35 | 0 |
| CLIP_POUSO_AGACHADO_BATUTA | pular | 11 | 5->5 | 6 | 5 | 34 | 0 |
| CLIP_ANDAR_INICIO_BATUTA | andar | 8 | 6->6 | 2 | 6 | 28 | 0 |
| CLIP_ANDAR_FIM_BATUTA | andar | 8 | 4->4 | 4 | 4 | 28 | 0 |
| CLIP_ENTRAR_GUARDA_BATUTA | bloquear | 8 | 3->3 | 3 | 3 | 27 | 0 |
| CLIP_SAIR_GUARDA_BATUTA | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_PASSO_BATUTA | bloquear | 8 | 6->6 | 1 | 6 | 30 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_BATUTA | bloquear | 8 | 3->3 | 5 | 3 | 28 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_BATUTA | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_CORRIDA_INICIO_BATUTA | correr | 10 | 6->6 | 0 | 6 | 48 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_BATUTA | correr | 10 | 7->7 | 2 | 7 | 44 | 0 |

## Nuscas (folha D) — pasta nuscas

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 57; subquadros 892 -> 892; soma de poses distintas por clip 260 -> 270
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (13), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_NUSCAS_SOCO_GIRATORIO | golpes | 16 | 3->3 | 12 | 3 | 97 | 5 |
| CLIP_NUSCAS_SOCO_BAIXO | golpes | 16 | 2->3 | 10 | 3 | 101 | 5 |
| CLIP_NUSCAS_SOCO_AEREO | golpes | 16 | 2->4 | 9 | 4 | 100 | 5 |
| CLIP_NUSCAS_CHUTE_RODADO | golpes | 18 | 5->5 | 13 | 5 | 110 | 5 |
| CLIP_NUSCAS_RASTEIRA | golpes | 18 | 2->3 | 12 | 3 | 114 | 5 |
| CLIP_NUSCAS_CHUTE_AEREO | golpes | 18 | 2->4 | 11 | 4 | 114 | 5 |
| CLIP_NUSCAS_EMPURRAO_CD | golpes | 18 | 3->3 | 14 | 3 | 114 | 5 |
| CLIP_NUSCAS_GIRO_TROCA_LADO | golpes | 21 | 5->5 | 16 | 5 | 139 | 5 |
| CLIP_NUSCAS_CHUTE_RODADO_FORTE | golpes | 21 | 5->5 | 16 | 5 | 141 | 5 |
| CLIP_NUSCAS_GIRO_MUDA_LADO | golpes | 21 | 5->5 | 16 | 5 | 137 | 5 |
| CLIP_NUSCAS_GIRO_AVANCANDO | golpes | 21 | 5->5 | 16 | 5 | 137 | 5 |
| CLIP_NUSCAS_GIRO_RECUO | golpes | 21 | 5->5 | 16 | 5 | 138 | 5 |
| CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL | golpes | 21 | 5->5 | 16 | 5 | 139 | 5 |
| CLIP_ENTRADA_NUSCAS | entrada | 22 | 6->6 | 15 | 6 | 66 | 0 |
| CLIP_TAUNT_NUSCAS | taunt | 22 | 3->3 | 18 | 3 | 66 | 0 |
| CLIP_VITORIA_NUSCAS | vitoria | 26 | 5->5 | 20 | 5 | 78 | 0 |
| CLIP_MAX_NUSCAS | max | 22 | 5->5 | 17 | 5 | 105 | 0 |
| CLIP_IDLE_NUSCAS | idle | 40 | 3->3 | 32 | 3 | 118 | 0 |
| CLIP_ANDAR_NUSCAS | andar | 30 | 6->6 | 0 | 6 | 90 | 0 |
| CLIP_CORRER_NUSCAS | correr | 18 | 6->6 | 0 | 6 | 80 | 0 |
| CLIP_PULAR_NUSCAS | pular | 16 | 4->4 | 12 | 4 | 67 | 0 |
| CLIP_APANHAR_NUSCAS | apanhar | 17 | 6->6 | 11 | 6 | 90 | 0 |
| CLIP_APANHAR_AEREO_NUSCAS | apanhar | 17 | 7->7 | 10 | 7 | 90 | 0 |
| CLIP_TONTO_NUSCAS | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_NUSCAS | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_NUSCAS | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_NUSCAS | agachar | 15 | 2->3 | 10 | 3 | 44 | 0 |
| CLIP_CAIR_NUSCAS | cair | 26 | 5->5 | 21 | 5 | 114 | 0 |
| CLIP_LEVANTAR_NUSCAS | levantar | 20 | 4->5 | 15 | 5 | 60 | 0 |
| CLIP_ROLAMENTO_NUSCAS | cair | 24 | 5->5 | 16 | 5 | 118 | 0 |
| CLIP_ESQUIVA_NUSCAS | esquiva | 27 | 7->7 | 17 | 7 | 133 | 0 |
| CLIP_REC_AEREA_NUSCAS | esquiva | 18 | 6->6 | 12 | 6 | 88 | 0 |
| CLIP_DASH_TRAS_NUSCAS | dash | 12 | 6->6 | 3 | 6 | 57 | 0 |
| CLIP_VIRAR_NUSCAS | virar | 8 | 3->3 | 3 | 3 | 34 | 0 |
| CLIP_VIRAR_AGACHADO_NUSCAS | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_DEFESA_NUSCAS | virar | 8 | 3->3 | 1 | 3 | 36 | 0 |
| CLIP_VIRAR_CORRIDA_NUSCAS | correr | 10 | 6->6 | 0 | 6 | 46 | 0 |
| CLIP_DESCER_NUSCAS | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_NUSCAS | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_DESCER_DEFESA_NUSCAS | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_DEFESA_NUSCAS | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_DASH_FRENTE_NUSCAS | dash | 11 | 7->7 | 3 | 7 | 54 | 0 |
| CLIP_FREDA_NUSCAS | dash | 10 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_PRE_PULO_NUSCAS | pular | 5 | 2->2 | 3 | 2 | 19 | 0 |
| CLIP_POUSO_NUSCAS | pular | 11 | 4->4 | 7 | 4 | 37 | 0 |
| CLIP_POUSO_CORRIDA_NUSCAS | correr | 11 | 7->7 | 4 | 7 | 44 | 0 |
| CLIP_POUSO_ANDAR_NUSCAS | andar | 11 | 6->6 | 5 | 6 | 37 | 0 |
| CLIP_POUSO_AGACHADO_NUSCAS | pular | 11 | 5->5 | 6 | 5 | 37 | 0 |
| CLIP_ANDAR_INICIO_NUSCAS | andar | 8 | 7->7 | 1 | 7 | 30 | 0 |
| CLIP_ANDAR_FIM_NUSCAS | andar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_ENTRAR_GUARDA_NUSCAS | bloquear | 8 | 4->4 | 2 | 4 | 30 | 0 |
| CLIP_SAIR_GUARDA_NUSCAS | bloquear | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_SAIR_GUARDA_PASSO_NUSCAS | bloquear | 8 | 6->6 | 1 | 6 | 31 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_NUSCAS | bloquear | 8 | 3->3 | 5 | 3 | 31 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_NUSCAS | bloquear | 8 | 3->3 | 5 | 3 | 30 | 0 |
| CLIP_CORRIDA_INICIO_NUSCAS | correr | 10 | 6->6 | 0 | 6 | 48 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_NUSCAS | correr | 10 | 8->8 | 1 | 8 | 46 | 0 |

## Alex (folha D) — pasta alex

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 57; subquadros 892 -> 892; soma de poses distintas por clip 253 -> 263
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (13), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_ALEX_SOCO_PRECISO | golpes | 16 | 3->3 | 12 | 3 | 94 | 5 |
| CLIP_ALEX_SOCO_BAIXO | golpes | 16 | 2->3 | 10 | 3 | 100 | 5 |
| CLIP_ALEX_SOCO_AEREO | golpes | 16 | 2->4 | 9 | 4 | 93 | 5 |
| CLIP_ALEX_CHUTE_BAIXO | golpes | 18 | 3->3 | 14 | 3 | 112 | 5 |
| CLIP_ALEX_RASTEIRA | golpes | 18 | 3->4 | 10 | 4 | 113 | 5 |
| CLIP_ALEX_CHUTE_AEREO | golpes | 18 | 2->4 | 11 | 4 | 109 | 5 |
| CLIP_ALEX_EMPURRAO_CD | golpes | 18 | 4->4 | 14 | 4 | 111 | 5 |
| CLIP_ALEX_AVANCO_BAIXO | golpes | 21 | 4->4 | 17 | 4 | 140 | 5 |
| CLIP_ALEX_AVANCO_BAIXO_FORTE | golpes | 21 | 4->4 | 17 | 4 | 140 | 5 |
| CLIP_ALEX_SUMICO_COSTAS | golpes | 21 | 4->4 | 17 | 4 | 139 | 5 |
| CLIP_ALEX_AVANCO_RAPIDO | golpes | 21 | 4->4 | 17 | 4 | 139 | 5 |
| CLIP_ALEX_SUMICO_CURTO | golpes | 21 | 4->4 | 17 | 4 | 137 | 5 |
| CLIP_ALEX_CORTE_COSTAS | golpes | 21 | 5->5 | 16 | 5 | 133 | 5 |
| CLIP_ENTRADA_ALEX | entrada | 22 | 5->5 | 17 | 5 | 66 | 0 |
| CLIP_TAUNT_ALEX | taunt | 22 | 3->3 | 18 | 3 | 66 | 0 |
| CLIP_VITORIA_ALEX | vitoria | 26 | 3->3 | 23 | 3 | 78 | 0 |
| CLIP_MAX_ALEX | max | 22 | 5->5 | 17 | 5 | 105 | 0 |
| CLIP_IDLE_ALEX | idle | 40 | 3->3 | 32 | 3 | 120 | 0 |
| CLIP_ANDAR_ALEX | andar | 30 | 6->6 | 0 | 6 | 90 | 0 |
| CLIP_CORRER_ALEX | correr | 18 | 6->6 | 0 | 6 | 98 | 0 |
| CLIP_PULAR_ALEX | pular | 16 | 4->4 | 12 | 4 | 67 | 0 |
| CLIP_APANHAR_ALEX | apanhar | 17 | 6->6 | 11 | 6 | 90 | 0 |
| CLIP_APANHAR_AEREO_ALEX | apanhar | 17 | 7->7 | 10 | 7 | 90 | 0 |
| CLIP_TONTO_ALEX | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_ALEX | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_ALEX | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_ALEX | agachar | 15 | 2->3 | 10 | 3 | 45 | 0 |
| CLIP_CAIR_ALEX | cair | 26 | 5->5 | 21 | 5 | 115 | 0 |
| CLIP_LEVANTAR_ALEX | levantar | 20 | 4->5 | 15 | 5 | 60 | 0 |
| CLIP_ROLAMENTO_ALEX | cair | 24 | 5->5 | 16 | 5 | 118 | 0 |
| CLIP_ESQUIVA_ALEX | esquiva | 27 | 7->7 | 17 | 7 | 135 | 0 |
| CLIP_REC_AEREA_ALEX | esquiva | 18 | 7->7 | 11 | 7 | 88 | 0 |
| CLIP_DASH_TRAS_ALEX | dash | 12 | 6->6 | 3 | 6 | 57 | 0 |
| CLIP_VIRAR_ALEX | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_AGACHADO_ALEX | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_DEFESA_ALEX | virar | 8 | 3->3 | 1 | 3 | 36 | 0 |
| CLIP_VIRAR_CORRIDA_ALEX | correr | 10 | 6->6 | 0 | 6 | 46 | 0 |
| CLIP_DESCER_ALEX | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_ALEX | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_DESCER_DEFESA_ALEX | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_DEFESA_ALEX | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_DASH_FRENTE_ALEX | dash | 11 | 7->7 | 3 | 7 | 54 | 0 |
| CLIP_FREDA_ALEX | dash | 10 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_PRE_PULO_ALEX | pular | 5 | 2->2 | 3 | 2 | 19 | 0 |
| CLIP_POUSO_ALEX | pular | 11 | 4->4 | 7 | 4 | 37 | 0 |
| CLIP_POUSO_CORRIDA_ALEX | correr | 11 | 7->7 | 4 | 7 | 44 | 0 |
| CLIP_POUSO_ANDAR_ALEX | andar | 11 | 6->6 | 5 | 6 | 37 | 0 |
| CLIP_POUSO_AGACHADO_ALEX | pular | 11 | 5->5 | 6 | 5 | 37 | 0 |
| CLIP_ANDAR_INICIO_ALEX | andar | 8 | 7->7 | 1 | 7 | 30 | 0 |
| CLIP_ANDAR_FIM_ALEX | andar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_ENTRAR_GUARDA_ALEX | bloquear | 8 | 4->4 | 2 | 4 | 30 | 0 |
| CLIP_SAIR_GUARDA_ALEX | bloquear | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_SAIR_GUARDA_PASSO_ALEX | bloquear | 8 | 6->6 | 1 | 6 | 31 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_ALEX | bloquear | 8 | 3->3 | 5 | 3 | 31 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_ALEX | bloquear | 8 | 3->3 | 5 | 3 | 30 | 0 |
| CLIP_CORRIDA_INICIO_ALEX | correr | 10 | 6->6 | 0 | 6 | 48 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_ALEX | correr | 10 | 8->8 | 1 | 8 | 46 | 0 |

## Piu (folha C, cordao dourado reto) — pasta piu

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 57; subquadros 892 -> 892; soma de poses distintas por clip 257 -> 266
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (13), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_PIU_SOCO_ESFORCADO | golpes | 16 | 5->5 | 11 | 5 | 99 | 5 |
| CLIP_PIU_SOCO_BAIXO | golpes | 16 | 5->5 | 11 | 5 | 101 | 5 |
| CLIP_PIU_SOCO_AEREO | golpes | 16 | 3->5 | 8 | 5 | 99 | 5 |
| CLIP_PIU_CHUTE_RODADO | golpes | 18 | 3->3 | 14 | 3 | 111 | 5 |
| CLIP_PIU_RASTEIRA | golpes | 18 | 3->4 | 10 | 4 | 114 | 5 |
| CLIP_PIU_CHUTE_AEREO | golpes | 18 | 2->4 | 11 | 4 | 111 | 5 |
| CLIP_PIU_EMPURRAO_CD | golpes | 18 | 5->5 | 13 | 5 | 112 | 5 |
| CLIP_PIU_RODADO_ESFORCADO | golpes | 21 | 4->4 | 17 | 4 | 139 | 5 |
| CLIP_PIU_RODADO_FORTE | golpes | 21 | 4->4 | 17 | 4 | 141 | 5 |
| CLIP_PIU_ESFORCO | golpes | 21 | 4->4 | 17 | 4 | 140 | 5 |
| CLIP_PIU_RODADO_CURTO | golpes | 21 | 4->4 | 17 | 4 | 141 | 5 |
| CLIP_PIU_RECUO_TROPECANDO | golpes | 21 | 4->4 | 17 | 4 | 140 | 5 |
| CLIP_PIU_BEAT_FINAL | golpes | 21 | 5->5 | 16 | 5 | 140 | 5 |
| CLIP_ENTRADA_PIU | entrada | 22 | 4->4 | 18 | 4 | 66 | 0 |
| CLIP_TAUNT_PIU | taunt | 22 | 3->3 | 18 | 3 | 66 | 0 |
| CLIP_VITORIA_PIU | vitoria | 26 | 3->3 | 22 | 3 | 78 | 0 |
| CLIP_MAX_PIU | max | 22 | 4->4 | 18 | 4 | 105 | 0 |
| CLIP_IDLE_PIU | idle | 40 | 3->3 | 32 | 3 | 120 | 0 |
| CLIP_ANDAR_PIU | andar | 30 | 6->6 | 0 | 6 | 90 | 0 |
| CLIP_CORRER_PIU | correr | 18 | 6->6 | 0 | 6 | 80 | 0 |
| CLIP_PULAR_PIU | pular | 16 | 4->4 | 12 | 4 | 67 | 0 |
| CLIP_APANHAR_PIU | apanhar | 17 | 6->6 | 11 | 6 | 90 | 0 |
| CLIP_APANHAR_AEREO_PIU | apanhar | 17 | 7->7 | 10 | 7 | 90 | 0 |
| CLIP_TONTO_PIU | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_PIU | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_PIU | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_PIU | agachar | 15 | 2->3 | 10 | 3 | 45 | 0 |
| CLIP_CAIR_PIU | cair | 26 | 5->5 | 21 | 5 | 115 | 0 |
| CLIP_LEVANTAR_PIU | levantar | 20 | 4->5 | 15 | 5 | 60 | 0 |
| CLIP_ROLAMENTO_PIU | cair | 24 | 5->5 | 16 | 5 | 118 | 0 |
| CLIP_ESQUIVA_PIU | esquiva | 27 | 7->7 | 17 | 7 | 133 | 0 |
| CLIP_REC_AEREA_PIU | esquiva | 18 | 6->6 | 12 | 6 | 88 | 0 |
| CLIP_DASH_TRAS_PIU | dash | 12 | 6->6 | 3 | 6 | 57 | 0 |
| CLIP_VIRAR_PIU | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_AGACHADO_PIU | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_DEFESA_PIU | virar | 8 | 3->3 | 1 | 3 | 36 | 0 |
| CLIP_VIRAR_CORRIDA_PIU | correr | 10 | 6->6 | 0 | 6 | 46 | 0 |
| CLIP_DESCER_PIU | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_PIU | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_DESCER_DEFESA_PIU | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_DEFESA_PIU | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_DASH_FRENTE_PIU | dash | 11 | 7->7 | 3 | 7 | 54 | 0 |
| CLIP_FREDA_PIU | dash | 10 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_PRE_PULO_PIU | pular | 5 | 2->2 | 3 | 2 | 19 | 0 |
| CLIP_POUSO_PIU | pular | 11 | 4->4 | 7 | 4 | 37 | 0 |
| CLIP_POUSO_CORRIDA_PIU | correr | 11 | 7->7 | 4 | 7 | 44 | 0 |
| CLIP_POUSO_ANDAR_PIU | andar | 11 | 6->6 | 5 | 6 | 37 | 0 |
| CLIP_POUSO_AGACHADO_PIU | pular | 11 | 5->5 | 6 | 5 | 37 | 0 |
| CLIP_ANDAR_INICIO_PIU | andar | 8 | 7->7 | 1 | 7 | 30 | 0 |
| CLIP_ANDAR_FIM_PIU | andar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_ENTRAR_GUARDA_PIU | bloquear | 8 | 4->4 | 2 | 4 | 30 | 0 |
| CLIP_SAIR_GUARDA_PIU | bloquear | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_SAIR_GUARDA_PASSO_PIU | bloquear | 8 | 6->6 | 1 | 6 | 31 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_PIU | bloquear | 8 | 3->3 | 5 | 3 | 31 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_PIU | bloquear | 8 | 3->3 | 5 | 3 | 30 | 0 |
| CLIP_CORRIDA_INICIO_PIU | correr | 10 | 6->6 | 0 | 6 | 48 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_PIU | correr | 10 | 8->8 | 1 | 8 | 46 | 0 |

## Mushi (folha E) — pasta mushi

- sprites: 65 arquivos, 64 hashes distintos
- clips proprios/assinatura: 57; subquadros 862 -> 862; soma de poses distintas por clip 251 -> 260
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (13), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_MUSHI_PALMA_JUDO | golpes | 16 | 4->4 | 12 | 4 | 98 | 5 |
| CLIP_MUSHI_PALMA_BAIXA | golpes | 16 | 4->4 | 12 | 4 | 101 | 5 |
| CLIP_MUSHI_PALMA_AEREA | golpes | 16 | 2->4 | 9 | 4 | 100 | 5 |
| CLIP_MUSHI_CHUTE_JUDO | golpes | 18 | 3->3 | 14 | 3 | 111 | 5 |
| CLIP_MUSHI_RASTEIRA_JUDO | golpes | 18 | 3->4 | 10 | 4 | 114 | 5 |
| CLIP_MUSHI_CHUTE_AEREO | golpes | 18 | 2->4 | 11 | 4 | 112 | 5 |
| CLIP_MUSHI_EMPURRAO_CD | golpes | 18 | 4->4 | 14 | 4 | 111 | 5 |
| CLIP_MUSHI_PROJECAO | golpes | 16 | 4->4 | 12 | 4 | 98 | 5 |
| CLIP_MUSHI_QUEDA_PESADA | golpes | 16 | 4->4 | 12 | 4 | 100 | 5 |
| CLIP_MUSHI_CONTRA_ATAQUE | golpes | 16 | 4->4 | 12 | 4 | 98 | 5 |
| CLIP_MUSHI_AVANCO_AGARRAO | golpes | 16 | 4->4 | 12 | 4 | 97 | 5 |
| CLIP_MUSHI_POSTURA_RECUO | golpes | 16 | 3->3 | 13 | 3 | 99 | 5 |
| CLIP_MUSHI_JUDO_LONGE | golpes | 16 | 4->4 | 12 | 4 | 98 | 5 |
| CLIP_ENTRADA_MUSHI | entrada | 22 | 3->3 | 18 | 3 | 66 | 0 |
| CLIP_TAUNT_MUSHI | taunt | 22 | 4->4 | 18 | 4 | 66 | 0 |
| CLIP_VITORIA_MUSHI | vitoria | 26 | 3->3 | 22 | 3 | 78 | 0 |
| CLIP_MAX_MUSHI | max | 22 | 4->4 | 18 | 4 | 105 | 0 |
| CLIP_IDLE_MUSHI | idle | 40 | 3->3 | 32 | 3 | 120 | 0 |
| CLIP_ANDAR_MUSHI | andar | 30 | 6->6 | 0 | 6 | 90 | 0 |
| CLIP_CORRER_MUSHI | correr | 18 | 6->6 | 0 | 6 | 98 | 0 |
| CLIP_PULAR_MUSHI | pular | 16 | 4->4 | 12 | 4 | 67 | 0 |
| CLIP_APANHAR_MUSHI | apanhar | 17 | 6->6 | 11 | 6 | 90 | 0 |
| CLIP_APANHAR_AEREO_MUSHI | apanhar | 17 | 7->7 | 10 | 7 | 90 | 0 |
| CLIP_TONTO_MUSHI | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_MUSHI | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_MUSHI | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_MUSHI | agachar | 15 | 2->3 | 10 | 3 | 45 | 0 |
| CLIP_CAIR_MUSHI | cair | 26 | 5->5 | 21 | 5 | 115 | 0 |
| CLIP_LEVANTAR_MUSHI | levantar | 20 | 4->5 | 15 | 5 | 60 | 0 |
| CLIP_ROLAMENTO_MUSHI | cair | 24 | 5->5 | 16 | 5 | 118 | 0 |
| CLIP_ESQUIVA_MUSHI | esquiva | 27 | 7->7 | 17 | 7 | 135 | 0 |
| CLIP_REC_AEREA_MUSHI | esquiva | 18 | 6->6 | 12 | 6 | 88 | 0 |
| CLIP_DASH_TRAS_MUSHI | dash | 12 | 6->6 | 3 | 6 | 57 | 0 |
| CLIP_VIRAR_MUSHI | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_AGACHADO_MUSHI | virar | 8 | 3->3 | 3 | 3 | 36 | 0 |
| CLIP_VIRAR_DEFESA_MUSHI | virar | 8 | 3->3 | 1 | 3 | 36 | 0 |
| CLIP_VIRAR_CORRIDA_MUSHI | correr | 10 | 6->6 | 0 | 6 | 46 | 0 |
| CLIP_DESCER_MUSHI | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_MUSHI | agachar | 8 | 4->5 | 3 | 5 | 36 | 0 |
| CLIP_DESCER_DEFESA_MUSHI | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_SUBIR_DEFESA_MUSHI | agachar | 8 | 5->5 | 3 | 5 | 36 | 0 |
| CLIP_DASH_FRENTE_MUSHI | dash | 11 | 7->7 | 3 | 7 | 54 | 0 |
| CLIP_FREDA_MUSHI | dash | 10 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_PRE_PULO_MUSHI | pular | 5 | 2->2 | 3 | 2 | 19 | 0 |
| CLIP_POUSO_MUSHI | pular | 11 | 4->4 | 7 | 4 | 37 | 0 |
| CLIP_POUSO_CORRIDA_MUSHI | correr | 11 | 7->7 | 4 | 7 | 44 | 0 |
| CLIP_POUSO_ANDAR_MUSHI | andar | 11 | 6->6 | 5 | 6 | 37 | 0 |
| CLIP_POUSO_AGACHADO_MUSHI | pular | 11 | 5->5 | 6 | 5 | 37 | 0 |
| CLIP_ANDAR_INICIO_MUSHI | andar | 8 | 7->7 | 1 | 7 | 30 | 0 |
| CLIP_ANDAR_FIM_MUSHI | andar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_ENTRAR_GUARDA_MUSHI | bloquear | 8 | 4->4 | 2 | 4 | 30 | 0 |
| CLIP_SAIR_GUARDA_MUSHI | bloquear | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_SAIR_GUARDA_PASSO_MUSHI | bloquear | 8 | 6->6 | 1 | 6 | 31 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI | bloquear | 8 | 3->3 | 5 | 3 | 31 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_MUSHI | bloquear | 8 | 3->3 | 5 | 3 | 30 | 0 |
| CLIP_CORRIDA_INICIO_MUSHI | correr | 10 | 6->6 | 0 | 6 | 48 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_MUSHI | correr | 10 | 8->8 | 1 | 8 | 46 | 0 |

## Sombra (folha D) — pasta sombra

- sprites: 65 arquivos, 62 hashes distintos
- clips proprios/assinatura: 58; subquadros 905 -> 905; soma de poses distintas por clip 264 -> 270
- estados cobertos: agachar (5), andar (4), apanhar (2), bloquear (7), cair (2), correr (5), dash (3), entrada (1), esquiva (2), golpes (14), idle (1), levantar (1), max (1), pular (4), taunt (1), tonto (1), virar (3), vitoria (1)

| clip | estado | sub | distinto antes->depois | derivado | reuso | transf. | hit |
|---|---|---|---|---|---|---|---|
| CLIP_GARRA_CRUZADA | golpes | 16 | 5->5 | 8 | 5 | 95 | 5 |
| CLIP_GARRA_BAIXA | golpes | 16 | 2->3 | 10 | 3 | 101 | 5 |
| CLIP_GARRA_GANCHO | golpes | 18 | 4->4 | 11 | 4 | 108 | 5 |
| CLIP_GARRA_RASTEIRA | golpes | 18 | 2->3 | 12 | 3 | 112 | 5 |
| CLIP_GARRAS_REKKA2 | golpes | 21 | 4->4 | 14 | 4 | 137 | 5 |
| CLIP_GARRAS_REKKA3 | golpes | 21 | 5->5 | 13 | 5 | 136 | 5 |
| CLIP_GARRA_RECUO | golpes | 21 | 5->5 | 15 | 5 | 136 | 5 |
| CLIP_GARRA_REKKA1 | golpes | 21 | 5->5 | 13 | 5 | 134 | 5 |
| CLIP_TELEPORTE_SOMBRIO | golpes | 21 | 5->5 | 15 | 5 | 125 | 5 |
| CLIP_GARRA_AEREA | golpes | 16 | 4->4 | 9 | 4 | 98 | 5 |
| CLIP_GARRA_AEREA_CRUZADA | golpes | 18 | 4->4 | 11 | 4 | 103 | 5 |
| CLIP_GARRA_EMPURRAO_CD | golpes | 18 | 6->6 | 11 | 6 | 91 | 5 |
| CLIP_GARRA_DESCENDENTE | golpes | 16 | 4->4 | 9 | 4 | 98 | 5 |
| CLIP_GARRA_LARGO | golpes | 18 | 4->4 | 11 | 4 | 110 | 5 |
| CLIP_ENTRADA_SOMBRA | entrada | 22 | 6->6 | 12 | 6 | 32 | 0 |
| CLIP_TAUNT_SOMBRA | taunt | 22 | 6->6 | 12 | 6 | 58 | 0 |
| CLIP_VITORIA_SOMBRA | vitoria | 26 | 5->5 | 19 | 5 | 71 | 0 |
| CLIP_MAX_SOMBRA | max | 22 | 6->6 | 14 | 6 | 100 | 0 |
| CLIP_IDLE_SOMBRA | idle | 40 | 2->2 | 32 | 2 | 120 | 0 |
| CLIP_ANDAR_SOMBRA | andar | 30 | 6->6 | 0 | 6 | 120 | 0 |
| CLIP_CORRER_SOMBRA | correr | 18 | 6->6 | 0 | 6 | 108 | 0 |
| CLIP_PULAR_SOMBRA | pular | 16 | 4->4 | 12 | 4 | 75 | 0 |
| CLIP_APANHAR_SOMBRA | apanhar | 17 | 6->6 | 11 | 6 | 89 | 0 |
| CLIP_APANHAR_AEREO_SOMBRA | apanhar | 17 | 7->7 | 10 | 7 | 93 | 0 |
| CLIP_TONTO_SOMBRA | tonto | 36 | 2->2 | 0 | 2 | 160 | 0 |
| CLIP_BLOQUEAR_SOMBRA | bloquear | 13 | 3->3 | 8 | 3 | 59 | 0 |
| CLIP_BLOQUEAR_AGACHADO_SOMBRA | bloquear | 13 | 3->3 | 10 | 3 | 59 | 0 |
| CLIP_AGACHAR_SOMBRA | agachar | 15 | 2->3 | 10 | 3 | 45 | 0 |
| CLIP_CAIR_SOMBRA | cair | 26 | 5->5 | 21 | 5 | 84 | 0 |
| CLIP_LEVANTAR_SOMBRA | levantar | 20 | 4->5 | 15 | 5 | 58 | 0 |
| CLIP_ROLAMENTO_SOMBRA | cair | 24 | 5->5 | 16 | 5 | 113 | 0 |
| CLIP_ESQUIVA_SOMBRA | esquiva | 27 | 7->7 | 17 | 7 | 128 | 0 |
| CLIP_REC_AEREA_SOMBRA | esquiva | 18 | 6->6 | 12 | 6 | 83 | 0 |
| CLIP_DASH_TRAS_SOMBRA | dash | 12 | 6->6 | 3 | 6 | 51 | 0 |
| CLIP_VIRAR_SOMBRA | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_AGACHADO_SOMBRA | virar | 8 | 3->3 | 3 | 3 | 30 | 0 |
| CLIP_VIRAR_DEFESA_SOMBRA | virar | 8 | 3->3 | 1 | 3 | 30 | 0 |
| CLIP_VIRAR_CORRIDA_SOMBRA | correr | 10 | 6->6 | 0 | 6 | 50 | 0 |
| CLIP_DESCER_SOMBRA | agachar | 8 | 3->4 | 4 | 4 | 30 | 0 |
| CLIP_SUBIR_SOMBRA | agachar | 8 | 3->4 | 4 | 4 | 30 | 0 |
| CLIP_DESCER_DEFESA_SOMBRA | agachar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_SUBIR_DEFESA_SOMBRA | agachar | 8 | 5->5 | 3 | 5 | 30 | 0 |
| CLIP_DASH_FRENTE_SOMBRA | dash | 11 | 7->7 | 3 | 7 | 42 | 0 |
| CLIP_FREDA_SOMBRA | dash | 10 | 6->6 | 4 | 6 | 36 | 0 |
| CLIP_PRE_PULO_SOMBRA | pular | 5 | 2->2 | 3 | 2 | 13 | 0 |
| CLIP_POUSO_SOMBRA | pular | 11 | 3->3 | 8 | 3 | 37 | 0 |
| CLIP_POUSO_CORRIDA_SOMBRA | correr | 11 | 7->7 | 4 | 7 | 41 | 0 |
| CLIP_POUSO_ANDAR_SOMBRA | andar | 11 | 6->6 | 5 | 6 | 38 | 0 |
| CLIP_POUSO_AGACHADO_SOMBRA | pular | 11 | 5->5 | 6 | 5 | 36 | 0 |
| CLIP_ANDAR_INICIO_SOMBRA | andar | 8 | 6->6 | 2 | 6 | 26 | 0 |
| CLIP_ANDAR_FIM_SOMBRA | andar | 8 | 4->4 | 4 | 4 | 29 | 0 |
| CLIP_ENTRAR_GUARDA_SOMBRA | bloquear | 8 | 3->3 | 3 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_SOMBRA | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_PASSO_SOMBRA | bloquear | 8 | 6->6 | 1 | 6 | 29 | 0 |
| CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_SAIR_GUARDA_AGACHADO_SOMBRA | bloquear | 8 | 3->3 | 5 | 3 | 26 | 0 |
| CLIP_CORRIDA_INICIO_SOMBRA | correr | 10 | 6->6 | 0 | 6 | 43 | 0 |
| CLIP_CORRIDA_INICIO_PARADO_SOMBRA | correr | 10 | 7->7 | 2 | 7 | 41 | 0 |

## Lacunas honestas restantes

- tonto dos sete: 2 poses distintas (tonto/tonto2) em 36 subquadros; o resto e transformacao de codigo. Sem terceira pose aprovada, nao inventamos morph (borraria o rosto).
- idle do Sombra: 2 poses; idle3 dele e agachado de garra, nao serve de idle.
- cair6 dos seis e byte-identico a levantar: religar nao muda o visual deles (so o do Sombra, onde e distinto).
- 58,0% das transicoes ainda repetem a mesma pose com inbetween derivado; nao e desenho a mao quadro a quadro padrao KOF 2002.
