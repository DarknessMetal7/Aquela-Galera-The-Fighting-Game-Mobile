# Auditoria CPU/IA e balanceamento — 2026-12-27 (local, sem subir, sem CI)

Sistema: CPU/IA e balanceamento nas três versões (dificuldades
base 0/1/3/5, CPU não trava nem repete golpe infinito,
dano/energia, chefão justo). **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile + 3DS)

- O chefão Sombra tinha bônus divergente e maior que o canônico
  **medido** no R36S (simulação CPU×CPU 1.29.0: vida x1,35 +
  dano x1,25 = 94,8% contra a mesma CPU, corrigido lá pra
  **vida x1,24 / dano x1,16** do estilo copiado):
  - Mobile: vida fixa 170 (x1,55 sobre 110; até x1,77 sobre
    estilo de vida 96), dano +25% e **energia inicial 50**
    (jogador 30). Sombra jogável vida fixa 110.
  - 3DS: vida x1,6 do estilo, dano +25%.
  - R36S: x1,24/x1,16, energia igual — já canônico, intocado.
- Correção: Mobile e 3DS agora usam vida x1,24 / dano x1,16 do
  estilo copiado; energia inicial do chefão 30 igual ao jogador;
  Sombra jogável do Mobile com a vida do estilo copiado, igual
  às irmãs. Replay/snapshot restauram pela mesma regra.
- Versões: **Mobile 0.355.0/code418 → 0.356.0/code419**,
  **3DS 0.339.0 → 0.340.0**, R36S 2.232.0 inalterado.

## Auditado limpo (evidência em host, não é aparelho)

- Dificuldade base 0/1/3/5 (Fácil/Normal/Difícil/Sombra) nas três.
- Simulação real do motor R36S (`make simula SEEDS=3`, exit 0):
  lutas ~1790–1988f, timeout 0–0,3% (CPU não trava), usos em
  todas as categorias de golpe (sem repetição infinita de um só),
  espelho dif6 vence dif0 98,5%, chefão: lutador vence o Sombra
  dele mesmo 8–33% por personagem (dif 1 e 6 somadas) — chefão
  continua parede justa, não impossível.
- Dano/energia base iguais (energia inicial 30, super 70);
  limiar de tontura do chefão 135/jogável 105 nas três.
- Ressalva declarada: degrau de dificuldade do chefão difere
  (Mobile +1 teto 3; 3DS Fácil/Normal→Difícil; R36S escada do
  Arcade até 6) — escalas internas distintas, sem prova de
  defeito isolado; não mexido sem medição própria.

## Testes

- `testar_auditoria_cpu_balanceamento.py`: antes FALHAS 6,
  depois **11/11 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes de stub).
- R36S `make simula SEEDS=3`: exit 0 (números acima).

## Próximo sistema

A definir pela fila (ex.: economia de energia/MAX ou treino/
desafios), rodada própria. Aparelho real e subida em bloco só
quando o Guigo mandar.
