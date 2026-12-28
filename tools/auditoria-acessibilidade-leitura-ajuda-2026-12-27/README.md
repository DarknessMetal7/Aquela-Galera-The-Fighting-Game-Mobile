# Auditoria acessibilidade leitura/ajuda — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar
fazendo o que falta. Sistema: acessibilidade de leitura/ajuda
nas três versões (ajuda completa, opções explicadas, sem
depender só de cor/som). **Está em 66%, faltam 34%**, gate
fechado, Jhonatan fora.

## Defeitos provados e corrigidos

- **Mobile TalkBack genérico nas OPÇÕES.** O foco falado era
  só "foco numa opção" / "foco em acessibilidade", sem nome
  nem valor — quem usa leitura de tela não sabia onde estava
  nem o ajuste atual. Agora `linhasOpcoes()` é fonte única
  do desenho, do rodapé e do TalkBack: anuncia nome + valor
  + explicação da opção focada (todas as 5 páginas, slots
  inclusos) e o rodapé mostra a explicação da focada, igual
  à ajuda da selecionada que o 3DS já tinha.
- **Mobile subtítulo das OPÇÕES atrás do painel.** O
  subtítulo longo do cabeçalho ficava cortado atrás do 1º
  painel (captura real 0.385 antes). Agora subtítulo curto
  no topo, entre título e logo, legível inteiro.
- **R36S rodapé genérico.** OPÇÕES/ACESSIBILIDADE não
  explicavam o item selecionado. Agora `AJUDA_OPCOES[10]` e
  `AJUDA_ACESS[6]` explicam a selecionada no rodapé, igual
  3DS/Mobile. Pinos internos de versão atualizados.

## Auditado limpo

- 3DS já explicava a selecionada nas 3 páginas (ajuda 8/10/5).
- Sem depender só de cor/som: indicadores por forma
  (▲ J1 / ■ J2 + % de vida) nas três, botões com rótulo
  SOCO/CHUTE/ESPECIAL/TAUNT, anúncios em texto, timer em
  número, TalkBack anuncia tela/foco/vida em %/anúncio.
- Ajuda COMANDOS cita a página de acessibilidade (Mobile).

## Testes (host, não é aparelho)

`testar_auditoria_acessibilidade_leitura_ajuda.py`: antes
FALHAS 24 (+2 do subtítulo), depois **FALHAS 0 de 34**.
3DS `tools/check_syntax.sh` OK; R36S `make teste` headless
**TESTE HEADLESS: OK**; Mobile captura real Robolectric
BUILD SUCCESSFUL (ramo novo `-Dcaptura.opcoes=1`).

## Capturas reais host conferidas

`mobile/capturas-reais/auditoria-acessibilidade-leitura-ajuda-2026-12-27/`:
OPÇÕES geral 0.385 (subtítulo inteiro no topo) e página
ACESSIBILIDADE com foco em Indicadores por forma e rodapé
"triângulo J1 e quadrado J2 na barra, sem depender de cor".

## Versões locais

Mobile **0.385.0/code448**, 3DS **0.365.0** (intocado, já
explicava), R36S **2.252.0**. READMEs Mobile/R36S
atualizados; backups nesta pasta. Próximo sistema: seguir
a fila de auditorias um por vez. Aparelho real (TalkBack de
verdade) e subida em bloco só quando o Guigo mandar.
