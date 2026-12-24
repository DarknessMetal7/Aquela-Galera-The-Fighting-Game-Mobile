# Mobile — apresentação refeita na pegada do vídeo (2026-12-22, 2ª rodada)

Depois do "Nada haver com o jogo do vídeo" (15:18) e do
"refazer do zero igual ao vídeo" (15:20): apresentação da
cena de luta Darkness × Batuta na Usina do Metal refeita
simples e direta, propagando fonte/HUD/controles pros
menus. Mecânicas, animações quadro a quadro, sprites
aprovados e áreas de toque intactos; nenhum asset do
vídeo copiado; nenhum lutador novo provisório mostrado.
Backup: `tools/backup-visual-video2-2026-12-22/`
(MainActivity + bar.png anteriores).
Scripts: `tools/aplicar_visual_video2_2026_12_22.py`,
`tools/aprofundar_usina_2026_12_22.py`,
`tools/testar_visual_video2_2026_12_22.py`.

## O que mudou

1. **Usina escura com profundidade** (`cenarios/bar.png`
   aprofundado + cor assada): sombras fundas, letreiro
   neon próprio "USINA DO METAL", lâmpadas quentes
   penduradas, correntes, reflexo roxo/quente no piso,
   grão e vinheta. No código saíram o véu rosa que lavava
   o palco, a faixa listrada do piso, os barris do miolo
   (só bordas, menores/escuros), feixes/cones contidos,
   plateia mais baixa e menor, pilares de frente escuros.
2. **HUD fino do vídeo**: vida mais fina e chapada,
   retrato pequeno com moldura roxa e nome ao lado,
   "ARCADE n/n · PTS" sob o nome, pausa sob o retrato
   direito, GUARDA/TONTURA como filetes sem rótulo,
   indicadores J1%/formas desligados por padrão (opção
   continua em Acessibilidade), formato/luta fora do
   centro durante a luta, energia fina com rótulo fora
   da barra, avisos (PRIMEIRO GOLPE! etc.) menores.
3. **Combo do vídeo**: corte vermelho atrás de
   "COMBINAÇÃO DE / N GOLPES!" inclinado, na lateral.
4. **Controles do vídeo**: direcional em 4 quadrados
   separados + miolo redondo, botões translúcidos com
   aro colorido e rótulo EMBAIXO do círculo. Posições
   aprovadas e áreas de toque exatamente as mesmas.
5. **Efeitos contidos/profissionais**: lascas de impacto
   menores e em menor número, speedlines curtas e
   apagando, anel de choque fino, partículas finas,
   fantasma de reação discreto, reflexo do lutador no
   piso mais presente (piso reflexivo do vídeo).
6. **Fonte de arcade** condensada em HUD e menus
   (sans-serif-condensed bold do Android, sem asset).

## Testes

- `tools/testar_visual_video2_2026_12_22.py`: TUDO OK
  (inclui miolo da Usina escuro, média 39/255).
- `tools/testar_mobile_video_2026_12_22.py`: 2 pinos já
  estavam velhos antes desta rodada (retrato 60/vida
  12–44 e pitch 0.98 do TTS não batiam com o código
  anterior); o resto OK.
- Captura real (Robolectric/Skia, jogo de verdade):
  `capturas-reais/captura-real-2026-12-22-usina-video2.png`
  e lado a lado com o quadro do vídeo em
  `capturas-reais/lado-a-lado-video-x-usina-video2.png`
  (montagem só de comparação, rotulada; a captura em si
  é do jogo rodando, sem recomposição).

## Diferenças honestas restantes

- O fundo ainda é arte vetorial nossa (janelões da
  usina), não a pintura detalhada do bar do vídeo:
  menos objetos pequenos, sem prateleiras/garrafas
  (cenário é a Usina, por decisão do Guigo).
- Os sprites são os aprovados atuais (proporção do
  Darkness), não os corpos pintados do vídeo; a
  iluminação roxa no corpo do vídeo não existe aqui.
- TAUNT continua no meio inferior (layout aprovado
  pelo Guigo), no vídeo fica à direita.
- Sem aparelho físico: fluidez/toque/fonte no Redmi
  só o aparelho/CI provam. Jogo NÃO declarado pronto
  nem igual ao vídeo.

## Foco Darkness + Batuta + Sombra (15:38, Guigo)

`tools/aplicar_foco_darkness_sombra_2026_12_22.py` +
`tools/testar_foco_darkness_sombra_2026_12_22.py` (OK):
só Darkness jogável; Batuta animado e Sombra chefão como
oponentes (VS/Treino/Sobrevivência/attract); Arcade direto
Darkness × Batuta → Sombra na Usina; seleção mostra os
outros apagados "EM BREVE · DLC" sem apagar ninguém,
selos OPONENTE/CHEFÃO, menus descrevem o foco, formato
1 VS 1. Captura real Darkness × Sombra + seleção:
`capturas-reais/captura-real-2026-12-22-usina-sombra-foco.png`
(+ `-selecao.png`). Captura da seleção sai escura por
causa do fade de transição da tela no momento da foto.
