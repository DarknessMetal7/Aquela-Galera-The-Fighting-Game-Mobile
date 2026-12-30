# Gate Mobile Method too large — 2026-12-29

Local, sem subir, sem CI. Não é aparelho, não é pronto final.

## Defeito
Comprovação host anterior falhava em `:app:compileDebugKotlin`:
`MethodTooLargeException: JogoView.<init> (Landroid/content/Context;)V`
(log em `tools/captura-real/.cache/gradle-comprovacao.log`).

Causa: 322 listas `POSES_PRELOAD*` inline como inicializadores de
propriedade da `JogoView`, somando 9.106 nomes de pose dentro do
construtor. Os 779 clips `CLIP_*` já eram `by lazy` no topo do arquivo.

## Correção (Mobile 0.605.0 -> 0.606.0/code669)
- As 322 declarações `POSES_PRELOAD*` viraram `by lazy { listOf/mapOf(...) }`.
- Conteúdo idêntico: 9.106 strings, mesma ordem, sha256
  `9735d577e7c3d906eaa0c2710fe61bc4ff2fc52466d35403952177ff832a3581`
  antes e depois. Diff contra `MainActivity-antes.kt.bak`: 678 linhas,
  todas `by lazy` ou fechamento `}` (+ bump de versão/comentário).
- Gameplay/ticks/hitbox/dano/logo/intro intactos. Nenhuma pose nova.
- Lazy só materializa na primeira leitura (preload), fora do construtor.

## Provas host
- Compilação direta kotlinc 1.9.23 (JDK do cache captura-real,
  `-Xmx2g -Xss32m`, android.jar API35 + stub R só de host em /tmp,
  pois o R.jar em cache era anterior ao drawable da logo):
  **EXIT 0**, 1.177 classes, `JogoView.class` 1,8 MB, sem
  `Method too large`. Log: `/tmp/kotlinc-gate5.log` (efêmero).
- Gradle/Robolectric (`comprovacao.sh`): daemon Gradle morre ao
  fork nesta célula (`Could not receive a message from the daemon`,
  3 tentativas, inclusive com `-Xss32m`), antes de compilar.
  Comprovação Arcade e abertura real logo->intro no Robolectric
  seguem pendentes desse ambiente/CI, não do código.
- Abertura logo->intro conferida estaticamente: `mostrarLogoDesenvolvedora`
  (FIT_CENTER, 2,4 s, toque pula, handler removido, falha cai pra
  intro) chama `iniciarIntroVideo`; drawable
  `res/drawable-nodpi/logo_team_darkness_metal.webp` presente.
- Irmãs (defeito é só do construtor Kotlin; C não tem limite de
  método): 3DS `tools/check_syntax.sh` EXIT 0; R36S `make teste`
  EXIT 0, `TESTE HEADLESS: OK`. Nenhuma mudança nelas nesta frente.

## Próximo religamento
Com o construtor leve, religar poses estacionadas/quarentenadas da
auditoria por estado (sem gerar poses novas até fechar o inventário),
depois comprovação Arcade 3x + logo->intro no host/CI e aparelho.
