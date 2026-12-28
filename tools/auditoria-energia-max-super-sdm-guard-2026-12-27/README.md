# Auditoria energia/MAX/super/SDM/guard — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: energia/MAX/super/SDM/guard
nas três versões. **Está em 65%, faltam 35%**, gate fechado,
Jhonatan fora.

## Defeitos provados e corrigidos

Canônico da regeneração de guarda (R36S 1.20.0, com teste
interno "defendendo nao regenera"): o relógio zera
defendendo/blockstun/guarda quebrada/apanhando/caído/
levantando; livre sem defender por ~2s/120f, regenera
20/s até 100.

- **3DS regenerava segurando pra trás e na pressão:** só
  o dreno zerava a espera; defendendo, em blockstun,
  hitstun ou caído o relógio seguia e a guarda voltava
  no meio da pressão. Correção em `atualizarLutador`
  (zera com `guardaIdade<999`/blockstun/guardaQuebrada/
  hitstun/queda).
- **Mobile regenerava apanhando/caído:** resetava só
  defendendo/blockstun. Correção em `fisica` (zera
  também guarda quebrada/hitstun/caído/levantando).
  Treino segue mais rápido no Mobile (0,8s/35/s,
  declarado).
- **Mobile: contato do SUPER reembolsava a barra:**
  `dano*0,9` devolvia ~22 dos 70 ao atacante e
  `dano*0,5` dava ~12 ao defensor, inclusive defendido
  (chip 1). Canônico: R36S +7/+5 uma vez na sequência
  (defendido: defensor +4), 3DS atacante 0 ("super nao
  devolve energia no contato") e defensor +6 uma vez.
  Mobile agora igual ao R36S: primeiro contato limpo
  +7/+5, defendido defensor +4, partes 2-5 sem ganho.

Versões: **Mobile 0.361.0/code424 → 0.362.0/code425**,
**3DS 0.344.0 → 0.345.0**, R36S 2.235.0 inalterado
(referência). READMEs das duas árvores atualizados.

## Auditado limpo (sem defeito provado)

- Super 70 nas três; sem 70 vira especial (Mobile/R36S)
  ou não sai sem gastar (3DS); SDM vida ≤25% (fronteira
  inclusa, `hp*4<=max`) com +35% nas três (tabela R36S
  conferida).
- MAX 50, 8s/480f, +15% no dano causado (chip incluso),
  sem reativar nem gastar já ativo/sem energia; acaba
  sozinho e limpa no round/morte.
- Guard cancel 30 só no blockstun com atacante perto,
  cooldown 150f/2,5s; sem energia/longe não gasta.
- Guard crush: dreno dano*1,6 (min 4, max 22, defesa
  perfeita metade), agarrão fura sem drenar, zerou volta
  a 55 com tonto 69f/1,15s, chip que mata é K.O. sem
  quebra.
- Ganhos com teto 100 e gastos sempre checados antes
  (sem energia negativa); conversão com piso 0 no 3DS,
  clamp 0..100 no R36S.
- Economias próprias de cada versão (custo de especial/
  único/direcional, ganho passivo/taunt) são desenho
  declarado de cada árvore e não foram igualadas nesta
  rodada — rebalancear isso é decisão maior.

## Evidência (host, não é aparelho)

- `testar_auditoria_energia_max_super_sdm_guard.py`
  (nesta pasta): antes FALHAS 3 (super Mobile, regen
  Mobile, regen 3DS); depois **30/30 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK (exit 0, warnings
  pré-existentes de stubs).
- R36S `make teste` headless: TESTE HEADLESS OK, exit 0 (136s).
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.361.0.kt.bak`,
  `main-3ds-antes-0.344.0.c.bak`.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
