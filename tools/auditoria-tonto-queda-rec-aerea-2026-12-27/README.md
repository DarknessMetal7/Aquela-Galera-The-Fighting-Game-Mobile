# Auditoria tonto/queda/recuperação aérea — 2026-12-27

Local, sem subir, sem CI, não pronto. Está em 65%, faltam 35%, gate
fechado, Jhonatan fora. Versões: Mobile 0.367.0/code430, 3DS 0.347.0,
R36S 2.237.0 (154 pinos).

## Defeitos provados e corrigidos

1. **Limiar de tontura dos novos divergia.** Canônico R36S: Jão 95,
   Rafael 85, Gil 100, PV 88 (originais 100/118/100/85/105/95, Sombra
   105/chefão 135). Mobile caía no `else -> 100` pra Jão/Rafael/Gil/PV
   (Jão/Rafael/PV demoravam mais pra tontar só no celular); 3DS tinha
   Rafael/PV trocados (88/85). Corrigido nas duas; `VERSAO_JOGO` do
   Mobile alinhada ao gradle (estava 0.363.0).
2. **R36S: tonto disparado derrubado no ar comia a queda.** Virava
   `ACT_TONTO` caindo, relógio/mash contavam no ar e não havia tempo
   caído (Mobile/3DS só contam o tonto livre no chão; derrubado espera
   levantar). Agora fica pendente (`tonturaTrava=2`, sem campo novo pra
   não mudar o snapshot de 3380 bytes — a primeira tentativa com campo
   novo quebrou 83 testes internos por snapshot 3388) e entra
   `ACT_TONTO` 132f ao fim do levantar; relógio/mash só com `y==0`;
   apanhar levantando com pendente acorda+trava igual apanhar tonto;
   recuperação aérea com pendente vira tonto após pousar.

## Auditado limpo nas três

- Tonto 132f, mash −4f/aperto novo com piso 54f, CPU aperta a cada
  18/12/8f por dificuldade, ganho `clamp(round(dano*1,35),3,20)`
  contra-ataque x1,5 teto 24, +25 de limiar por tontura no round,
  medidor decai após 150f sem acerto limpo (−1 a cada 3f), apanhar
  tonto livre acorda e trava até neutro, guarda quebrada 69f.
- Queda/levantar: caído não apanha, levanta sozinho vivo, K.O. não
  levanta, sem travar caído. Tempos de animação próprios declarados
  (Mobile caído 0,85s + levantar visual; 3DS 52f + invuln wakeup 8f;
  R36S 34+14f sem invuln) — sem canônico claro e mexer no 34f quebra
  clips assados, registrado como divergência conhecida, não defeito.
- Recuperação aérea: só caindo em hitstun/derrubado acima da altura
  mínima, invuln 11f/0,18s, 1× por voo + CD 180f/3s, sem atacar até
  pousar, combo do atacante zera, reset ao pousar.

## Testes

- `testar_auditoria_tonto_queda_rec_aerea.py`: antes FALHAS 5
  (limiar Mobile/3DS + tonto aéreo R36S), depois FALHAS 0 (19 checagens).
- R36S `make teste` headless com asserções novas (limiar dos novos,
  pendente pós-levantar, relógio espera pousar).
- 3DS `tools/check_syntax.sh` OK (warnings pré-existentes de stubs).
- Mobile sem Java/Gradle local: compilação só no CI futuro.
- Backups pré-correção nesta pasta.

Próximo sistema sugerido: projéteis em voo × troca de tela/round
(limpeza entre rounds) ou som posicional/distância.
