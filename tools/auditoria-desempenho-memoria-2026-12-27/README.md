# Auditoria desempenho/memória — 2026-12-27 (host, não é aparelho)

Está em 65%, faltam 35%, gate fechado, Jhonatan fora. Local, sem subir, sem CI.

## Defeito provado e corrigido (Mobile 0.353.0 → 0.354.0/code417)
As listas de preload `POSES_PRELOAD_TRIPLO7/8/9/10_BATUTA`
(96 poses `bt7_*`..`bt10_*`) estavam ligadas à pasta **guigo**
(Darkness), onde nenhum desses arquivos existe, e faltavam na
pasta **rodolpho**. Medido em host (script desta pasta, antes:
10 falhas; depois: FALHAS 0):
- luta com Darkness: 96 tentativas de abrir asset inexistente
  no preload (cada 1ª falha ainda escrevia no log);
- luta com Batuta: as 96 poses mais novas nunca pré-carregavam
  — decodificavam na thread de desenho no meio da luta
  (engasgo na 1ª vez de cada pose).
Correção: listas movidas pra `rodolpho` + preload filtrado por
`assets.list("sprites/<pasta>/skin1")`, o que também pula as
38 poses genéricas `t_*` de outro lutador que cada pasta não
tem (antes: 38 aberturas falhas + logs por lutador/luta).
Jogabilidade/ticks/hitboxes intactos. Sem java/gradle neste
host: compilação Kotlin não provada aqui, só sintaxe conferida
e teste da frente verde — CI/aparelho provam o resto.

## Medido e limpo dentro do mensurável em host
- **Mobile:** cache de sprites LRU com teto adaptativo
  28–48 MiB (low-RAM 28), preload intercalado parando em 92%
  do teto, evict sem recycle, `liberarMemoria` (trim) apara
  metade + áudio/cenários, `encerrarRecursos` solta tudo.
  Assets 792 MB (7.705 arquivos; sprites 790 MB) — APK grande
  é fato conhecido, não defeito novo; `jonathan/` (12 MB)
  segue no pacote embora fora do jogável (def preservado).
- **3DS 0.338.0:** gfx.zip 2.577 entradas/31,3 MB descomprimido;
  todo atlas extra carregado tem `C2D_SpriteSheetFree` simétrico
  em `liberarLutador` (extraSombra/2 e cardSheet liberados nas
  próprias funções) — sem vazamento ao trocar de lutador no
  código. Heap/fragmentação do linear no Old: só aparelho prova.
  `check_syntax.sh` OK.
- **R36S 2.231.0:** cache LRU TEX_MAX 450 texturas com destroy
  na vítima, cache negativo (pose faltante não reabre por
  quadro), PNG com teto 2 MB/1024px antes de decodificar,
  buffer de leitura reutilizável. Pior caso teórico das 450
  maiores: ~353 MB RGBA (média real 498 KB/textura) num
  aparelho de 1 GB — teto em contagem, não em bytes; risco
  declarado, sem prova de estouro em host. `make teste` headless OK (TESTE HEADLESS: OK).

## Falta / só aparelho prova
Fluidez real 60 fps, heap do Old 3DS com atlas extra, tempo de
carga no Redmi/R36S, APK instalado. Próximo sistema sugerido:
tempo de carga/troca de tela medido no aparelho quando ele mandar.
