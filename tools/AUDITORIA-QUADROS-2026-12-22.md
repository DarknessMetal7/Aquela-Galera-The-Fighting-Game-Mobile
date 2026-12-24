# Auditoria de quadros — 6 principais + Sombra (2026-12-22, local)

Método: contagem de arquivos/distintos (hash), parse dos clips de
cada motor, transições com/sem intermediário e salto de silhueta
(1−IoU do alfa) onde aplicável. Não declara pronto nem igual ao
vídeo; intermediário derivado não é desenho à mão.

## Mobile 0.168.0 → 0.168.1
- Sprites/pasta: guigo 343 (343 distintos), rodolpho 328 (327),
  nuscas/piu/mushi 323 (322), alex 326 (325), sombra 313 (309).
- 433 clips, 6182 subquadros, 6816 ticks, 5749 transições:
  mesma pose consecutiva 6 (0,1%), tocando morph `m_` 2338
  (40,7%), sem morph 3411. Salto sem morph (guigo): média 0,238,
  p90 0,504, máx 0,718 (agachar2↔chute, snap do ativo — não
  mexer no ativo).
- **Lacuna maior viável:** 83 clips sem nenhum morph, quase todos
  transições de movimentação/assinatura de deslocamento.
  Corrigido na 0.168.1: 54 clips/70 slots/28 pares/190 PNGs,
  sem morph 83→29, ticks/hit por índice idênticos.
- Restam: 10 clips genéricos sem morph (asset exigiria gerar nas
  pastas dos 5 novos provisórios — rosto não aprovado, não
  mexer), ciclo corridaInicio/virarCorrida puro (correr 1–6 sem
  slot de variante pra trocar sem perder pose/tick), Mushi usa
  genérico em várias transições.

## 3DS 0.164.0 (sem alteração nesta rodada)
- gfx f/var/meio: darkness 185 (180 distintos), batuta/nuscas/
  piu/mushi 162 (156), alex 158 (153), sombra 51 (49 — forma
  padrão; no golpe copia o estilo).
- 274 clips, 6136 subquadros, 6320 ticks, 5862 transições,
  mesma pose 0, tocando MEIO 2363 (40,3%).
- 12 clips sem meio: esquiva (27t), correr tick dos 6 (18t cada)
  + correr genérico (18t), dash trás (12t ×4). Atlas meio tem
  gate solo/seleção e heap Old apertado: mexer exige rodada
  própria com medição de heap, não foi feito aqui.

## R36S v2.51.0 (sem alteração nesta rodada)
- Sprites/pasta: guigo 186 (184 distintos), demais 173
  (rodolpho 170, nuscas/alex 166, piu 164, mushi 165,
  sombra 153 — 20 duplicados byte a byte).
- 151 clips QuadroClip, 4148 quadros (1 tick), 3997 transições,
  mesma pose 0. Simulação do gate do morph em tempo real nos
  clips (loop): elegíveis 997, bloqueadas por família anterior
  <2 ticks 87, mesma pose-base sem morph por desenho 3036
  (variante _b/_c de movimento secundário, salto pequeno).
- Bloqueios concentrados: pouso (7/11 por clip), soco (4),
  assenta (3–4), dash frente (3), virar (morph desligado na
  virada). Liberar morph em pose de 1 tick faria a pose pura
  nunca pousar (só midpoints) — não aplicado sem prova visual
  no aparelho/host comparando.

## O que falta (todas)
Desenho à mão quadro a quadro padrão do vídeo, aprovação visual
do Guigo, CI verde, teste em aparelho real e zerar conferindo.
Nada foi subido.
