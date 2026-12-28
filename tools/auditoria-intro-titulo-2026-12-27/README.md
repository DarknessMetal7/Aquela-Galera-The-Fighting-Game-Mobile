# Auditoria intro/título — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: intro/título nas três versões (personagens
presentes sem Jhonatan, falas/ordem, título visível, pula sem travar).
**Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (Mobile desenhado + 3DS)

- Os balões da intro (Darkness "Alex, calma!", Batuta "Eita!",
  Nuscas "Carregando...", Piu "Qua?!", um por vez depois do soco)
  seguiam a câmera subindo pro céu/lua. Com passo 0,62s e duração
  0,58s, o último (Piu) terminava em 5,99s: no **3DS a fala cortava
  embaixo** (texto em y=555 numa tela virtual de 540, caixa até 560,
  personagem já fora) e no **Mobile** sobravam 2px do personagem.
  No R36S os balões já acabam antes da câmera subir — sem defeito.
- Correção igual nas duas: passo **0,52s**, duração **0,48s**
  (ordem/falas intactas, um por vez sem sobrepor). Fim do Piu em
  5,59s: Mobile balão y=425/caixa até 433, 3DS y=490/caixa até
  508/fala em 503, personagem visível nas duas.
- Versões: **Mobile 0.380.0/code443 → 0.381.0/code444**,
  **3DS 0.360.0 → 0.361.0**, R36S 2.248.0 intocado.
  READMEs do Mobile/3DS atualizados.

## Auditado limpo (sem defeito provado)

- Presença: 10 amigos no show nas três (frente Darkness/Batuta/
  Nuscas/Piu + Alex agride o Mushi; fundo Jão/Rafael/Gil/PV),
  **Jhonatan fora** em todas; 3DS ainda mostra a faixa de retratos
  dos 11 (com Sombra por último) no fim da intro. Poses da intro
  existem pros 10 no Mobile (idle/taunt/vitória/hit/bloquear/andar/
  soco conferidos nas pastas).
- MP4 do Mobile: arquivo em `res/raw` idêntico ao 480p regerado
  sem Jhonatan (md5 igual), 15s 854x480, quadros conferidos
  (show lotado com plaquinha de nome dos 10, POW/balões, câmera
  sobe, título na lua no centro, TOQUE NA TELA OU APERTE START,
  nada escrito no canto). **Reprodução no Redmi segue pendente —
  host não é aparelho.**
- Título visível nas três (logo grande no centro sobre a lua,
  By DarknessMetal7, placa TOQUE OU APERTE START piscando/firme
  fora do Normal), nada escrito no canto da intro.
- Pular sem travar: Mobile vídeo por toque (carência 350ms)/
  START/Enter/espaço/A/B/voltar, vigia de 4s cai na intro
  desenhada, desenhada pula com toque >0,25s e anda sozinha em
  10,6s; 3DS qualquer botão pula splash/intro (636f) pro título;
  R36S A avança pro título/B pula pro menu, título em 575f e
  attract ocioso depois. Aperto do R36S é limpo após o 1º passo
  (sem pular intro+título de uma vez).

## Evidência (host, não é aparelho)

- `testar_auditoria_intro_titulo.py` (nesta pasta): antes da
  correção FALHAS 2 (balão do Piu cortado/fora no 3DS); depois
  **20/20 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK (exit 0, warnings antigos).
  R36S `make teste` headless: **TESTE HEADLESS: OK** (exit 0).
- Capturas reais host conferidas em
  `mobile/capturas-reais/auditoria-intro-titulo-2026-12-27/`:
  intro desenhada show lotado (10 presentes), quadro do MP4 aos
  13s (título na lua + placa) e título do R36S quadro 599.
  São capturas/quadros reais anteriores desta mesma intro (o
  conserto foi só o tempo dos balões); reprodução do MP4 no
  Redmi continua pendente.

## Próximo sistema

A definir na fila de auditorias, rodada própria sem pressa.
Aparelho real e subida em bloco só quando o Guigo mandar.
