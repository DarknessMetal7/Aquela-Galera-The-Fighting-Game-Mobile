# Triplo2 do PV Pvoi — 24 poses novas (2026-12-26, manhã, local)

Leva triplo2 do PV Pvoi (último da ordem dos novos Rafael, Gil,
Jão, PV — **triplo2 fecha nos 11 jogáveis**). PV 48 → **72 poses
novas distintas**. Versões locais NÃO subidas: Mobile
**0.273.0/code336**, 3DS **0.249.0**, R36S **2.150.0**. Está em
60%, faltam 40%, gate fechado, Jhonatan fora. Folhas geradas da
direção aprovada por ele em 2026-12-24 + contato vídeo,
conferidas uma a uma, **sem aprovação do Guigo ainda**; não é
desenho à mão literal nem igual ao vídeo.

## Auditoria e escolha

PV Mobile: 61 clips, 918 slots, 478 slots blend `pv2_b_*`.
Maiores buracos: vitória/cair 16, rolamento/MAX/entrada 15,
esquiva/taunt 14, tonto/derrota 13, único/super/recuo/frente/
forte/especial/levantar/andar-trás 12, rec. aérea/empurrão/
correr 11, rasteira/chute/chute aéreo/andar 10. As 24 poses
cobrem esses clips, quicando estilo Joe do KOF.

Folhas chroma magenta 3×2 em `opcoes/pv-triplo2-2026-12-26/folhas/`.
PV: magro **sem musculoso excessivo** (alerta do exemplo
aprovado respeitado), degradê curto, rosto magro/alongado,
bigode fino, cavanhaque curto, tatuagens nos braços, corrente
dourada, camiseta bege lisa sem texto/logo, calça verde escura,
botas pretas, proporção do Darkness. **1 folha descartada e
regerada**: folha 3 original saiu com cabeça duplicada no
especial tornado; a regerada conferida limpa.
Ressalvas: único chute de costas parciais; especial tornado em
escala menor na folha; chute recupera lê joelho levantado;
cair/levantar/bloquear pequenos no slot baixo do R36S.

## Aplicação nas três (ticks/hitboxes intactos)

- **Mobile 0.273.0/code336:** 24 `pv3_*` em
  `sprites/pv/skin1/` (PV 346→370), cada pose num slot blend
  `pv2_b_*` sem `hit=` do clip semântico, blend **478→454/918**.
  `fatorPosePv3Pv20261226` 1.1818f ligada após a do Jão,
  preload só no pv. Sombra copiando o PV lê a pasta pv
  (`defSprite=l.def`, provado no teste), nenhum `pv3_*`
  duplicado na pasta sombra. Zips 60 partes/5.899 sprites
  (`pv3_*` em `sprites-pv-parte2.zip`), workflow atualizado.
- **3DS 0.249.0:** 24 slots livres (12 var + 12 meio), nenhum
  slot `t_*` tocado, escala fração 0,80 do molde `t_`, 2 canvas
  alargados até 1,592× (forte `pv_var08`). `gfx.zip` 1.962
  entradas, 30.226.354 bytes, sha256
  `ac4cb8c6b3e1070c70b0f9e18117ced287bf918ea54d8bedd814045d18706627`,
  pinos de `tools/remontar_gfx.py` atualizados.
- **R36S 2.150.0:** 24 slots `_b`/`_c` livres (paulo-vitor-pv
  segue 187 PNG), 4 canvas alargados até 1,221× (empurrão
  `bloquear2_c`), `LARG_POSE_LARGA` 222→226 (ch=10), zips
  paulo-vitor-pv parte1/2 remontados (114/73 PNG), 154 pinos de
  versão, pino do autoteste de poses largas atualizado (226).

Trocas Mobile (clip/quadro, slot antigo) em `trocas-clips.json`;
slots 3DS/R36S nos manifestos
`3ds/tools/triplo2-pv-paridade-2026-12-26.json` e
`r36s-ports/aquela-galera/tools/triplo2-pv-paridade-2026-12-26.json`.

## Quadro geral ao fechar o triplo2 (2026-12-26)

Todos os **11 jogáveis com 72+ poses novas distintas**:
Darkness 144, Batuta 144, Nuscas/Alex/Piu/Mushi/Sombra/Rafael/
Gil/Jão/PV 72 cada. Blend derivado restante nos clips (Mobile;
principais pelos números declarados nas levas, novos/Sombra
contados nos clips): Darkness 510/952, Batuta 469/904,
Nuscas 518/918, Alex 509/918, Piu 460/918, Mushi 353/888,
Sombra 275/672, Rafael 486/918, Gil 461/918, Jão 458/918,
PV 454/918. Blend ainda é maioria em quase todos — derivado
não conta como desenho fechado; percentual segue **60%/40%**.

## Testes host (exit 0; host não é aparelho)

- Frente Mobile (`testar_triplo2_pv.py`): 24/24 `pv3_*` nos
  clips, blend 478→454, ticks/quadros/hit intactos vs backup,
  cópia do Sombra provada no código, zips byte a byte, workflow,
  Jhonatan fora, FALHAS: 0.
- Paridades 3DS/R36S
  (`testar_triplo2_pv_paridade_2026_12_26.py` em cada repo):
  24/24, hashes, canvas, LARG 226, pinos 154, versões.
- Idempotência dos geradores de paridade: 0 slots regravados
  nas duas.
- 3DS `check_syntax.sh` OK e `remontar_gfx.py` OK (sha acima).
- R36S `make teste CFLAGS=-O0` headless OK (pino LARG 222→226).
- Zerar Arcade: Mobile comprovação Robolectric 3× zerado
  BUILD SUCCESSFUL em
  `mobile/tools/captura-real/comprovacao-triplo2-pv/`.

## Capturas reais de host conferidas visualmente

- `mobile/capturas-reais/triplo2-pv-2026-12-26/captura-real-darkness-x-pv-usina-0.273.png`
  e `-pronto.png` — Darkness × PV Pvoi na Usina do Metal
  (harness VS, oponente 11, retratos limpos). **Proporção lado
  a lado conferida: PV um pouco mais alto pelo
  fatorProporcaoVisual 1.11 já existente, presença coerente com
  o Darkness, sem o defeito desproporcional apontado antes, sem
  musculoso excessivo.**
- `contato-pv-pv3-aplicadas.png`: as 24 poses aplicadas,
  consistentes.

## Subida preparada, NÃO executada

Nada subido, nenhum CI nesta rodada (decisão do Guigo hoje:
continuar local e subir depois pra economizar limite). Quando ele
mandar subir em bloco: desativar Actions nos três, texto primeiro,
binários ≤2 por commit, workflow sozinho por último em cada repo,
religar Actions, exatamente 1 CI por repo. Qualquer edição nas
árvores invalida hashes/manifesto — regenerar.

Triplo2 fechado nos 11. Falta pro gate: triplo integral aprovado
um a um (blend ainda maioria, quadro acima), história/final dos
demais, voz gravada, decisão do tamanho do lutador Mobile, foto
boa do Jhonatan, vereditos do Guigo, subida com CI verde quando
ele mandar, aparelho real celular → 3DS/R36S.
