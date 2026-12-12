# Roteiro de repositórios — Guigo Fighters (atualizado 2026-12-12)

> Nome mudou de Smash Fighter para **Guigo Fighters**. Dois repositórios.
> Só substituir no repositório o que o Guigo confirmar. Nunca fotos pessoais.

## 1. Guigo Fighters 3DS
- Renomear o repositório existente `DarknessMetal7/Smash-Fighter` → `DarknessMetal7/Guigo-Fighters-3DS` (Settings → Rename; o GitHub redireciona o endereço antigo).
- Atualizar descrição: jogo de luta 2D original para Nintendo 3DS.
- Sobe nele: `README.md` (novo), `docs/conceito.md` (novo), `docs/roteiro-repositorio.md` (este), `3ds/README.md`, `mugen/` (base compartilhada), `opcoes/` (pranchas e GIFs aprovados), `assets/` (banner/ícone provisórios). Código do homebrew e workflow quando o protótipo começar (workflow por último).

## 2. Guigo Fighters Mobile
- Criar repositório público `DarknessMetal7/Guigo-Fighters-Mobile`.
- Descrição: jogo de luta 2D para celular (APK, botões virtuais), base MUGEN/Ikemen GO.
- Sobe nele: `README.md` (adaptado Mobile), `mobile/README.md`, `mugen/` (chars/stages/data), `docs/conceito.md`, `opcoes/` aprovadas, `assets/`. Empacotamento Android quando a base estiver jogável.

## Ordem sugerida de upload (uma pasta por submissão)
1. Renomear Smash-Fighter → Guigo-Fighters-3DS.
2. No 3DS: `docs/` → `mugen/` → `3ds/` → `opcoes/` (GIFs novos) → `README.md`.
3. Criar Guigo-Fighters-Mobile e subir: `docs/` → `mugen/` → `mobile/` → `opcoes/` → `assets/` → `README.md`.
4. Conferir os dois pela API/página antes de mandar os links para ele.
