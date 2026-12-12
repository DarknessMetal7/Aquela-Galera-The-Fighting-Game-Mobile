# Base MUGEN do Guigo Fighters — como montar

Estrutura inicial (esqueletos) do Guigo Fighters sobre motor aberto estilo MUGEN/Ikemen GO. Personagens, cenários e golpes são nossos; o motor é aberto e não vai dentro do repositório como código de terceiros — cada um baixa o motor e monta com os nossos arquivos.

## Estrutura

```
mugen/
  chars/
    guigo/       guigo.def / guigo.cmd / guigo.cns  (+ guigo.sff/.air/.snd/.act quando os sprites entrarem)
    raposinha/   documentação da companheira (Helper do Guigo, estado 9000)
  stages/
    pratica.def  cenário de prática com grade roxa escura (+ pratica.sff)
  data/
    system.def   menu/sistema (esqueleto pt-BR)
    select.def   seleção de personagens/cenários
```

## Montar no Ikemen GO (recomendado) ou MUGEN 1.1

1. Baixe o Ikemen GO (motor aberto) para a sua plataforma.
2. Copie `chars/guigo/` para a pasta `chars/` do motor e `stages/pratica.def` para `stages/`.
3. No `data/select.def` do motor, garanta as linhas:
   - `guigo, stages/pratica.def`
   - `stages/pratica.def` em `[ExtraStages]`
4. Abra o motor e escolha o Guigo no cenário de prática.

## O que ainda falta (um de cada vez, com aprovação do Guigo)

- Sprites/animações do Guigo (`guigo.sff`/`guigo.air`): idle, andar, pulo, taunts, golpes — estilo SNK, reconhecível da foto, magrinho.
- Sprites da raposinha (anims 9000/9001 dentro do guigo.sff) — visual aprovado, não mexer.
- `pratica.sff` (grade), sons (`guigo.snd`, músicas), menu/intro ilustrados.
- Novos lutadores: amigos/família a partir de fotos (fotos privadas, nunca no repo).
