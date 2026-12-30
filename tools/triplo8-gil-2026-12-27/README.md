# Triplo8 Gil — 2026-12-27 (local, sem subir, não pronto)

24 poses novas `gl8_*` do Gil Kurtinho (esquiva, tonto, cair, rolamento,
andar trás, taunt, entrada, MAX, vitória, rasteira, soco, chute, empurrão CD,
recuo, forte, levantar, rec aérea, derrota, soco aéreo, impacto guarda,
bloquear, agachar, especial prep, super prep), folhas chroma magenta da
direção aprovada em 2026-12-24 + contato triplo7, conferidas uma a uma,
nenhuma descartada, sem aprovação do Guigo ainda. Cabelão castanho ondulado
até os ombros, bigode/cavanhaque/barba curta, tatuagens, camiseta
cinza-escuro, corrente prateada, cargo preta, magro, proporção do Darkness.

## Aplicação
- Mobile 0.344.0/code407: canvas 520, pés na base, cada pose substituindo slot
  blend `g2_b_*` sem `hit=` do clip semântico, ticks/hitboxes/dano intactos.
  Blend luta Gil **341→317/918**; Gil **216→240 poses novas**;
  514→538 sprites; zips 80 partes/7.603 sprites; fatorPoseGl8Gil20261227
  1.1818f; preload só gil; Sombra copia lendo a pasta, sem duplicar.
- 3DS 0.333.0: 24/24 em atlas novo `extra_gil2` (rgba5551, frames 770–793,
  tokens FR_XG2_00..23, dono 10), só no par solo/seleção, fallback equivalente,
  sem apagar nada; gfx.zip 2477 entradas/32091033 bytes. Soco/chute/empurrão/
  forte/impacto no clip andar, recuo/bloquear/especial no clip idle e agachar
  no clip bloquear-agachado (clips genéricos esgotados, declarado).
- R36S 2.224.0: 24/24 em slot variante/intermediário livre (gil-marvila
  segue 187 PNG, ch=9), fit no canvas do slot sem LARG novo, 154 pinos de
  versão.

## Ressalvas
Braços definidos em algumas poses; cabelo voando grande; tonto mãos na
cabeça; MAX com chamas roxas nos pés; vitória sorriso; empurrão de palmas
abertas aéreo; recuo aéreo; derrota horizontal no chão; especial/super com
chama roxa nas mãos; poses ativas em slot sem `hit=`; poses largas menores
no slot do R36S. Folhas geradas da referência aprovada, não desenho à mão
literal nem igual ao vídeo.

## Testes host (todos exit 0)
Frente (`testar_triplo8_gil.py`, FALHAS 0), paridade idempotente
(remapear/atlas/paridade reaplicados sem mudança), 3DS check_syntax +
remontar_gfx, R36S `make teste` headless (TESTE HEADLESS: OK), Mobile captura
real Robolectric BUILD SUCCESSFUL (oponente Gil, seleção grade 11 com
Sombra bloqueado, captura
`capturas-reais/triplo8-gil-2026-12-27/`, HUD/retratos sem caixa preta;
contato não é captura). Host não é aparelho.

Está em 64%, faltam 36%, gate fechado, Jhonatan fora. Pacote Projetos
atualizado sem aplicar. Nada subido, sem CI.
