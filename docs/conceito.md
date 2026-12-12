# Guigo Fighters — Conceito (confirmado pelo Guigo)

> **Nome atual: Guigo Fighters** (antes Smash Fighter). Dois repositórios: **Guigo Fighters 3DS** e **Guigo Fighters Mobile** (APK com botões virtuais). **Base MUGEN**: motor aberto estilo MUGEN/Ikemen GO no Mobile; versão leve própria no 3DS, com a mesma base de personagens. Leve e fluido em todos os modelos de 3DS (Old, Old XL, New, New XL, 2DS, New 2DS XL), meta 60 fps.
>
> Estilo: sprites estilo SNK, câmera na distância do KOF, personagens reconhecíveis a partir das fotos que o Guigo mandar (desenho nosso; **fotos privadas, nunca no repositório**). Nada de assets de empresas: personagens, cenários, músicas e nomes nossos.

## Como a jogabilidade fica "igual"

A sensação de jogo vem das **regras e comandos**, não da arte. O que replicamos (mecânicas genéricas do gênero):

- **Objetivo**: aumentar a **porcentagem (%)** do oponente; quanto maior a %, maior o **knockback** (empurrão). Saiu dos limites da arena = perde 1 **vida** (modo vidas) ou ponto (modo tempo).
- **Movimento**: andar/correr, pulo + pulo duplo, queda rápida, agachar, virar no ar, segurar na borda da plataforma e subir (com opção de ataque/rolamento ao subir).
- **Comandos (3DS)**: Circle Pad/D-pad move; **A** ataque normal; **B** especial; direção + A = ataque direcional; direção rápida + A = **smash** (carregável); no ar A + direção = **aéreo**; **L/R** escudo; escudo + direção = **esquiva/rolamento**; escudo + A (ou botão dedicado) = **agarrão**, depois arremesso por direção; **X/Y** pulo (configurável).
- **Especiais por direção** (cada lutador tem os 4, com função equivalente ao arquétipo):
  - **Neutro**: projétil, carga ou golpe característico.
  - **Frente**: avanço, projétil pesado ou golpe de aproximação.
  - **Cima**: recuperação vertical (voltar pra arena) que também acerta.
  - **Baixo**: golpe de controle, contra-ataque, armadilha ou transformação de estado.
- **Física**: gravidade, velocidade de queda e peso diferentes por lutador; hitstun proporcional ao dano; escudo que encolhe e pode quebrar; itens opcionais (ligar/desligar, como no competitivo desligado).

## Tabela de equivalência de função/dano por arquétipo

Valores de **referência genéricos** de balanceamento (dano em %, faixas típicas do gênero) — não é cópia de frame data proprietário; o ajuste fino é nosso, testando.

| Arquétipo (nosso) | Peso/velocidade | Jab | Smash | Aéreo forte | Especial neutro | Especial frente | Especial cima | Agarrão/arremesso |
|---|---|---|---|---|---|---|---|---|
| Kael — equilibrado de projétil | médio / média | 3–5% | 14–18% | 12–15% | projétil 6–10% | avanço 8–12% | recuperação 5–8% | 8–11% |
| Lina — espadachim rápida | leve / rápida | 2–4% (multi-hit) | 12–16% | 10–14% | lâmina de vento 5–8% | estocada 7–11% | corte ascendente 6–9% | 7–10% |
| Bruto — peso-pesado agarrador | pesado / lento | 5–7% | 20–26% | 16–20% | soco carregado 12–20% | ombrada 12–16% | salto pesado 10–14% | 12–16% |
| Nox — sombra furtiva | leve / muito rápida | 2–3% rápido | 13–17% | 11–14% | garra sombria 6–9% | teleporte curto + golpe 8% | salto sombrio 5% | 8–10% |
| Pirra — pirata do canhão | médio-pesado / lenta | 4–6% | 17–22% | 13–17% | tiro de canhão 10–16% | bomba rolante 9–13% | explosão propulsora 8–12% | 9–12% |
| Yara — maga elemental | leve / média | 3–5% | 15–20% | 12–16% | magia carregável 8–18% | onda elemental 9–13% | voo mágico 6–9% | 7–9% |
| Volt — robô elétrico | médio / média | 3–5% | 15–19% | 12–15% | choque contínuo 4–9% | descarga em área 9–12% | propulsão elétrica 7–10% | 9–12% (choque) |
| Flora — guardiã da floresta | médio / média | 3–5% (alcance) | 14–18% | 11–15% | semente explosiva 7–11% | chicote longo 8–12% | vinha que puxa 5–8% | 8–11% (alcance) |

