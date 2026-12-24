# Subida em bloco — Aquela Galera The Fighting Game Mobile 0.151.0 (code 210)

Preparado em 2026-12-19/20. Repositório: `DarknessMetal7/Guigo-Fighters-Mobile`
(main em 91838b2, ainda na 0.28.1/code 77). **Nada subido ainda.**
Workflow por último, como manda a Regra. Não mandar link pro Guigo testar
antes do CI verde + teste nosso (início/meio/fim) + aprovação padrão vídeo.

## Ordem exata de upload (mesmo caminho no repo)

1. `tools/sprites-guigo.zip` (9,3 MB, 65 PNGs)
2. `tools/sprites-rodolpho.zip` (6,1 MB, 65 PNGs)
3. `tools/sprites-nuscas.zip` (7,0 MB, 65 PNGs)
4. `tools/sprites-alex.zip` (7,4 MB, 65 PNGs)
5. `tools/sprites-piu.zip` (6,8 MB, 65 PNGs)
6. `tools/sprites-mushi.zip` (7,1 MB, 65 PNGs)
7. `app/src/main/assets/cenarios/bar.png`
8. `app/src/main/assets/cenarios/terror.png`
9. `app/src/main/assets/cenarios/treino.png`
10. `app/src/main/assets/logo.png`
11. `app/src/main/res/mipmap-mdpi/ic_launcher.png` + `ic_launcher_round.png`
12. `app/src/main/res/mipmap-hdpi/ic_launcher.png` + `ic_launcher_round.png`
13. `app/src/main/res/mipmap-xhdpi/ic_launcher.png` + `ic_launcher_round.png`
14. `app/src/main/res/mipmap-xxhdpi/ic_launcher.png` + `ic_launcher_round.png`
15. `app/src/main/res/mipmap-xxxhdpi/ic_launcher.png` + `ic_launcher_round.png`
16. `app/src/main/res/values/strings.xml`
17. `app/src/main/res/values/themes.xml`
18. `app/src/main/AndroidManifest.xml`
19. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` (2,5 MB)
20. `app/build.gradle.kts` (versionCode 210, versionName 0.151.0)
21. `README.md` (462 KB, substitui o README antigo da raiz)
22. Apagar do repo: `tools/sprites.zip` (antigo, 900 PNGs/5 skins, 22,2 MB —
    o workflow novo não usa mais; local virou `tools/sprites-antes-v151-180.zip`)
23. **POR ÚLTIMO:** `.github/workflows/build.yml` (extrai os 6 zips, espera
    390 sprites, confere cenários/logo, artefato `Aquela-Galera-Mobile-debug`)

## Não subir

- `renders/` (567 arquivos, 155 MB — regra das 3 imagens; repo tem 6 antigos)
- `tools/` inteiro (440 arquivos, 288 MB de backups/testes) — só os 6 zips acima
- `app/src/main/assets/sprites/` solto (390 PNGs já vão nos zips)
- Fotos privadas: nenhuma no pacote (só sprites desenhados, cenários, logo, ícones)
- Assets de terceiros: nenhum (imports só android/java/kotlin; sons por código)

## Sem mudança (já iguais no repo, não precisa subir)

`build.gradle.kts`, `settings.gradle.kts`, `gradle.properties`, `.gitignore`
(mesmos tamanhos: 197/337/100/50 bytes).

## Legado no repo (fora do build, decidir depois com o Guigo)

`docs/`, `mobile/README.md`, `mugen/`, `renders/` antigos e descrição do repo
ainda com nome antigo. Não bloqueiam o CI.

## CI esperado

Push na main (ou workflow_dispatch) → JDK 17 + Gradle 8.9 → extrai 390 sprites
→ `gradle assembleDebug` (AGP 8.7.3, Kotlin 2.0.21, compileSdk 35, sem
dependências externas) → artefato `Aquela-Galera-Mobile-debug.apk`.
Sem Java/Kotlin/Android SDK local: APK **não** compilado aqui.
