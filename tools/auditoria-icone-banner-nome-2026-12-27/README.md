# Auditoria ícone/banner/nome do app — 2026-12-27

Local, sem subir, sem CI. Está em 66%, faltam 34%, gate fechado, Jhonatan fora.
Versões: Mobile 0.384.0/code447 (intocado), 3DS **0.365.0**, R36S 2.251.0 (intocado).

## Defeito provado e corrigido (3DS)

Os arquivos entregues do 3DS ainda saíam com o nome antigo que o Guigo
mandou esquecer: `RealFighters3DS.cia` (makerom no workflow) e
`RealFighters3DS.3dsx`/`.smdh` (TARGET do Makefile). Teste da auditoria
antes: FALHAS 2, só nessas duas checagens.

Correção: `TARGET := AquelaGalera3DS` no `3ds/Makefile` e
`makerom -o AquelaGalera3DS.cia` no workflow; comentário do SMDH
atualizado; versão 3DS 0.364.0 → 0.365.0 (`VERSAO_JOGO` + README).
Nada de gameplay, save, UniqueId/ProductCode ou logo/ícone mexido —
identificadores internos de compatibilidade (applicationId do Mobile,
UniqueId/ProductCode e nome do `.rsf` no 3DS) ficam, não são nome visível.

## Conferido limpo (evidência no teste, 27 checagens)

- Mobile: `ic_launcher` + `ic_launcher_round` nas 5 densidades
  (48/72/96/144/192), manifest icon/roundIcon/label,
  `app_name` = "Aquela Galera - The Fighting Game", APK entregue
  `Aquela-Galera-Mobile-debug.apk` sem nome antigo.
- 3DS: `icon.png` 48×48, `banner.png` 256×128 (logo aprovada +
  "By DarknessMetal7", conferido visualmente), `banner.wav` stereo
  44100 Hz 16-bit 2,80 s, APP_TITLE/APP_AUTHOR, Title do RSF e
  makesmdh curto/longo oficiais.
- R36S: launcher `Aquela Galera.sh`, `port.json` title oficial e
  items certos, `gamedata/logo.png` 960×373 byte a byte igual à do Mobile.

## Testes (host, não é aparelho)

- `testar_auditoria_icone_banner_nome.py`: antes FALHAS 2 → depois FALHAS 0.
- 3DS `tools/check_syntax.sh`: OK (avisos pré-existentes de stubs).
- Workflows das três árvores: YAML válido.

Registro de Atividades e banner/ícone no menu HOME do 3DS, ícone no
launcher do Redmi e capa no menu de ports do R36S só aparelho real prova.

Próximo sistema sugerido: acessibilidade/TalkBack e textos de ajuda.
