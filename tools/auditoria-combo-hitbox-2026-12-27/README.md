# Auditoria combo/hitbox — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo 10:37 -03: voltar a consertar problemas/erros/bugs;
10:47: "Ok, continua fazendo o que falta."
Sistema auditado: combo/hitbox nas três versões (janela, escala,
counter, hitstop, caixas todos contra todos, crossup, narrador).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (R36S)

- Janela do combo no R36S era **50 quadros** (`a->comboT=50`), mas a
  janela canônica é **0,85s = 51 quadros a 60Hz** (Mobile `comboT =
  0.85f`, 3DS mínimo 51f, e o próprio Desafios do R36S já usava 51f).
  Efeito: faixa/narrador do combo sumia 1 quadro antes no R36S e o
  cancel soco→super (que depende da janela viva) tinha 1f a menos.
- Correção: `a->comboT=51` + comentário e expectativa do teste interno
  (combo 4→5 pelo motor de dano) atualizados. Comentário do 3DS que
  citava "R36S 50f" corrigido pra 51f (só comentário, sem bump).
- Versões: Mobile 0.348.0/code411 e 3DS 0.337.0 inalterados;
  **R36S 2.228.0 → 2.229.0** (155 pinos internos de versão + README).

## Auditado limpo (sem defeito provado)

- Escala de dano 100/90/80/68/56/45% igual nas três; combo só
  continua com alvo em hitstun/no ar (R36S ACT_HIT/DOWN), golpe
  solto/defendido não soma.
- Counter +20% de dano e +3f de hitstun; puniu +10%/+2f, nas três.
- Hitstop canônico: defesa 2f, soco 3f, chute 4f, especial/pesado
  6f, super 8f, partes do super 3f, contra/puniu +1f, teto 10f.
- Crossup: golpe aéreo soco/chute cruzando o centro do defensor,
  nas três (numeração de tipo difere, regra igual).
- Narrador: marcos 3/5/7/10/13, uma vez por marco, nas três.
- Matriz de hitbox 11×11 (distância/largura/comprimento/altura,
  janela de conexão > 0, vertical pe/agachado/caido, rasteira OTG)
  passou nas três, paridade do soco dentro de 3pp.

## Evidência (host, não é aparelho)

- `testar_auditoria_combo_hitbox.py` (nesta pasta): antes da correção
  FALHAS 1 (R36S janela 50f); depois, 27/27 OK, FALHAS 0.
- `testar_matriz_hitbox_todos_2026_12_25.py`: RESULTADO PASSOU.
- R36S `make teste` headless: TESTE HEADLESS: OK (exit 0), incluindo
  o teste interno do combo 4→5 com a janela nova de 51f.
- 3DS `tools/check_syntax.sh`: OK (exit 0).

## Próximo sistema

Seleção/modos ou intro/história, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
