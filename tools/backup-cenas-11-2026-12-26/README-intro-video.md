# Intro em vídeo — Aquela Galera - The Fighting Game

Gerada em 2026-12-22 com `gerar_intro.py`, usando **somente sprites já
existentes** do jogo: os 11 amigos (Darkness, Batuta, Nuscas, Piu, Alex,
Mushi + João, Jonathan, Rafael, Gil e PV com o visual **provisório** do
jogo, rotulado internamente — sem rosto aprovado inventado, sem raposa),
mesma altura desenhada e escala uniforme, plaquinha com o nome de cada
um sob os pés, e o logo oficial de `app/src/main/assets/logo.png`.
Show detalhado e lotado desenhado por código (palco, telões com
equalizador, confete, fumaça, plateia ao fundo e em primeiro plano com
mãos/celulares); banda e público são silhuetas sem rosto. Áudio
sintetizado por código (riff metal próprio, sem música de terceiros).
Sem escrito/legenda no canto em nenhuma fase (pedido do Guigo).

## Roteiro (15 s, 30 fps)

1. **0–4,8 s** — Praça à noite, show de metal lotado (palco "SHOW DE
   METAL", telões, confete, plateia), os 11 amigos curtindo animados no
   ritmo (ciclo taunt/vitória/pular/idle, pulinho e balanço de cada um),
   plaquinha com o nome de cada um; sem legenda no canto.
2. **4,8–6,0 s** — Alex para de curtir, encara e aponta pro Mushi, arma o
   soco; os outros param e olham (sem legenda no canto).
3. **6,0 s** — Impacto: POW!, flash, tremida de tela, Mushi voa pra trás,
   a música corta.
4. **6,3–9,2 s** — Todos preocupados ("!", balões "Mushi?!", "Alex, para!",
   "Que isso, cara?!"), Mushi cai e levanta tonto, Alex de deboche.
5. **9,2–11,4 s** — Câmera sobe: a praça sai por baixo, céu estrelado e a
   lua vem pro centro.
6. **11,0–15 s** — Título Aquela Galera vindo pro centro sobre a lua,
   "By DarknessMetal7" e placa pulsante
   **"TOQUE NA TELA OU APERTE START"**.

## Arquivos

| Arquivo | Resolução | Codec | Tamanho |
|---|---|---|---|
| `intro-aquela-galera-720p.mp4` | 1280×720, 30 fps | H.264 High + AAC 160k | 6.416.525 bytes (~6,1 MB) |
| `intro-aquela-galera-480p-mobile.mp4` | 854×480, 30 fps | H.264 Main + AAC 96k | 1.713.005 bytes (~1,6 MB) |
| `intro-aquela-galera-360p-leve.mp4` | 640×360, 30 fps | H.264 Baseline 3.1 + AAC 80k | 1.511.327 bytes (~1,4 MB) |
| `intro-aquela-galera-400x240-3ds-tamanho.mp4` | 400×240, 24 fps | H.264 Baseline 3.0 + AAC 64k | 717.458 bytes (~0,68 MB) |

Frames de prova conferidos em `frames-prova/` (folha `00-folha-de-prova.png`
+ 7 frames). Decodificação completa validada com ffmpeg (`DECODE_OK`);
áudio mean −13 dB / max 0 dB.

## Avaliação: embutir no jogo?

**Não embuti no código nesta entrega** — de propósito, pra não quebrar nada
nem mexer em Regra sem o Guigo aprovar. A intro **já existe dentro do jogo**
nas duas versões (Mobile: cena da praça no `MainActivity.kt`; 3DS:
`desenharIntroTopo` em `3ds/source/main.c`), então o vídeo é um extra
(opcional: abertura em vídeo, trailer, tela de título animada), não um
substituto obrigatório.

- **Mobile (Android): viável e simples.** H.264+AAC é o formato nativo do
  Android (`VideoView`/`MediaPlayer`, sem biblioteca nova). A versão 480p
  (1,7 MB) ou 360p (1,3 MB) em `res/raw` ou `assets` soma pouco perto dos
  ~275 MB de assets atuais. Cuidados: pular com toque/START, não travar em
  aparelho fraco (Baseline 360p é o mais seguro) e testar no Redmi real
  antes de declarar pronto. Mexer no `MainActivity.kt` (arquivo gigante)
  exige build + teste — não fazer sem aprovação e sem conferir no aparelho.
- **3DS: não viável como MP4.** O homebrew atual não tem decodificador
  H.264; o 3DS só acelera vídeo no formato oficial Moflex (ferramenta da
  Nintendo, fora do nosso alcance) e decodificar H.264 por software no
  Old 3DS é pesado e arriscado. O arquivo 400×240 serve só como referência
  de tamanho (~0,54 MB). No 3DS, o certo é manter/aperfeiçoar a intro
  desenhada pelo próprio jogo, que já existe.
- **R36S (Linux): viável com ressalva.** H.264 Baseline 640×360 roda fácil
  no hardware, mas depende de o port ter um player (ffmpeg/mpv/SDL) — o
  port atual não foi alterado aqui. Alternativa sem player: sequência de
  frames (JPEG/PNG) tocada pelo próprio jogo, maior e mais trabalhosa.

## Limites honestos (conferidos nos frames)

- Animação é por poses dos sprites existentes (idle/taunt/soco/hit/cair/
  tonto/bloquear) com pulos no ritmo — não é animação quadro a quadro nova
  desenhada à mão; não declarar "igual ao vídeo de referência" sem o Guigo
  ver e aprovar.
- No impacto, o Mushi recua encostando no Piu por um instante (lê como o
  Piu segurando ele); as silhuetas da banda ficam quase escondidas atrás da
  turma e o banner "SHOW DE METAL" é parcialmente coberto pelas cabeças.
- Não foi testado em aparelho real (é um arquivo de vídeo, não build do
  jogo); embutir exige a aprovação e o teste descritos acima.
