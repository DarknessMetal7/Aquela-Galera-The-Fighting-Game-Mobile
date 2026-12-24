# Mobile — pegada do vídeo sobre a base atual (2026-12-22)

Escopo: só `mobile/`. Mecânicas e animações quadro a quadro
existentes preservadas; nada refeito do zero, nenhum rosto
inventado, nada subido, jogo **não** declarado pronto/igual ao
vídeo. Cenário é Usina do Metal (id 2), não bar.

## Aplicado em `MainActivity.kt` (backup em
`tools/backup-2026-12-22-mobile-video/MainActivity.kt.antes`,
sha256 `5389ed34…`; script reprodutível
`tools/aplicar_mobile_video_2026_12_22.py`)

1. **Preload que cabe no cache**: prioridade (núcleo 30 +
   assinatura → resto do corpo → intermediários → v15 → v25),
   intercalado pose a pose entre os lutadores em campo, para
   ao atingir 92% do teto em vez de expulsar o primeiro
   lutador. **Teto adaptativo**: 28 MiB low-RAM/fraco (teto
   histórico), 36/40/44/48 MiB conforme `largeMemoryClass`.
   **LUT quantizar** de 256 entradas, pixel a pixel idêntica.
2. **HUD mais fino, sem chip duplicado**: vida 40→32 de altura,
   retrato 80→60px, nome 30→24, timer menor, pausa menor,
   GUARDA/TONTURA acompanhando; chips de time só dos
   companheiros fora de campo e menores (1v1 solo: nenhum chip).
3. **Controles menores/transparentes, toque igual**: botões
   visuais r40→32 (TAUNT 34→28) com margem de toque compensando
   (32+17=49=40+9; TAUNT 28+15=43), direcional desenhado a 82%
   com área de toque exatamente a antiga, alfas menores.
4. **Narrador TTS pt-BR**: motor armado no início da luta
   (chamado do preload, com som ligado), voz vale com som
   ligado sem depender da leitura de acessibilidade; TalkBack
   separado (só anuncia se leitura ligada e voz não falar).
   Marcos do Guigo 11:43 (substituem 5/10/15): 3 meio
   entediado (pitch 0,72/rate 0,92), 5 entusiasmo do vídeo
   (0,82/1,04), 7+ muito empolgado (0,98/1,14), cada marco
   uma vez por combo, sem repetir. Não é voz gravada.
5. **Desafios total 60** no contador (era /35; armazenamento
   já era 60).
6. **Contraste/efeitos sem poluição**: véu do palco 52→74 de
   alfa atrás dos lutadores, faixa do HUD 128→104, ambiente da
   frente 14→8 pontinhos mais fracos, faíscas de impacto
   7–20→6–15 (hierarquia por força mantida), faíscas genéricas
   20→12, poeira mais discreta.

Sem bump de versão (quem coordena a subida decide).

## Testes locais

- `tools/testar_mobile_video_2026_12_22.py`: **TUDO OK**.
  Simulação do preload com tamanhos reais dos PNGs + LRU:
  Darkness×Mushi/Batuta/Sombra — antes ~320 MiB decodificados
  e zero poses do primeiro lutador; agora 25–26 MiB (teto 28,
  núcleo 20–22/30 de cada um), 36–37 MiB (teto 40, núcleo
  28–30/30), 44 MiB (teto 48, núcleo 30/30 dos dois).
  LUT idêntica nos 256 valores; pinos de HUD/controles/TTS/60.
- `tools/testar_compatibilidade_mobile.py`: **OK** (atualizado
  pro teto adaptativo/preload com orçamento).
- Testes históricos de versão (v56/v70/v73/v160/v304/efeitos/
  visual-fluido) já falhavam antes por pinos de versão/estado
  antigos; não foram reescritos nesta rodada.
- Captura real (Robolectric/Skia, compila o Kotlin real):
  `capturas-reais/captura-real-2026-12-22-usina-hud-fino.png`
  (Usina do Metal, Darkness×Batuta, PRIMEIRO GOLPE!),
  BUILD SUCCESSFUL com a fonte final; conferida: HUD fino,
  sem chip duplicado no 1v1, controles menores. Lutadores
  ainda lavados contra o fundo movimentado da Usina --
  contraste melhorou no véu, não está igual ao vídeo.
  Não é aparelho físico.

## Limites honestos

Sem aparelho real: TTS pt-BR no Redmi, heap/fluidez 60fps,
toque e leitura do HUD fino só o aparelho/CI provam. Em teto
28 MiB o núcleo não cabe inteiro (20–22/30 por lutador) — o
restante carrega sob demanda, mas agora igual pros dois e sem
decodificar o personagem inteiro. Voz gravada do narrador
continua pendente das gravações.
