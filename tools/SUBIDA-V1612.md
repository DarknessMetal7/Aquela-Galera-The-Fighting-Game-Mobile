# Subida em bloco — Aquela Galera - The Fighting Game Mobile 0.161.2 (code 222)

Preparado em 2026-12-20 (tonto com 3a pose distinta:
`hit5` religado nos subquadros 12-17 dos 8 clips de
tonto). **Nada subido ainda** (Regras: editar tudo,
subir em bloco, workflow por ultimo; link pro Guigo so
depois de CI verde + teste em aparelho + Darkness zerar
inicio/meio/fim + aprovacao no padrao do video). Ainda
**nao** e a vez do Guigo testar; sem declarar 100% nem
igual ao video. Progresso dito a ele segue uns 92%,
faltam uns 8%.

Repositorio de destino: `DarknessMetal7/Aquela-Galera-The-Fighting-Game-Mobile`

Diferenca pra 0.161.1 (CI verde run #163, artefato
59,2 MB): so os 4 arquivos abaixo. `MainActivity.kt`:
48 subquadros de tonto (8 clips x indices 12-17) com a
pose `hit5` ja existente/aprovada no lugar de
`tonto`/`tonto2` -- so o nome da pose muda, ticks/dx/
dy/escX/escY/rot/smear/ghost/hurt identicos, sem
hitbox, dano/caixas/timing intocados; cabecalho
0.161.2 e VERSAO_JOGO 0.161.2. Poses distintas no
tonto: 2 -> 3 por lutador (generico + sete). Sem PNG
novo: sprites/zips/cenarios/logo/icones identicos aos
da SUBIDA-V1611 (hit5 conferido byte a byte contra os
7 zips no teste novo). Folhas aprovadas Darkness D,
Batuta D, Nuscas D, Alex D, Piu C cordao reto, Mushi
E, Sombra D; uma skin, proporcao do Darkness, sem
raposa, Darkness so garras e penultimo, Praca da
Roldao, narrador "Combinacao de N golpes!", super 70,
Sombra apos zerar (3 slots/autosave/Carregar jogo
salvo sem relock). Teste local novo
`tools/testar_tonto_v1612.py` (nao sobe, ver "Nao
subir").

Honestidade: pose religada de asset existente,
intermediarios seguem derivados por codigo -- nao e
desenho a mao quadro a quadro padrao KOF 2002. As
transicoes na mesma pose sobem de proposito no tonto
(0/36 -> 5/36 por clip: o hit5 segura 6 ticks no pico
do balanco em vez de alternar tonto/tonto2 a cada
tick); o ganho e pose distinta, nao a metrica antiga.

Testes locais rodados em 2026-12-20:
`testar_tonto_v1612.py` 28/28;
`testar_auditoria_v1611.py` 11/13 (falha so nos pinos
de versao/README da 0.161.1);
`testar_zeradas_v161.py` 32/33 (falha so no pino de
versao 0.161.0; 433 clips/6630 subquadros, poses
existem nos sprites);
`testar_quadro_a_quadro_v161.py` 39/45 (pinos de
versao/README/guia antigos + contagens que esta leva
muda de proposito: 178 -> 226 religados contra o
backup da 0.160.0, tonto nao segue mais com 2 poses).
Sem Java/Kotlin local: APK nao compilado aqui, sem
teste em aparelho.

## Ordem exata de upload (mesmo caminho no repo, so alterados)

1. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` (2689786 bytes, sha256 d16c96c3014d925c6ab039b0843534df118140bf724514cc71c5b78e1ba69b00)
2. `app/build.gradle.kts` (824 bytes, sha256 c0f65d04d775ce3f4af47d6544578de7ede39d437cbae17045d9dc1e7a229342)
3. `README.md` (483346 bytes, sha256 6f6bfb5d8ac8abb9e404fe1b9a875bf34ed2a8a4f8c73c14d374bd765a0c5302)
4. `.github/workflows/build.yml` (1986 bytes, sha256 77f4a798f69b84d462c571058c97275d932219cb68418100e18c27d17fd953ef) **POR ULTIMO** (dispara o CI)

Total: 4 arquivos, 3175942 bytes.

## Nao subir

- `renders/` (regra das 3 imagens a cada 3 horas)
- `tools/` inteiro (backups `*antes-v1612-tonto*`,
  teste `testar_tonto_v1612.py`, esta SUBIDA) -- os 7
  zips de sprites nao mudaram, ja estao no repo
- `app/src/main/assets/sprites/` solto (455 PNGs ja
  vao nos zips, nenhum PNG alterado)
- Fotos privadas: nenhuma no pacote

## CI esperado

Push na main (ou workflow_dispatch) -> JDK 17 + Gradle
8.9 -> extrai 455 sprites -> `gradle assembleDebug` ->
artefato `Aquela-Galera-Mobile-debug.apk`. Workflow
sobe **por ultimo** pra nao disparar CI com pacote
incompleto.
