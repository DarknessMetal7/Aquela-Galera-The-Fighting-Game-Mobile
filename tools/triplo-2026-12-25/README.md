# Triplo 2026-12-25 integrado no Mobile — 0.250.0 LOCAL (sem subir, não pronto)

Integração das poses triplo geradas em `opcoes/*-triplo-2026-12-25`
dos 11 lutadores (Darkness, Batuta, Nuscas, Alex, Piu, Mushi, Sombra,
Rafael, Gil, Jão, PV; Jhonatan fora, sem foto boa) no Mobile.
**Não subiu, não é pronto**: falta CI verde, aparelho e o Guigo ver
lado a lado/aprovar. 3DS/R36S não mudam nesta rodada.

## O que foi feito

- **Recorte chroma** (`aplicar_triplo.py`): fundo amostrado dos cantos
  de cada folha (magenta; verde no Sombra/Darkness), rampa de alpha,
  despill; separação por componentes conectados (componente que funde
  vizinhas é dividido pelo centro mais perto). Darkness usa as poses
  já recortadas por BFS geodésico da pasta dele, com o fragmento do
  arco X vizinho apagado da `t_garra_baixa`.
- **Escala proporção Darkness**: escala uniforme por folha com pose em
  pé de referência (andar_passagem→430, defender_impacto→405,
  soco/palma/garra_prep→425, apanhar_leve→430; Darkness uniforme
  idle_virada→440). Canvas comum de altura 520, pés na base, em
  `app/src/main/assets/sprites/<pasta>/skin1/t_<pose>.png`
  (24 por lutador, 264 no total). Canvas comum porque o `fatorPose`
  é por nome de pose: `t_*` → 1.1818f (520/440) vale igual pros 11.
- **Clips** (`remapear_clips.py`, trocas em `trocas-clips.json`):
  cada pose nova substitui UM slot blend derivado (`*_b_*33/67`) do
  clip semântico dela, mantendo ticks/dx/dy/esc/rot/smear/ghost/
  hurt/hit do slot (precedente 0.248.0). Slot com `hit=` nunca troca.
  Frame data, caixas, dano, save/replay/PvP intactos (teste confere
  ticks/quadros/hit de todos os clips contra o backup).
  Ressalvas de slot: Darkness `t_chute_joelho` entrou no clip de
  correr e `t_chute_aereo` no de pular (ele não tem clip de chute);
  Sombra `t_garra_*`/`t_chute_*` entraram nos clips dele
  (MAX/ENTRADA/TAUNT/AGACHAR/PULAR/REC_AEREA/CORRER), porque ele
  copia os golpes dos outros e não tem clip de golpe próprio.
- **Card Darkness**: `sprites/guigo/skin1/card_frente.png` (900×1200,
  frente composta de `opcoes/darkness-triplo-2026-12-25/`) ligado em
  `desenharIlustracaoCard` quando liberado (galeria + ficha);
  bloqueado segue silhueta idle, sem spoiler. Verso não muda.
- **Preload**: `POSES_PRELOAD_TRIPLO` (62 nomes t_* + card_frente)
  somada às listas de todas as pastas.
- **Versão**: Mobile 0.249.0/code 312 → **0.250.0/code 313**
  (`app/build.gradle.kts` + `VERSAO_JOGO` no MainActivity).

## Arquivos

- Assets novos: 264 `t_*.png` + 1 `card_frente.png` (265 PNGs).
- Código: `app/src/main/java/.../MainActivity.kt` (264 tokens de
  clip, `fatorPoseTriplo20261225`, preload, card, versão),
  `app/build.gradle.kts`, `.github/workflows/build.yml`
  (0.250.0/313, 50 partes, 5452 sprites).
- Zips de subida: t_*/card acrescentados às últimas partes
  (`empacotar_zips.py`); partes novas `sprites-guigo-parte7.zip` e
  `sprites-sombra-parte7.zip`. Total 50 partes / 5452 sprites
  (era 48 / 5187).
- Ferramentas: `tools/triplo-2026-12-25/{aplicar_triplo,
  remapear_clips,empacotar_zips,testar_triplo}.py`,
  `manifesto-assets.json`, `trocas-clips.json`, backups
  `MainActivity-antes-0.250.kt.bak`, `build.yml.antes-0.250.bak`.
- Conferência visual: `capturas-reais/triplo-2026-12-25/
  contato-<lutador>-t-aplicadas.png` (11 contatos das aplicadas,
  não são captura do jogo) + captura real do jogo na mesma pasta.

## Testes host

- `python3 tools/triplo-2026-12-25/testar_triplo.py` — 0 falhas:
  24/24 t_* por lutador nos clips do dono, canvas 520/pés na base/
  sem chroma puro residual, card 900×1200 ligado, fatorPose/preload/
  versão, ticks/quadros/hit intactos vs backup, t_*+card nos zips.
- Captura real via `tools/captura-real/capturar.sh` (Robolectric,
  Skia nativo, MainActivity real): ver arquivo na pasta de capturas.
  Não é aparelho: desempenho/toque/áudio só o celular prova.

## Manifesto de subida (preparado, NÃO executado)

Subir pro repo Mobile (Aquela-Galera-The-Fighting-Game-Mobile),
nesta ordem, quando o Guigo mandar:

1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt`
2. `app/build.gradle.kts` (0.250.0/313)
3. `.github/workflows/build.yml` (50 partes / 5452 sprites)
4. Zips alterados/novos em `tools/`:
   `sprites-alex-parte6.zip`, `sprites-gil-parte2.zip`,
   `sprites-guigo-parte7.zip` (novo), `sprites-joao-parte2.zip`,
   `sprites-mushi-parte5.zip`, `sprites-nuscas-parte5.zip`,
   `sprites-piu-parte5.zip`, `sprites-pv-parte2.zip`,
   `sprites-rafael-parte2.zip`, `sprites-rodolpho-parte5.zip`,
   `sprites-sombra-parte7.zip` (novo)
   (os PNGs soltos em `app/src/main/assets/sprites/` não sobem;
   o workflow extrai dos zips. Cenários/logo/narrador como já estão.)
5. `README.md` (entrada 0.250.0) e, se quiser registro,
   `tools/triplo-2026-12-25/` (scripts + manifestos, sem os .bak
   grandes) e `capturas-reais/triplo-2026-12-25/`.

Depois de subir: esperar CI verde (APK debug), baixar e só então
chamar o Guigo pra testar no celular (desinstalar antigo/instalar
novo). Verde não é pronto nem igual ao vídeo: as poses são folhas
geradas a partir das referências aprovadas, não desenho à mão
literal, e a aprovação visual é dele.
