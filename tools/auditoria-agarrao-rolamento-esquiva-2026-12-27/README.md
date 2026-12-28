# Auditoria agarrão/throw tech/rolamento/esquiva — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: agarrão, escape (throw tech),
rolamento de recuperação e esquiva rolando nas três versões
(alcance, escape, invulnerabilidade, sem prender lutador nem
atravessar o canto indevido).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile + R36S)

- Apanhar no fim punível da esquiva (frames 20–27) cancelava
  o rolamento mas **não ligava o cooldown** (Mobile zerava
  `evasaoT` sem `evasaoCd`; R36S trocava o ato sem
  `esquivaCd`). Dava pra rolar de novo assim que o hitstun
  acabava (~13f), encadeando esquiva punida. O canônico é o
  3DS 0.75.0: "cooldown 21f após terminar/cancelar" — lá o
  hit já ligava `esquivaCd=ESQUIVA_CD`.
- Correção: Mobile liga `evasaoCd=0,35s` ao cancelar por hit;
  R36S liga `esquivaCd[def]=ESQUIVA_CD` no acerto limpo
  (inclusive se o golpe tontar). Teste interno do R36S
  ganhou a asserção do CD após a punição.
- Versões: **Mobile 0.365.0/code428 → 0.366.0/code429**;
  **R36S 2.235.0 → 2.236.0** (157 pinos + README);
  3DS 0.346.0 inalterado (referência do gate).

## Auditado limpo (sem defeito provado)

- Esquiva: 27f, 19 invulnerável atravessando corpo/projétil
  sem consumir, 8 finais puníveis (agarrão incluso), CD 21f
  após terminar, sem custo, conversão devolve energia;
  parede segura nas três (clamp 50/VW-50, 28/TOP_W-28,
  42/WORLD_W-42), cruzar o oponente +100 uma vez.
- Escape de agarrão: SOCO defendendo/no blockstun arma 10f;
  conectando na janela, sem dano/queda, os dois se afastam,
  defensor trava 6f, quem agarrou fica punível; não vale no
  ar, em hitstun, caído, tonto ou guarda quebrada; CPU
  defendendo sorteia por dificuldade, treino/PvP não.
- Agarrão fura a defesa sem drenar guarda; alcance corpo a
  corpo (Mushi projeção/avanço, Batuta forte, super do
  Mushi), não pega no ar nem caído/invulnerável.
- Rolamento de recuperação: só caído no chão, vivo, antes
  de levantar; rola pra longe do oponente, levanta antes,
  parede segura; K.O./no ar/levantando não rola.

## Evidência (host, não é aparelho)

- `testar_auditoria_agarrao_rolamento_esquiva.py` (nesta
  pasta): antes **FALHAS 2** (Mobile/R36S sem CD no cancel);
  depois **FALHAS 0** (18 checagens, exit 0).
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.365.0.kt.bak`,
  `main-r36s-antes-2.235.0.c.bak`.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0),
  incluindo a asserção nova do CD após punir a esquiva.
  3DS `tools/check_syntax.sh`: OK (exit 0, sem alteração).
- Mobile sem Java/Gradle local: compilação só no CI
  futuro, quando o Guigo mandar subir.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
