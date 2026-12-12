# Raposinha das Trevas — companheira do Guigo

**Aprovada pelo Guigo — não mexer nela.**

Raposa original nossa, preta com anéis azuis brilhantes (inspirada no Umbreon Shiny, sem usar o personagem da Nintendo). Fica sempre no chão, ao lado das pernas do Guigo, seguindo ele onde ele for; os anéis acendem quando ele pula (incremento escolhido por ele).

## Como entra no MUGEN

Ela **não é um personagem jogável separado**: é um **Helper** do Guigo (estado 9000 em `chars/guigo/guigo.cns`), chamado no idle e mantido durante a luta:

- Posição: chão, ao lado das pernas (`x = Guigo.x - 34 * facing`, `y = 0`).
- Vira junto com o Guigo; animação parada (9000) ou trotando (9001) conforme a velocidade dele.
- Sem colisão (`NotHitBy SCA`), prioridade de sprite atrás do Guigo.
- Sprites dela entram no `guigo.sff`/`guigo.air` (anims 9000/9001), desenhados por nós a partir da prévia aprovada (`opcoes/guigo-fighters-snk.gif`).

Esta pasta guarda a documentação dela; se um dia ela virar lutadora própria, o `raposinha.def` nasce aqui.
