# Auditoria treino/desafios/sobrevivência — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: treino/desafios/sobrevivência
nas três versões. **Está em 65%, faltam 35%**, gate fechado,
Jhonatan fora.

## Defeitos provados e corrigidos

- **Mobile — boneco dos Desafios zerava a vida:** a volta ao
  máximo (livre, sem combo) era `!desafiosAtivo &&
  treinoVidaCheia`, então nos Desafios o boneco só regenerava
  4/s e podia chegar a 0, travando a tentativa até regenerar
  ou reposicionar. No 3DS/R36S já era `(vidaCheia ||
  desafios)`. Correção: `(desafiosAtivo || treinoVidaCheia)`,
  igual às irmãs; energia já era 100 nos desafios nas três.
- **3DS — Sobrevivência com ciclo velho de 7:** o oponente já
  é ciclo de 11 (9 amigos + Darkness na onda 10 + Sombra na
  11), mas o rótulo da tela VS usava `(ondaAtual-1)%7`
  (onda 6 anunciava DARKNESS e 7 SOMBRA contra amigo; onda
  10/11 não anunciava nada; idem 13/14/20/21/22/27/28/32/33)
  e o reembaralhamento era `(ondaAtual-1)%7==0` (ondas
  8/15/22..., no meio do ciclo, repetindo/pulando amigo).
  Correção: `%11` nos dois, reembaralho só no ciclo novo.

Versões: **Mobile 0.356.0/code419 → 0.357.0/code420**,
**3DS 0.340.0 → 0.341.0**, R36S 2.232.0 inalterado (já
estava certo). READMEs das duas árvores atualizados.

## Auditado limpo (sem defeito provado)

- Desafios: 55 completáveis (11 jogáveis × 5; bits do
  Jhonatan preservados no save, fora da conta nas três),
  sequências só com cancelamentos reais (soco cancela em
  tudo, chute em especial/super, assinatura e super com
  energia cheia), boneco do treino não vaza pros Desafios.
- Treino: vida/energia Cheia quando prometido nas opções,
  boneco parado/defende/CPU/agachado/pula/grava/reproduz.
- Sobrevivência: sem travar (fila/ciclo avança ao vencer),
  chefão no fim do ciclo, cura com teto/piso, e sem contar
  zerada indevida (campeão exclui sobrevivência no Mobile;
  recorde próprio nas irmãs).

## Evidência (host, não é aparelho)

- `testar_auditoria_treino_desafios_sobrevivencia.py` (nesta
  pasta): antes FALHAS 4 (vida Mobile, simulação, rótulo VS
  ondas erradas=[6,7,10,11,13,14,20,21,22,27,28,32,33],
  reembaralho %7); depois 24/24 OK, FALHAS 0.
- 3DS `tools/check_syntax.sh`: OK (exit 0).
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0).
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.356.0.kt.bak`,
  `main-3ds-antes-0.340.0.c.bak`.

## Próximo sistema

A definir na fila de auditorias (ex.: placar/recordes ou
cenários/HUD), rodada própria sem pressa. Aparelho real e
subida em bloco só quando o Guigo mandar.