Regra de balanceamento: quem é rápido e leve bate menos e voa mais longe; quem é pesado e lento bate mais e aguenta % maior. Nenhum golpe "grátis": todo especial forte tem recuperação (tempo vulnerável) proporcional.

## Meta de fluidez e viabilidade no 3DS (honesta)

- **60 fps como meta** em todos os modelos (Old 3DS, Old XL, New 3DS, New XL, 2DS, New 2DS XL), `SystemMode: 64MB`, sem efeito 3D obrigatório.
- **Sprites 2D desenhados por nós** (pixel-art própria, animações por quadros), cenários 2D em camadas — leve para o Old 3DS, bem mais leve que um jogo 3D de Nintendo 64. É assim que a fluidez "igual" é alcançável: o jogo original rodava a 60 fps com modelos 3D simples; o nosso, em 2D, tem folga de sobra.
- Assets embutidos no app, sem download; pt-BR em tudo; identidade preto+roxo do Guigo/DarknessMetal7 nos menus.
- **Limites honestos**: 4 lutadores simultâneos e IA são viáveis em 2D; online é fase distante (exige servidor e muito teste); som/música originais compostos por nós.

## Fases de construção

1. **Protótipo 1v1** (prova de fluidez): 2 lutadores (ex.: Kael × Lina), 1 arena (Ilha do Eclipse), física de %/knockback, comandos completos, vidas. Foto/vídeo do resultado antes de teste.
2. **Elenco**: os 8 lutadores das opções aprovadas, cada um com os 4 especiais e balanceamento da tabela.
3. **Modos**: versus contra IA (dificuldades), treino, torneio local, itens liga/desliga, 4 jogadores (IA/local).
4. **Polimento**: sons por lutador, música original, menus ilustrados estilo família, banner/ícone/som do banner.

## Opções para o Guigo escolher

- Personagens: `opcoes/personagens.png` — Kael, Lina, Bruto, Nox, Pirra, Yara, Volt, Flora.
- Cenários: `opcoes/cenarios.png` — Ilha do Eclipse, Porto Celeste, Floresta Viva.
- Decisões: quais lutadores entram primeiro; nome do jogo; arena do protótipo; vidas padrão (ex.: 4) e tempo.

## Smash Fighter — nome e lutador nº 1 (2026-12-11)

- **Nome do jogo: Smash Fighter** (definido pelo Guigo).
- **Guigo é o lutador nº 1**: cabelão cacheado roxo solto, magrinho, bigode com cavanhaque, olhos com sombra/lápis, estilo metal — desenhado a partir das fotos que ele mesmo mandou (desenho estilizado nosso; **as fotos são privadas e nunca vão para o repositório**).
- **Arquétipo: magia das trevas** (escolha dele) — equilibrado-rápido, projéteis de trevas roxos, teleporte/sombra como recuperação, golpes com aura roxa. Referência de balanceamento: jab 3–4%, smash 14–18%, especial neutro (orbe das trevas carregável) 7–16%, especial frente (avanço sombrio) 8–12%, especial cima (teleporte de sombra) 4–6%, especial baixo (onda de trevas/controle) 7–11%, agarrão 8–11%.
- Opções visuais dele: `opcoes/guigo-personagem.png` (1 camiseta metal, 2 colete metal com chifres \m/, 3 sobretudo trevas roxas) — aguardando ele escolher.
- **Amigos, família e parentes** entrarão como lutadores a partir de fotos (corpo inteiro em pé + rosto), sempre como desenho estilizado nosso; fotos nunca são copiadas para o projeto/repositório.

## Movimentos do Guigo — descrições dele (2026-12-12)

