# Triplo2 do Gil Kurtinho — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do Gil Kurtinho (ordem dos novos Rafael, Gil, Jão,
PV; nome corrigido por ele, não Kurtinho Gil). Gil 48 → **72 poses
novas distintas**. Versões locais NÃO subidas: Mobile
**0.271.0/code334**, 3DS **0.247.0**, R36S **2.148.0**. Está em
60%, faltam 40%, gate fechado, Jhonatan fora. Folhas geradas da
direção aprovada por ele em 2026-12-24 + contato vídeo/triplo,
conferidas uma a uma, **sem aprovação do Guigo ainda**; não é
desenho à mão literal nem igual ao vídeo. Estilo de luta ainda não
definido por ele — poses usam os golpes já existentes, sem estilo
novo inventado.

## Auditoria e escolha

Gil Mobile: 61 clips, 918 slots, 485 slots blend `g2_b_*`.
Maiores buracos: vitória/cair 16, entrada/MAX 15,
taunt/rolamento/esquiva 14, tonto/derrota 13,
andar-trás/rec. aérea/especial/forte/único/frente/recuo/super 12,
correr/levantar/empurrão CD 11, andar/bloquear agachado/chute/
rasteira 10. As 24 poses cobrem esses clips.

Folhas chroma magenta 3×2 em `opcoes/gil-triplo2-2026-12-26/folhas/`,
nenhuma descartada. Gil: magro normal, braços finos, sem
musculoso exagerado, cabelão castanho ondulado até os ombros,
rosto alongado, bigode/cavanhaque/barba curta, camiseta
cinza-escuro lisa, corrente prateada com cruz pequena, tatuagens
discretas nos antebraços, cargo preta larga, tênis preto/branco,
proporção do Darkness.
Ressalvas: especial/forte/frente palmas vizinhas; chute recupera
lê joelhada recolhendo; bloquear agachado rosto escondido no
cabelo; taunt aponta mais que chama; rolamento cabeça baixa;
no R36S cair/levantar/bloquear em slot pequeno (canvas 78/171/244)
e a pose entra pequena.

## Aplicação nas três (ticks/hitboxes intactos)

- **Mobile 0.271.0/code334:** 24 `gl2_*` em
  `sprites/gil/skin1/` (Gil 346→370), cada pose num slot blend
  `g2_b_*` sem `hit=` do clip semântico, blend **485→461/918**.
  `fatorPoseGl2Gil20261226` 1.1818f ligada após a do Rafael,
  preload só no gil. Sombra copiando o Gil lê a pasta gil
  (`defSprite=l.def`, provado no teste), nenhum `gl2_*` duplicado
  na pasta sombra. Zips 60 partes/5.851 sprites (`gl2_*` em
  `sprites-gil-parte3.zip`, nova), workflow atualizado.
- **3DS 0.247.0:** 24 slots livres (12 var + 12 meio), nenhum
  slot `t_*` tocado, escala fração 0,80 do molde `t_`, 5 canvas
  alargados até 1,974× (forte `gil_var08`). `gfx.zip` 1.962
  entradas, 30.318.497 bytes, sha256
  `cb3d6d1f612638f150f74684d1e587ef95a86e800eb645ac35b7094f722c308f`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.148.0:** 24 slots `_b`/`_c` livres (gil-marvila segue
  187 PNG), 10 canvas alargados até 2,017× (único `chute2_b`),
  `LARG_POSE_LARGA` 207→217 (ch=9), zips gil-marvila parte1/2
  remontados (113/74 PNG), 154 pinos de versão, pino do autoteste
  de poses largas atualizado (217 entradas).

Trocas Mobile (clip/quadro, slot antigo) em `trocas-clips.json`;
slots 3DS/R36S nos manifestos
`3ds/tools/triplo2-gil-paridade-2026-12-26.json` e
`r36s-ports/aquela-galera/tools/triplo2-gil-paridade-2026-12-26.json`.

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_gil.py`): 24/24 `gl2_*` nos
  clips, blend 485→461, ticks/quadros/hit intactos vs backup,
  cópia do Sombra provada no código, zips byte a byte, workflow,
  Jhonatan fora, FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_gil_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 217, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK (pino LARG 207→217).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL (log sem erro) em
  `mobile/tools/captura-real/comprovacao-triplo2-gil/`.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-gil-2026-12-26/captura-real-darkness-x-gil-usina-0.271.png`
  — Darkness × Gil Kurtinho na Usina do Metal (harness VS,
  oponente 10, PRIMEIRO GOLPE!, retratos limpos, proporção
  coerente lado a lado).
- `contato-gil-gl2-aplicadas.png` (Mobile),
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

Próximo da ordem: **Jão, PV** (triplo2).
Falta pro gate: triplo integral aprovado um a um (blend ainda
maioria: Gil 461/918), história/final dos demais, voz gravada,
decisão do tamanho do lutador Mobile, foto boa do Jhonatan,
vereditos do Guigo, subida com CI verde quando ele mandar,
aparelho real celular → 3DS/R36S.
