# Auditoria menus/sons/música — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: movimentação, golpes fluidos, intro,
história/ending/intro de todos, menus sons música e o
restante até 100%. **Está em 67%, faltam 33%**, gate
fechado, Jhonatan fora. Espaços só nos 100%.

## Defeito provado e corrigido nas três

A música por tela divergia entre as versões (teste da
frente antes: 6 falhas). Tabela canônica agora igual:

- splash em silêncio (3DS tocava o tema do menu);
- intro/história: tema do show/Praça (3DS tocava menu,
  R36S tocava Usina; Mobile já era Praça desde 2026-12-22);
- luta/attract/VS/replay: tema do palco (já igual);
- opções vindas da pausa: tema do palco (Mobile/3DS já;
  R36S não tem opções da pausa, a pausa mantém o palco
  em intensidade baixa);
- cutscene/ending final: cena0 Usina, cena1-2 Praça
  (show da turma), cena3/logo menu (Mobile tocava menu
  nas cenas da praça, 3DS tocava menu em tudo, R36S
  tinha a intensidade invertida: cena0 baixa, resto forte);
- menu/seleção/formato/dificuldade/opções/créditos/
  fichas/pontos/biblioteca: tema de menu (já igual).

Só seleção de tema/intensidade: ticks, hitbox, dano,
save e composições intactos. Sons originais de sempre.

## Auditado limpo

- Sem sobrepor duas músicas: Mobile para a anterior e
  guarda geração, 3DS limpa o canal ao trocar, R36S tem
  sequenciador único no callback.
- Sons de menu mover/confirmar/voltar/erro nas três;
  confirmar lutador no timbre dele no Mobile.
- Opções Som/Música (Efeitos no R36S) ligam/desligam na
  hora e persistem; volume é liga/desliga nas três.
- Narrador emoção 3 entediado / 5 entusiasmo / 7+
  empolgado no volume nas três. **Falta voz gravada
  humana: segue TTS pt-BR embutida, declarado.**

## Versões locais

Mobile **0.392.0/code455**, 3DS **0.367.0**, R36S
**2.255.0** (155 pinos). READMEs das três atualizados.
Backups *-antes-* nesta pasta.

## Testes host (não é aparelho)

- `testar_auditoria_menus_sons_musica.py`: antes 6
  falhas, depois **23/23 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK (warnings antigos).
- R36S `make teste`: **TESTE HEADLESS: OK**.
- Mobile captura real Robolectric: **BUILD SUCCESSFUL**
  (menu e luta, conferidas visualmente).

Capturas reais host em
`mobile/capturas-reais/auditoria-menus-sons-musica-2026-12-27/`:
menu 0.392 e Darkness × Batuta na Usina (PRIMEIRO GOLPE).

## Próximo

Seguir a fila até o gate: quadros novos de verdade por
golpe, vereditos, voz gravada, aparelho real e zerar
conferindo. Subida em bloco só quando o Guigo mandar.
