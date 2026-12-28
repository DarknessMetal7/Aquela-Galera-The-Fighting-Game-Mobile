# Auditoria créditos/direitos/versão — 2026-12-27 (local, sem subir, sem CI)

Pedido do Guigo: consertar problemas/erros/bugs e continuar fazendo o
que falta. Sistema: créditos/direitos/versão exibida nas três versões
(nome do Guigo, turma toda, versão bate com o build, sem nome antigo,
sem corte). **Está em 66%, faltam 34%**, gate fechado, Jhonatan fora.

## Defeito provado e corrigido (três versões)

- A tela de Créditos só dizia "By DarknessMetal7": sem o nome do dono
  e sem direitos reservados, embora `DIREITOS-RESERVADOS.txt` já
  existisse nas três árvores com "Copyright (c) 2026 Guilherme
  Ferreira (Guigo / DarknessMetal7)". No R36S faltava também o
  Jonathan Coutinho (aguardando foto), que Mobile/3DS já nomeavam.
- Correção igual nas três: "By DarknessMetal7 · Guilherme Ferreira
  (Guigo)" (R36S mantém BY em caixa alta) + linha "2026 Guilherme
  Ferreira (Guigo) · Todos os direitos reservados"; R36S ganha a
  linha do Jonathan aguardando foto. Linhas reajustadas sem corte
  (larguras conferidas; captura real do Mobile legível inteira).
- Versões: **Mobile 0.381.0/code444 → 0.382.0/code445**,
  **3DS 0.361.0 → 0.362.0**, **R36S 2.248.0 → 2.249.0**
  (pinos internos do R36S atualizados). READMEs das três atualizados.

## Auditado limpo

- Turma toda nomeada nos créditos das três: Darkness, Batuta,
  Nuscas, Piu, Mushi, Alex, Jão, Rafael, Gil, PV, Jonathan
  (aguardando foto) e Sombra.
- Sem nome antigo exibido: "Real Fighters" 0 nas três; "Guigo
  Fighters" só num comentário histórico do Mobile (não exibido);
  app_name/port.json = "Aquela Galera - The Fighting Game".
- Versão exibida bate com o build: Mobile VERSAO_JOGO = versionName
  (menu mostra "versão 0.382.0" na captura), 3DS VERSAO_JOGO no
  menu/título, R36S VERSAO no menu.

## Evidência (host, não é aparelho)

- `testar_auditoria_creditos.py`: antes **FALHAS 10** (nome/direitos
  nas três, Jonathan no R36S, versões); depois **52/52 OK, FALHAS 0**.
- 3DS `tools/check_syntax.sh`: OK. R36S `make teste` headless:
  **TESTE HEADLESS: OK**.
- Capturas reais host (Robolectric, BUILD SUCCESSFUL) em
  `mobile/capturas-reais/auditoria-creditos-direitos-versao-2026-12-27/`:
  créditos 0.382 (turma toda + dono + direitos, sem corte) e menu
  0.382 (versão exibida). Ramo novo `-Dcaptura.creditos=1` no
  CapturaRealTest/capturar.sh. Observação fora do sistema: no menu
  a descrição da Sobrevivência sobrepõe o título do item.

## Próximo sistema

A definir na fila de auditorias (candidata: sobreposição de texto no
menu do Mobile). Aparelho real e subida em bloco só quando o Guigo
mandar.
