# Batuta v_idle2 desenhado — 2026-12-25

- Geração (1 imagem, media.image_gen, referência poses-cruas/v_idle.png):
  `opcoes/batuta-video-2026-12-25/idle2-nova/media-generation-create-one-new-professional-ha-0-720dadfe-a004-4c87-a3d8-6716f719d728.webp` (1280x1920)
- Conferência visual: cabelo CURTO raspado nas laterais (não longo), barba cheia,
  mesma roupa (regata/shorts cargo pretos, pulseiras de spike, tênis preto sola branca),
  tatuagem no braço direito, alargador, proporção igual às v_*; pose de respiro:
  joelhos mais flexionados, guarda um pouco mais baixa que o v_idle.
- Fundo gerado saiu magenta rosado (255,0,146), diferente das folhas (255,1,221):
  recorte pelo mesmo método do fatiar.py com limiar adaptado (m>110 em vez de >165,
  rim/despill ajustados). Sem halo magenta visível no sprite conferido lado a lado
  v_idle → v_idle2 → v_agachar.
- Pose crua recortada: `opcoes/batuta-video-2026-12-25/poses-cruas/v_idle2.png`
  (1280x1920, personagem encosta nas bordas do quadro gerado; poses.json atualizado).
- Aplicado em `mobile/app/src/main/assets/sprites/rodolpho/skin1/`:
  - `v_idle2.png` 287x430, fator 0.9773 (respiro abaixo do v_idle 295x440) — substitui o blend derivado v_idle+v_agachar 0.33
  - `idle2.png` canvas 287x440, base alinhada (mesmo padrão do aplicar.py)
  - blends regenerados como derivados declarados: `v_b_idle_idle233/67` (295x440),
    `v_b_idle2_agachar33/67` (301x430)
- `derivadas.json`: v_idle2 removido (agora desenhado); restam 44 blends derivados.
- `sprites-v.json`: v_idle2 e os 4 blends atualizados.
- `aplicar.py`: atualizado pra carregar o v_idle2 desenhado (287x430) em vez do blend,
  pra não regredir se rodar de novo.
- NÃO mexido: versão, clips, nada subido. Não é declaração de pronto — falta o bump/teste da outra frente.
