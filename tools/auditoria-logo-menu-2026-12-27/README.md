# Auditoria logo/topo do menu — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: logo/topo do menu principal nas três versões
(logo não encosta/sobrepõe item, título legível, sem corte).
**Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (três versões)

- Mobile: logo centro 104/altura 196, base 202 × primeiro item
  ARCADE em y182 — sobreposição de 20; na captura real 0.383 o
  painel do ARCADE cortava o subtítulo THE FIGHTING GAME.
- 3DS: logo centro 100/altura 212, topo −6 (cortada) e base 206 ×
  ARCADE em y192 — sobreposição de 14.
- R36S: logo largura 420 em y12, base 175 × ARCADE em y170 —
  sobreposição de 5.
- Correção só posição/escala, logo aprovada intacta (asset não
  redesenhado): Mobile e 3DS iguais, centro 88/altura 168
  (432×168, topo 4, base 172; gap 10 no Mobile, 20 no 3DS);
  R36S largura 392 em y8 (392×152, base 160, gap 10).
- Versões: **Mobile 0.383.0/code446 → 0.384.0/code447**,
  **3DS 0.363.0 → 0.364.0**, **R36S 2.250.0 → 2.251.0** (pinos
  internos do R36S atualizados). READMEs das três atualizados.

## Evidência (host, não é aparelho)

- `testar_auditoria_logo_menu.py`: antes **11/18, FALHAS 7**
  (sobreposições nas três, corte no topo do 3DS, versões);
  depois **18/18 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste` headless:
  **TESTE HEADLESS: OK**.
- Capturas reais host (Robolectric, BUILD SUCCESSFUL) em
  `mobile/capturas-reais/auditoria-logo-menu-2026-12-27/`:
  menu 0.384 (subtítulo THE FIGHTING GAME inteiro, gap visível até
  o ARCADE, título legível) e formato do VS.

## Próximo sistema

A definir na fila de auditorias. Aparelho real e subida em bloco só
quando o Guigo mandar.
