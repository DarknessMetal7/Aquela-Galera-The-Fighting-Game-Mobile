# Auditoria câmera/zoom/cantos — 2026-12-27

Local, sem subir, sem CI, não pronto. **Está em 65%, faltam 35%**,
gate fechado, Jhonatan fora. Versões: Mobile **0.368.0/code431**,
3DS 0.349.0 e R36S 2.239.0 (inalterados, já faziam certo).
Tamanho do lutador no Mobile não foi mexido (decisão pendente).

## Defeito provado e corrigido (Mobile)

Canônico (plano-mestre + 3DS/R36S): shake curto com decaimento
**sem tremer o HUD** — 3DS treme só o `camOff` do mundo e zera
antes do HUD; R36S treme via `cenaDX/cenaDY` e zera antes do HUD.

- No Mobile o shake transladava o **canvas inteiro** no `onDraw`
  externo, antes de desenhar a luta: HUD, anúncio e botões de
  toque tremiam junto, até ~40px (teto da amplitude), e o desenho
  do botão dessincronizava da área de toque registrada (que não
  tem shake) — toque na borda do botão podia errar no impacto.
- Correção: mesmo shake determinístico (oscilação no sentido do
  golpe, decaimento, degraus de 2px, escala de acessibilidade,
  guarda anti-NaN) movido pra dentro de `desenharLuta`, logo após
  o translate da câmera e antes do cenário — treme só o mundo
  (cenário/lutadores/efeitos), HUD/controles firmes depois do
  restore. Sem mudança de gameplay, frame data ou caixas.

## Auditado limpo nas três (simulação em host)

- Câmera só frente/tras seguindo o ponto médio, **zoom fixo 1**
  nas três; centros dos lutadores sempre dentro da tela em toda
  a grade de posições (Mobile paredes 50/910, alvo 340–620, zona
  morta 16, offset ×0,62; 3DS paredes 28/372, offset teto ±64
  virtual; R36S mundo 1024/tela 640, parede de tela camX+42..598,
  separação teto 556 em 200 passeios aleatórios × 900 quadros).
- Sem overshoot/oscilação da câmera Mobile mesmo com dt de
  travada (passo com teto 1); câmera reseta no centro a cada
  round nas três (Mobile 480, 3DS `limparResiduoLuta`, R36S
  `CAM_MAX/2`).
- Canto não prende nem empurra indevido: pushbox respeita a
  parede nas três (quem está no canto não é empurrado pra fora,
  o outro recua o resto); recuo de defesa/CD no canto volta pro
  atacante.
- Registrado sem inventar: palco do R36S é mais largo (mundo
  1024, câmera anda) e Mobile/3DS têm parede fixa na largura da
  tela com offset visual — desenho antigo das três, sem defeito
  provado nesta rodada.

## Evidência (host, não é aparelho)

- `testar_auditoria_camera_zoom_cantos.py`: antes FALHAS 3
  (shake fora do mundo/HUD tremendo), depois **18/18 OK**.
- Captura real Mobile 0.368.0 (Robolectric, BUILD SUCCESSFUL):
  `mobile/capturas-reais/auditoria-camera-zoom-cantos-2026-12-27/`
  luta Darkness × Batuta na Usina no impacto (PRIMEIRO GOLPE,
  HUD/botões alinhados e firmes) + seleção grade 11.
- R36S `make teste` headless: TESTE HEADLESS: OK.
- 3DS `tools/check_syntax.sh`: OK (só warnings antigos de stub).
- Backup pré-correção nesta pasta (`MainActivity-antes-0.367.0.kt.bak`).

Próximo sistema sugerido: plateia/cenário vivo ou partículas/
efeitos de golpe. Aparelho real e subida só quando o Guigo mandar.
