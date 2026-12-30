# Triplo2 do Jão Sequela — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do Jão Sequela (ordem dos novos Rafael, Gil, Jão,
PV). Jão 48 → **72 poses novas distintas**. Versões locais NÃO
subidas: Mobile **0.272.0/code335**, 3DS **0.248.0**, R36S
**2.149.0**. Está em 60%, faltam 40%, gate fechado, Jhonatan
fora. Folhas geradas da direção aprovada por ele em 2026-12-24,
conferidas uma a uma, **sem aprovação do Guigo ainda**; não é
desenho à mão literal nem igual ao vídeo. Estilo de luta ainda
não definido por ele — poses usam os golpes já existentes, sem
estilo novo inventado.

## Auditoria e escolha

Jão Mobile: 61 clips, 918 slots, 482 slots blend `j2_b_*`.
Maiores buracos: cair 17, vitória 16, MAX/esquiva/entrada 15,
taunt/rolamento 14, tonto/derrota 13, único/super/rec. aérea/
recuo/frente/forte/especial/apanhar aéreo/andar-trás 12,
levantar/empurrão/correr 11, rasteira/chute/chute aéreo 10.
As 24 poses cobrem esses clips.

Folhas chroma magenta 3×2 em `opcoes/jao-triplo2-2026-12-26/folhas/`,
nenhuma descartada. Jão: magro, braços finos, nada musculoso,
rosto magro/alongado, olhos escuros fundos, sorriso de canto
seco, barba curta rala + cavanhaque, brinco pequeno, gorro
xadrez preto/branco, camiseta branca geek folgada, jeans azul,
tênis preto/branco, proporção do Darkness. Folha 4 nasceu em
escala menor: recorte usa `chute_recupera` (pose em pé) como
referência de escala.
Ressalvas: taunt aponta mais que chama; especial/frente palmas
vizinhas; chute recupera lê joelho levantado recolhendo; tonto
com espirais de tontura no quadro; rolamento enrolado de costas
no meio; no R36S cair/entrada/levantar/max/rolamento em slot
pequeno e a pose entra pequena (mesmo molde das levas
anteriores).

## Aplicação nas três (ticks/hitboxes intactos)

- **Mobile 0.272.0/code335:** 24 `ja2_*` em
  `sprites/joao/skin1/` (Jão 346→370), cada pose num slot blend
  `j2_b_*` sem `hit=` do clip semântico, blend **482→458/918**.
  `fatorPoseJa2Jao20261226` 1.1818f ligada após a do Gil,
  preload só no joao. Sombra copiando o Jão lê a pasta joao
  (`defSprite=l.def`, provado no teste), nenhum `ja2_*` duplicado
  na pasta sombra. Zips 60 partes/5.875 sprites (`ja2_*` em
  `sprites-joao-parte3.zip`), workflow atualizado.
- **3DS 0.248.0:** 24 slots livres (12 var + 12 meio), nenhum
  slot `t_*` tocado, escala fração 0,80 do molde `t_`, 1 canvas
  alargado 1,214× (forte `joao_var08`). `gfx.zip` 1.962
  entradas, 30.259.986 bytes, sha256
  `899be4e5ec04bd4cf5c432825840b84717d4ce5713ada749ecb2d3c87828c035`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.149.0:** 24 slots `_b`/`_c` livres (joao-sequela segue
  187 PNG), 5 canvas alargados até 1,273× (único `chute2_b`),
  `LARG_POSE_LARGA` 217→222 (ch=6), zips joao-sequela parte1/2/3
  remontados (80/72/35 PNG), 154 pinos de versão, pino do
  autoteste de poses largas atualizado (222 entradas).

Trocas Mobile (clip/quadro, slot antigo) em `trocas-clips.json`;
slots 3DS/R36S nos manifestos
`3ds/tools/triplo2-jao-paridade-2026-12-26.json` e
`r36s-ports/aquela-galera/tools/triplo2-jao-paridade-2026-12-26.json`.

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_jao.py`): 24/24 `ja2_*` nos
  clips, blend 482→458, ticks/quadros/hit intactos vs backup,
  cópia do Sombra provada no código, zips byte a byte, workflow,
  Jhonatan fora, FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_jao_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 222, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK (pino LARG 217→222;
  primeira rodada falhou só nesse pino, corrigido e rerodado).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL em
  `mobile/tools/captura-real/comprovacao-triplo2-jao/`.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-jao-2026-12-26/captura-real-darkness-x-jao-usina-0.272.png`
  — Darkness × Jão Sequela na Usina do Metal (harness VS,
  oponente 7, PRIMEIRO GOLPE!, retratos limpos). **Proporção
  lado a lado conferida: Jão na mesma altura/presença do
  Darkness, sem o defeito desproporcional que ele apontou
  antes.** Corrente do guindaste do cenário pendurada perto do
  nome JÃO SEQUELA no topo, sem cobrir o nome.
- `contato-jao-ja2-aplicadas.png` (Mobile),
  `contato-3ds-slots.png`, `contato-r36s-slots.png`: as 24 poses
  aplicadas em cada versão, consistentes (slots pequenos no
  R36S declarados acima).

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada (decisão do Guigo hoje:
continuar local e subir depois pra economizar limite). Quando ele
mandar subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada repo,
religar Actions, exatamente 1 CI por repo. Qualquer edição nas
árvores invalida hashes/manifesto — regenerar.

Próximo da ordem: **PV** (triplo2).
Falta pro gate: triplo integral aprovado um a um (blend ainda
maioria: Jão 458/918), história/final dos demais, voz gravada,
decisão do tamanho do lutador Mobile, foto boa do Jhonatan,
vereditos do Guigo, subida com CI verde quando ele mandar,
aparelho real celular → 3DS/R36S.
