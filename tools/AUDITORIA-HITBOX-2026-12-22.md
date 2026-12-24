# Auditoria hitbox/hurtbox/pushbox — 2026-12-22 (Mobile 0.166.0 / 3DS 0.160.0 / R36S 2.49.0)

Pedido do Guigo: hitbox provavelmente erradas; comparar distância, largura,
comprimento e altura de todas as caixas de todos os personagens contra todos,
proporção igual à do Darkness, cabelo do Darkness bugado. Sem upload.

## Método
Sprite alfa medido na escala desenhada real (Mobile: altura 348×1,02=355px
virtuais, largura = altura×aspecto×larguraEscala), por faixa de altura
(cabeça/peito/pernas e faixa da hitbox de cada golpe). Caixas são
compartilhadas por todos (proporção Darkness), então a matriz
todos-contra-todos colapsa: distância máxima de conexão centro-a-centro =
frente da hitbox do atacante + frente da hurtbox do defensor (igual pra
qualquer defensor); distância mínima = pushbox. Exceções registradas:
garra do Darkness +10px, Rafael membros longos +20px (dano menor compensa).

## O que estava errado (Mobile, px virtuais)
| medida | sprite desenhado | caixa antes | caixa agora |
|---|---|---|---|
| idle largura (12 lutadores) | 172–273 | hurt 79 | hurt 106 |
| idle peito, frente | +63..+101 | hurt frente +40 | +53 |
| separação mínima (push) | troncos ~110–150 | 72 (corpos se atravessavam) | 96 |
| soco, ponta na faixa | mediana 129 (95–167) | frente 114 | 131 |
| chute, ponta na faixa | mediana ~113–129 | frente 118 | 129 |
| especial, ponta na faixa | mediana 158 | frente 122 | 141 |
| agachado, topo da cabeça | ~290 | hurt topo 211 (soco atravessava a cabeça) | 269 |
| em pé, topo | 345–355 | hurt topo 333 | 341 |
| alcance CPU (alcanceCorpoACorpo) | frente real 114–122 | frente+22 (CPU decidia whiff) | = frente real |
| Assombrado idle | 273 (+38% que Darkness 198) | larguraEscala 1,0 | 0,80 → 218 |
| Rafael altura | — | alturaEscala 1,06 | 1,02 (igual Darkness) |

Matriz de conexão (centro-a-centro, qualquer defensor):
antes soco ≤154 / chute ≤158 / especial ≤162, mínima 72.
Agora soco ≤184 / chute ≤182 / especial ≤194 (Darkness garra ≤194,
Rafael ≤204/202/214), mínima 96. Janela útil do soco 82→88px.

## Irmãs (mesma correção, escala própria)
- 3DS (sprite ~140px): hurt 34→38 de largura, push separação 34–40→42–44,
  frente hit +4 (soco 56–58, chute 58–60, garra 58–60). Agachado lá já
  estava certo (topo 112/140); chute baixo é intencional (comentário da CPU).
- R36S (sprite 216px, idle 98 de largura): hurt 52×196→64×204,
  push 44×168→54×176 (mínima 54), agachado 56×124→64×160,
  caído 112×38→128×44, soco frente 90→98, chute 102→110,
  garra 104/108/112→112/116/120, rasteira 92→100, soco baixo 84→92.
  Pinos de caixa/versão do teste headless atualizados pros valores novos.

## Cabelo do Darkness
Fragmento desligado flutuando acima da cabeça (pedaço de cabelo/artefato):
especial/especialv15/v25 (466px), vitoria/vitoria2/d_vitoria* (752–758px),
d_guarda* (33px no canto) — removidos só os componentes desligados do topo
em 19 PNGs do Mobile (backup tools/sprites-guigo-antes-cabelo-v166.zip).
R36S não tinha o fragmento; frames darkness_f* do 3DS escaneados sem fragmento no topo e conferidos visualmente (cabelo íntegro; f14/f16 são poses estreitas já existentes). Restam partículas de casaco/perna se dissolvendo
(chute/soco/cair) — parecem efeito intencional, não removidas.
Faixas de balanço do cabelo: topo travado, meio até ~5px correndo — sem tear.

## Balanceamento (registrado, não escondido)
- Todos alcançam ~30px mais longe e apanham numa caixa ~34% mais larga:
  pressão e combos conectam de mais longe; separação mínima maior compensa
  parte (janela do soco só +6px).
- Soco em pé agora acerta quem está agachado (antes passava por cima da
  caixa, mas atravessava a cabeça desenhada): mixup alto/baixo muda —
  defesa agachada precisa bloquear soco; rasteira/soco baixo seguem baixos.
- Assombrado mais estreito visualmente; Rafael 4% mais baixo.
- Frame data, dano, vida, velocidade, custos: intactos nas três.
- PvP: caixas são derivadas dos dois lados pelo mesmo código; versões
  diferentes entre host/convidado podem divergir contato — atualizar os dois.

## Testes/prova
- tools/testar_hitbox_v166.py: PASSOU (caixas, matriz, cabelo, paridade).
- Overlay sobre sprite real: renders/overlay-hitbox-v166-conecta184.png
  (render de conferência, NÃO é captura do aparelho).
- R36S teste headless compilado e rodado: TESTE HEADLESS: OK (antes também OK; pinos de caixa/versão atualizados).
- 3DS: test_acessibilidade 1421/1421, test_balanceamento OK.
- Sem Java/Kotlin local: APK não compilado; sem teste em aparelho; sem upload.
