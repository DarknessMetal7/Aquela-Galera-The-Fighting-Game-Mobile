# Auditoria menu principal/descrições — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: menu principal/descrições nas três versões
(descrição não sobrepõe título, texto bate com o modo, cursor sem
travar, sem corte). **Está em 66%, faltam 34%**, gate fechado,
Jhonatan fora.

## Defeito provado e corrigido (três versões)

- Mobile: a descrição da Sobrevivência ("ondas com todos · cura ao
  vencer") sobrepunha o título SOBREVIVÊNCIA — visível na captura
  real 0.382 da auditoria anterior e no teste geométrico (gap -24).
- 3DS: a descrição dinâmica do Arcade já zerado ("slot · zeradas
  (geral) · Sombra liberado") sobrepunha o título ARCADE (gap -36 no
  pior caso); a da Sobrevivência ficava a só ~16px do título.
- R36S: já limpo na métrica exata da fonte (`textoLarg`), só alinhou
  o texto às irmãs.
- Correção igual nas três, descrições canônicas curtas: VS "1v1, 2v2
  ou 3v3 · CPU ou jogador", Desafios "55 sequências guiadas",
  Sobrevivência "ondas sem fim · cura"; 3DS Arcade zerado vira
  "slot · zeradas · Sombra livre" e o novo "slot · 1v1/2v2/3v3 +
  chefão". Texto continua batendo com cada modo.
- Versões: **Mobile 0.382.0/code445 → 0.383.0/code446**,
  **3DS 0.362.0 → 0.363.0**, **R36S 2.249.0 → 2.250.0** (pinos
  internos do R36S atualizados). READMEs das três atualizados.

## Auditado limpo

- Ordem canônica dos 10 itens igual nas três; nenhuma descrição
  sobrepõe o título nem corta no painel depois da correção (menor
  gap: Mobile 52px, 3DS 50px, R36S 131px na métrica de cada fonte).
- Cursor sem travar: Mobile foco físico com volta circular pela
  borda oposta; 3DS/R36S `menuSel` circular (%10) pra cima e baixo.
- Descrições dinâmicas do 3DS (Arcade/Replays/Desafios/cards) no
  pior caso plausível sem sobrepor.

## Evidência (host, não é aparelho)

- `testar_auditoria_menu.py`: antes **37/45, FALHAS 8**
  (sobreposições Mobile/3DS, textos divergentes, versões); depois
  **45/45 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste` headless:
  **TESTE HEADLESS: OK**.
- Capturas reais host (Robolectric, BUILD SUCCESSFUL) em
  `mobile/capturas-reais/auditoria-menu-descricoes-2026-12-27/`:
  menu 0.383 (descrições legíveis, sem sobrepor) e formato do VS.
  Ramo novo `-Dcaptura.menu=1` no CapturaRealTest/capturar.sh.
  Observação fora do sistema: a logo ainda encosta no item ARCADE.

## Próximo sistema

A definir na fila de auditorias (candidata: logo/topo do menu
encostando no primeiro item). Aparelho real e subida em bloco só
quando o Guigo mandar.
