# Auditoria projéteis/golpes únicos — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: projéteis e golpes únicos por
personagem nas três versões (nasce, viaja, acerta/defende,
some na borda, sem duplicar nem atravessar indevido).
**Está em 65%, faltam 35%**, gate fechado, Jhonatan fora.

## Defeitos provados e corrigidos

1. **3DS: Darkness soltava projétil.** O X neutro/forte caía
   no ramo genérico `atkPendente` e disparava a treva voando
   (dano 12, velProj 6,9), contra a regra "Darkness sem
   projétil, só garras" — Mobile (avanço rasgando) e R36S
   (`comecaGarra`) já eram garra. Agora avança rasgando
   corpo a corpo (dirTipo 3 igual Alex/Rafael, dano do
   especial, forte x1,6, alcance 62, frame data intacta);
   ficha vira "Garras das Trevas" velProj 0; CPU dele lê
   distância de garra (55–125) em vez de treva de longe
   (90–240). Frente+X segue a sequência de garras x3.
2. **Mobile: duplicava projétil do mesmo dono.** Recuperação
   do especial (0,58s) é menor que a viagem da onda (~1,6s)
   e não havia trava no neutro/forte (só no super do
   Batuta): dava pra empilhar duas ondas/diagnósticos.
   Agora um por dono, igual R36S/3DS: nem começa nem gasta
   com o próprio voando; Sombra vale o próximo estilo.
3. **3DS: forte gasto no vazio.** Com o próprio projétil
   voando, `dispararProjetil` recusava mas os 50 do forte
   já tinham saído no dispatch. Recusa antes de gastar
   (neutro idem), valendo o próximo estilo do Sombra.

Versões: **Mobile 0.363.0/code426 → 0.364.0/code427**;
**3DS 0.345.0 → 0.346.0**; R36S 2.235.0 inalterado
(referência do gate). READMEs das duas atualizados.

## Auditado limpo (sem defeito provado)

- Quem solta projétil: Mobile/R36S Batuta (Punho Sísmico +
  onda gigante do super) e Jão (Diagnóstico Seco); 3DS
  também Piu (nota) e Mushi (tremor baixo) — kit legado
  divergente já declarado nas auditorias anteriores,
  igualar é decisão maior, não desta rodada. Jhonatan fora
  nas três (Pisada guardada sem uso).
- Clash: opostos se anulam nas três; onda gigante engole a
  normal e gigante x gigante anula (Mobile/R36S).
- Borda: some ao sair da arena nas três, sem acertar atrás.
- Caído/invulnerável/esquiva: atravessa sem ser consumido
  nas três (Mobile caido/invulnT; 3DS res==0 não consome;
  R36S ACT_DOWN/esquivaInvuln). Defesa consome e chipa.
- Nascimento no fim do startup (interrompível apanhando
  antes) e contato só por caixa x hurtbox nas três.
- Golpes únicos (cima+especial) sem projétil novo: teleporte
  do Darkness, agarrões, contra-ataque etc. não duplicam.

## Evidência (host, não é aparelho)

- `testar_auditoria_projeteis.py` (nesta pasta): antes
  **FALHAS 6**; depois **FALHAS 0** (13 checagens, exit 0).
- Backups pré-correção nesta pasta:
  `MainActivity-antes-0.363.0.kt.bak`,
  `main-3ds-antes-0.345.0.c.bak`.
- 3DS `tools/check_syntax.sh`: OK (exit 0, warnings antigos
  dos stubs). R36S sem alteração; `make teste` estourou o
  tempo de compilação nesta rodada (não declarado verde).
- Mobile sem Java/Gradle local: compilação só no CI
  futuro, quando o Guigo mandar subir.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
