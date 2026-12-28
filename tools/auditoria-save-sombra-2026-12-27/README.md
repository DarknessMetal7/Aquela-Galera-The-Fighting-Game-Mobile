# Auditoria save/Sombra — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo 10:37 -03: voltar a consertar problemas/erros/bugs.
Sistema auditado: save/Sombra nas três versões (zerar libera, autosave
ao voltar ao menu, 3 slots, slot vazio não relocka, card libera).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.
Versões locais inalteradas: Mobile 0.348.0/code411, 3DS 0.337.0,
R36S 2.228.0 (nenhum defeito provado = nenhum bump).

## Resultado: limpo, sem defeito provado

- Zerar conta 1x por campanha, só Arcade+chefão vencido, fora
  attract/Sobrevivência/replay/VS/treino/PvP nas três; soma na queda
  do chefão e salva na hora (commit/rename atômico/checksum).
- Sombra liberado = contador global > 0 nas três; global monotônico
  (maior entre slots/sessão), carregar slot vazio/menor nunca diminui
  nem relocka; migração de save antigo sem inventar desbloqueio.
- Autosave: bandeira acende ao zerar/ver o final e grava no slot
  ativo na volta ao menu principal (Mobile irPara(MENU); 3DS
  transição detectada todo quadro, pendência fica se o SD falhar;
  R36S armado ao zerar/final e consumido no menu). Não soma zerada.
- Card: libera pra quem entrou em campo ao zerar (time incluso),
  união global+slots, sem Jhonatan, grade/galeria 11 com Sombra por
  último nas três; virar card não desbloqueia.

## Evidência (host, não é aparelho)

- `testar_auditoria_save_sombra.py` (nesta pasta): 19/19 OK, FALHAS 0.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0), incluindo
  os testes internos de zerada/autosave/3 slots/cards do código real.
- 3DS `tools/check_syntax.sh`: OK (exit 0).
- Mobile: simulações dos testes antigos de slots/save/Sombra
  (`testar_slots_v154.py`, `testar_save_v153.py`,
  `testar_sombra_v152.py`) todas OK; as falhas deles são pinos
  vencidos de versão/README/backup e texto de COMANDOS, não do
  sistema de save — registrado, sem mexer em teste antigo nesta
  rodada.

## Próximo sistema

Combo/hitbox (janela 0,85s, escala, caixas todos contra todos),
rodada própria sem pressa. Aparelho real e subida em bloco só
quando o Guigo mandar.