- **Visual**: magrinho (nunca musculoso), headbanger, misterioso, cabelo cacheado longo roxo escuro. Opção visual escolhida: **2, Colete Metal** (2026-12-11 23:53). Imagem realista 2D aprovada como direção, **ainda não é a oficial**.
- **Parado (idle)**: em pé reto, braços cruzados, olhando para o adversário; de vez em quando estica os braços, estala os dedos e revira os olhos, ansioso para a luta começar. Incremento escolhido por ele: **aura roxa fraca pulsando nos braços cruzados**. GIF v3 (`opcoes/guigo-idle-v3.gif`) gerado e enviado — **aguardando aprovação dele**; versões anteriores rejeitadas (gesto 🤘 no idle e corpo musculoso).
- **Taunt**: toca guitarra invisível e termina com o chifrinho 🤘 (o gesto é só no taunt, não no idle).
- **Regra de trabalho**: antes de gerar imagem/vídeo/GIF, aguardar os detalhes dele, dar opções de incremento e só gerar após o "pode gerar". Movimentos um de cada vez. Jogo leve e fluido em todos os modelos de 3DS (Old e New).

## Guigo Fighters — tudo confirmado (2026-12-12)

Pedido dele: "Faz tudo que já temos confirmado até agora."

### Plataformas e base
- **Guigo Fighters 3DS** e **Guigo Fighters Mobile** — dois repositórios.
- **Base MUGEN**: no Mobile, motor aberto estilo MUGEN/Ikemen GO (menu, rounds, vida, CPU prontos; nós criamos personagens/cenários/golpes). No 3DS, versão leve própria com a mesma base de personagens. Leve e fluido em todos os modelos de 3DS.
- Mobile: APK com botões virtuais na tela para movimentar e fazer as ações.

### Estilo visual e ritmo de jogo
- Sprites estilo SNK, câmera na distância do KOF, jogo mais 2D mas reconhecível: quem é quem a partir das fotos das pessoas que ele mandar.
- **Ritmo igual ao The King of Fighters 2002** (confirmado por ele): personagens fluidos, movimentação rápida e responsiva, corrida, pulos curtos e longos, combos rápidos, câmera e sensação equivalentes — mecânicas genéricas do gênero, **sem copiar assets nem código da SNK**. Parâmetros do Guigo no MUGEN já ajustados para esse ritmo (andar/correr/pulos rápidos, fricção alta para parar e virar na hora, animações curtas).
- Fotos são privadas, só referência de desenho, nunca vão ao repositório.

### Guigo — lutador nº 1
- Magrinho (**nunca musculoso**), headbanger, misterioso, cabelão cacheado roxo escuro solto, bigode com cavanhaque, olhos com sombra/lápis, colete/jaqueta metal preta, camiseta com a logo **Darkness Metal** (não Iron Maiden), jeans rasgado, tênis. Arquétipo **magia das trevas**, equilibrado-rápido.
- **Idle**: em pé reto, braços cruzados com aura roxa fraca pulsando, olhando para o adversário; às vezes estica os braços, estala os dedos e revira os olhos, ansioso para a luta começar.
- **Taunt 1**: toca guitarra invisível e termina com o chifrinho. **Taunt 2**: estica os braços para frente cruzando as mãos, estala praticamente todos os dedos das duas mãos e demonstra ansiedade.
- Golpes de trevas: orbe das trevas carregável, avanço sombrio, teleporte de sombra, onda de trevas.

### Companheira — raposinha das trevas (aprovada, não mexer)
- Raposinha **original** nossa, preta com anéis azuis brilhantes (inspirada no Umbreon Shiny, sem usar o personagem da Nintendo, para não arriscar o repositório).
- Fica sempre no chão, ao lado das pernas do Guigo, seguindo ele onde ele for. **Ele aprovou e pediu para não mexer mais nela.**

### Cenário de prática
- Grade quadriculada roxa escura (fundo e chão), estilo modo de treino dos jogos de luta famosos. É o primeiro cenário.

### Lista completa do jogo (dele)
Menu, intro, cenários e plataformas, opções de partida (tempo, vidas), modos (história, versus CPU, treino), ícone, banner, som do banner, som da intro, música de cada cenário, sons dos golpes/ações/botões, configurações de som, vidas no versus CPU, dificuldade da CPU — o mais parecido possível com os originais, do nosso jeito. Uma coisa de cada vez.

### Regras de trabalho
- Antes de gerar imagem/vídeo/GIF: aguardar os detalhes dele, dar **pelo menos 5 variações de opções diferentes, sempre com imagem real ou o mais parecido possível**, e só gerar após o "pode gerar".
- Repositório é o registro vivo: salvar ideias e trabalho; só substituir o que ele confirmar que pode substituir. Vale para todos os homebrews.
- Economizar o limite de uso para durar até a renovação; avisar a cada 10%.
