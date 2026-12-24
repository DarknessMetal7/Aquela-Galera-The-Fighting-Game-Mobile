# Delta pronto pra subir — visual vídeo + foco (2026-12-22)

Arquivos alterados/criados nesta rodada (só `mobile/`):

## Jogo (entra no APK)
- `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
  apresentação refeita na pegada do vídeo + foco
  Darkness jogável / Batuta+Sombra oponentes / outros DLC.
- `app/src/main/assets/cenarios/bar.png`
  Usina do Metal aprofundada (960×540, 214 KB).

## Ferramentas/testes (não entra no APK)
- `tools/aplicar_visual_video2_2026_12_22.py`
- `tools/aprofundar_usina_2026_12_22.py`
- `tools/aplicar_foco_darkness_sombra_2026_12_22.py`
- `tools/testar_visual_video2_2026_12_22.py` (OK)
- `tools/testar_foco_darkness_sombra_2026_12_22.py` (OK)
- `tools/relatorio-visual-video2-2026-12-22.md`
- `tools/captura-real/capturar.sh` (CAPTURA_OPONENTE)
- `tools/captura-real/app/build.gradle.kts` (repasse da propriedade)
- `tools/captura-real/app/src/test/java/br/com/darknessmetal7/guigofighters/CapturaRealTest.kt`
  (oponente configurável + foto da seleção)
- Backups: `tools/backup-visual-video2-2026-12-22/`
  (MainActivity antes, antes-foco, bar.png antes) —
  não subir backup se o repo não guarda backup.

## Provas (captura real Robolectric/Skia, jogo rodando)
- `capturas-reais/captura-real-2026-12-22-usina-video2.png`
  Darkness × Batuta na Usina (BUILD SUCCESSFUL).
- `capturas-reais/captura-real-2026-12-22-usina-sombra-foco.png`
  Darkness × Sombra (+ `-selecao.png` com DLC visível).
- `capturas-reais/lado-a-lado-video-x-usina-video2.png`
  comparação rotulada vídeo × jogo real.

Sem bump de versão (quem coordena a subida decide).
Não testado em aparelho físico; jogo não declarado pronto.
