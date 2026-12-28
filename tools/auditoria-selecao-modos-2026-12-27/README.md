# Auditoria seleção/modos/dificuldade — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema auditado: seleção/modos/dificuldade nas três
versões (grade 11, Sombra bloqueado/liberado, dificuldade após o
modo, história/arcade/VS/treino, ordem Darkness penúltimo/Sombra
último, telas limpas sem texto cortado).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile)

- A **roleta** da seleção podia parar no **Sombra bloqueado**: o
  sorteio final era `ORDEM_SELECAO.filter { it !in timeEmMontagem() }
  .random()` (incluía o Sombra) e o giro usava `outroLutador`, embora
  o comentário dissesse "o giro também pula o bloqueado". O boneco do
  treino (`trocarCpu`) também girava incluindo o bloqueado, e aí o
  LUTAR recusava pela trava central. No 3DS a roleta re-sorteia
  bloqueado e o X pula; no R36S o aleatório sorteia só ativos e a
  sombra do cursor é travada até zerar.
- Correção: sorteio final filtra `!sombraBloqueadoIdx(it)`; giro da
  roleta e `trocarCpu` usam `outroLutadorLivre` (que já existia).
  Com o Sombra liberado, ele volta ao sorteio e ao giro normalmente.
- Texto errado no menu: descrição do Arcade dizia "todos os 12"
  (são 11 jogáveis, Jhonatan fora) → "escada até o chefão", igual
  à descrição do R36S.
- Versões: **Mobile 0.348.0/code411 → 0.349.0/code412** (VERSAO_JOGO,
  gradle e README); 3DS 0.337.0 e R36S 2.229.0 inalterados (já
  estavam certos).

## Auditado limpo (sem defeito provado)

- Menu canônico de 10 itens na mesma ordem nas três (ARCADE, VS,
  TREINO, DESAFIOS, SOBREVIVÊNCIA, REPLAYS, PONTUAÇÕES, FICHAS,
  OPÇÕES, CRÉDITOS).
- Grade 11 com Sombra por último e Jhonatan fora no Mobile/3DS; no
  R36S são 10 ativos + célula ALEATÓRIO e o Sombra é a sombra do
  cursor (Y), travada até zerar — mesma trava, controle diferente.
- Dificuldade depois do modo e antes da seleção: Arcade (após
  formato), VS CPU e Sobrevivência nas três; Treino/Desafios direto
  pra seleção; PvP sem dificuldade. 4 opções FÁCIL/NORMAL/DIFÍCIL/
  SOMBRA, base interna 0/1/3/5 nas três.
- Escada do Arcade: pool embaralhado sem repetir, Darkness de âncora
  penúltimo (espelho se jogar de Darkness), Sombra chefão último,
  nos formatos 1v1/2v2/3v3 das três.
- Telas de dificuldade e seleção limpas nas capturas reais (sem
  parede de texto nem texto cortado; grade legível, Sombra escuro
  por último).

## Evidência (host, não é aparelho)

- `testar_auditoria_selecao_modos.py` (nesta pasta): antes da
  correção FALHAS 4 (roleta final, giro, boneco, "todos os 12");
  depois, 27/27 OK, FALHAS 0.
- Mobile captura real Robolectric BUILD SUCCESSFUL em
  `capturas-reais/auditoria-selecao-modos-2026-12-27/` (seleção grade
  11 e dificuldade conferidas uma a uma).
- 3DS `tools/check_syntax.sh`: OK (exit 0). R36S `make teste`
  headless: TESTE HEADLESS: OK (exit 0).
- Backup pré-correção nesta pasta:
  `MainActivity-antes-0.348.0-selecao-modos-2026-12-27.kt.bak`.

## Próximo sistema

Intro/história ou som/narrador, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
