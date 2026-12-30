# Triplo2 do Rafael Magrão — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do Rafael Magrão (ordem dos novos Rafael, Gil, Jão,
PV). Rafael 48 → **72 poses novas distintas**. Versões locais NÃO
subidas: Mobile **0.270.0/code333**, 3DS **0.246.0**, R36S
**2.147.0**. Está em 60%, faltam 40%, gate fechado, Jhonatan fora.
Folhas geradas da direção aprovada por ele em 2026-12-24 + contato
vídeo/triplo, conferidas uma a uma, **sem aprovação do Guigo
ainda**; não é desenho à mão literal nem igual ao vídeo.

## Auditoria e escolha

Rafael Mobile: 61 clips, 918 slots, 510 slots blend `r2_b_*`.
Maiores buracos: vitória/esquiva/cair 16, rolamento/MAX/entrada
15, taunt 14, tonto/derrota/andar-trás 13,
único/super/recuo/frente/forte/especial 12, correr 12,
rec. aérea/levantar/empurrão CD/andar 11,
rasteira/pular/chute/chute aéreo/apanhar aéreo 10. As 24 poses
cobrem esses clips no estilo bêbado cambaleando tipo Chin.

Folhas chroma magenta 3×2 em
`opcoes/rafael-triplo2-2026-12-26/folhas/`, nenhuma descartada.
Rafael: magro de verdade, braços finos, sem músculo, cabelo curto
cacheado com topo descolorido acinzentado, bigode fino ligado à
faixa vertical no queixo, piercing no nariz, regata preta, faixa
vermelha na cintura, cargo preta larga, tênis vermelho/preto, sem
garrafa/objeto/texto, proporção do Darkness.
Ressalvas: frente/forte palmas vizinhas; especial arco grande;
empurrão palmas fundidas; chute recupera lê extensão total;
rolamento cabeça no chão; cair sentado no ar; tonto olhos em
espiral; super aura rosada; no R36S cair/levantar/bloquear em
slot pequeno (canvas 78/171/244) e a pose entra pequena.

## Aplicação nas três (ticks/hitboxes intactos)

- **Mobile 0.270.0/code333:** 24 `rf2_*` em
  `sprites/rafael/skin1/` (Rafael 346→370), cada pose num slot
  blend `r2_b_*` sem `hit=` do clip semântico, blend
  **510→486/918**. `fatorPoseRf2Rafael20261226` 1.1818f ligada
  após a do Sombra, preload só no rafael. Sombra copiando o
  Rafael lê a pasta rafael (`defSprite=l.def`, provado no teste),
  nenhum `rf2_*` duplicado na pasta sombra. Zips 59 partes/5.827
  sprites (`rf2_*` em `sprites-rafael-parte3.zip`, nova), workflow
  atualizado.
- **3DS 0.246.0:** 24 slots livres (12 var + 12 meio), nenhum
  slot `t_*` tocado, escala fração 0,80 do molde `t_` (a fração
  do meio antigo, 0,62, encolhia a pose — detectado, restaurado
  dos backups e refeito), 1 canvas alargado 1,201× (correr
  `rafael_var10`). `gfx.zip` 1.962 entradas, 30.338.466 bytes,
  sha256
  `370562c4478b7587a0783ca8a1ae7ff486b4c89fef7cde3ff746fd0933f86801`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.147.0:** 24 slots `_b`/`_c` livres (rafael-nazario
  segue 187 PNG), 7 canvas alargados até 1,381× (empurrão
  `bloquear2_c`), `LARG_POSE_LARGA` 200→207 (ch=8), zips
  rafael-nazario parte1/2 remontados (111/76 PNG), 154 pinos de
  versão, pino do autoteste de poses largas atualizado
  (207 entradas).

Trocas Mobile (clip/quadro, slot antigo) em `trocas-clips.json`;
slots 3DS/R36S nos manifestos
`3ds/tools/triplo2-rafael-paridade-2026-12-26.json` e
`r36s-ports/aquela-galera/tools/triplo2-rafael-paridade-2026-12-26.json`.

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_rafael.py`): 24/24 `rf2_*` nos
  clips, blend 510→486, ticks/quadros/hit intactos vs backup,
  cópia do Sombra provada no código, zips byte a byte, workflow,
  Jhonatan fora, FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_rafael_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 207, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK.
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL (log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-rafael/`.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-rafael-2026-12-26/captura-real-darkness-x-rafael-usina-0.270.png`
  — Darkness × Rafael na Usina do Metal (harness VS, oponente 9).
- `contato-rafael-rf2-aplicadas.png` (Mobile),
  `contato-3ds-slots.png`, `contato-r36s-slots.png`: as 24 poses
  aplicadas em cada versão, consistentes (cair pequeno no R36S,
  declarado acima).

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada (decisão do Guigo hoje:
continuar local e subir depois pra economizar limite). Quando ele
mandar subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada repo,
religar Actions, exatamente 1 CI por repo. Qualquer edição nas
árvores invalida hashes/manifesto — regenerar.

Próximo da ordem: **Gil, Jão, PV** (triplo2).
Falta pro gate: triplo integral aprovado um a um (blend ainda
maioria: Rafael 486/918), história/final dos demais, voz gravada,
decisão do tamanho do lutador Mobile, foto boa do Jhonatan,
vereditos do Guigo, subida com CI verde quando ele mandar,
aparelho real celular → 3DS/R36S.
