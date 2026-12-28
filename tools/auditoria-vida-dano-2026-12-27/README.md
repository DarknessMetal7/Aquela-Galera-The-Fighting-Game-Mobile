# Auditoria vida/dano — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: tabela de vida/dano dos 11 nas
três versões, Sombra chefão x1,24/x1,16 e jogável, golpes
básicos/especiais/super. **Está em 65%, faltam 35%**, gate
fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile)

O snapshot PvP/replay do Mobile não levava a vida máxima do
Sombra (`vidaMaxPropria`, fixada no estilo inicial; chefão
x1,24). No convidado/replay ela era recalculada do estilo
**atual** a cada snapshot — e o `def` muda na troca de
estilo. Exemplo: Sombra começou copiando o Batuta (máximo
132), trocou pra Piu e o convidado lia máximo 96 com vida
120, acima do máximo (barra/fração/SDM errados na tela do
convidado e no replay; chefão idem, 163,68 → 119,04).

Correção: campo aditivo 60 no `pvpCodificarLutador` leva
`vidaMaxPropria`; `pvpAplicarLutador` lê com clamp 0..400 e
fallback pro recálculo antigo se o host for velho (convidado
antigo ignora o campo). Igual ao 3DS, que já levava
`assombradoHpMax` no snapshot (put16/get16). Comentários
velhos "vida 110/170, dano +25%" atualizados pro canônico.

Versões: **Mobile 0.362.0/code425 → 0.363.0/code426**;
3DS 0.345.0 e R36S 2.235.0 inalterados (referência).
README do Mobile atualizado.

## Auditado limpo (sem defeito provado)

- Tabela base Mobile = 3DS idêntica nos 12 (vida/soco/
  chute/especial): Darkness 110/5/8/12, Batuta 132/9/13/18,
  Nuscas 100/6/9/11, Piu 96/5/8/11, Mushi 122/6/9/16,
  Alex 100/6/7/12, Sombra identidade 110/5/8/12,
  Jão 104/5/8/11, Jhonatan 128/8/11/15 (fora), Rafael
  100/4/7/11, Gil 108/6/8/12, PV 96/5/7/11.
- R36S `CHAR_HP` = vida Mobile x10 exata dos 11; dano é
  economia própria declarada (`CHAR_DMG` raiz do DPS,
  2.84.0) — não rebalanceada sem prova.
- Chefão x1,24 vida / x1,16 dano nas três; Sombra jogável
  com vida/dano do estilo inicial, máximo fixo na troca de
  estilo nas três (host); energia inicial 30 igual.
- Super: 3DS 22–25 por lutador, Mobile totais na mesma
  faixa, SDM +35% exato nas irmãs; R36S SDM é total medido
  histórico +34..37% (1.45/1.49), declarado.
- Especial/direcional divergem entre versões em vários
  kits (ex.: Batuta projétil 14/20 Mobile x 18/28 3DS;
  trás com dano pequeno no Mobile, recuo no 3DS): desenho/
  economia própria de cada árvore, sem prova de defeito
  isolado — igualar é decisão maior, não desta rodada.
- Chip equivalente nas três (1 / dano>4?1:0 / dmg/10 em
  escala x10), defesa perfeita zera.

## Evidência (host, não é aparelho)

- `testar_auditoria_vida_dano.py` (nesta pasta): antes
  **FALHAS 2** (snapshot sem vidaMaxPropria); depois
  **TUDO OK** (23 checagens, exit 0).
- Backup pré-correção nesta pasta:
  `MainActivity-antes-0.362.0.kt.bak`.
- 3DS `tools/check_syntax.sh`: OK (exit 0). R36S sem
  alteração de código nesta frente (referência).
- Mobile sem Java/Gradle local: compilação só no CI
  futuro, quando o Guigo mandar subir.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
