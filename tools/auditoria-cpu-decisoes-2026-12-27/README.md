# Auditoria decisões da CPU — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: decisões da CPU nas três
versões (reage a projétil/pulo/defesa, usa super com
energia, não anda contra parede nem repete ação inútil).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos (Mobile)

1. **Defendia de projétil que já passou.** A reação só lia
   distância (`abs(pr.x - j2.x) < 190`), sem direção:
   projétil atrás da CPU se afastando disparava defesa
   inútil repetida a cada leitura (simulação: CPU x=600,
   projétil x=700 vx>0 reagia). R36S e 3DS já liam a
   direção. Agora só reage ao que vem na direção dela
   (`(j2.x - pr.x) * pr.vx > 0`), igual às irmãs.
2. **Super dos novos na faixa do Darkness.** A faixa de
   decisão do super só nomeava os seis principais;
   Jão/Rafael/Gil/PV caíam no `else` 105–345: não
   soltavam de perto onde conecta e soltavam a 345, além
   do avanço+alcance deles (Jão 273, Rafael 309, Gil 276,
   PV 329) — super no vazio gastando 70. Agora faixa
   canônica R36S x1,5 de cada um (conversão exata dos
   seis): Jão 90–330, Rafael 82–315, Gil 90–330,
   PV 75–300.

Versões: **Mobile 0.364.0/code427 → 0.365.0/code428**;
3DS 0.346.0 e R36S 2.235.0 inalterados (referência).
README do Mobile atualizado.

## Auditado limpo (sem defeito provado)

- Antiaéreo: uma decisão por pulo nas três, só pulo de
  aproximação, espera quando cedo demais, defende em pé
  quando tarde demais — sem chutar no vazio.
- Super: só com 70 de energia, decisão espaçada
  (Mobile 5s, 3DS 300–600f, R36S 300f), alvo no chão e
  alcançável, chance com teto — nunca sempre nem spam.
  No 3DS a faixa genérica ≤150 conecta (avanço 4,6x18 +
  alcance 78 ≈ 161), sem whiff provado.
- Parede/canto: recuo encurralado descontado nas três
  (Mobile plano vira pulo pra frente com chance por
  dificuldade; 3DS/R36S desconto de canto) — imperfeição
  por dificuldade, sem andar contra parede travado.
- Defesa lendo altura e punição de whiff/startup com
  conta de frames nas três.

## Evidência (host, não é aparelho)

- `testar_auditoria_cpu_decisoes.py` (nesta pasta, com
  simulação dos cenários): antes **FALHAS 5**; depois
  **23 OK, FALHAS 0** (exit 0).
- Backup pré-correção: `MainActivity-antes-0.364.0.kt.bak`.
- 3DS `tools/check_syntax.sh`: OK (warnings antigos dos
  stubs). R36S sem alteração nesta rodada.
- Mobile sem compilação local nesta rodada: CI só quando
  o Guigo mandar subir.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
