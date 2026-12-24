# Subida em bloco — Aquela Galera - The Fighting Game Mobile 0.157.0 (code 216)

Preparado em 2026-12-20. **Nada subido ainda** (Regras: editar tudo,
subir em bloco, workflow por último; link pro Guigo só depois de CI
verde + teste nosso início/meio/fim + aprovação padrão do vídeo).

## Ordem exata de upload (mesmo caminho no repo)

1. `tools/sprites-guigo.zip` (10,9 MB, 65 PNGs)
2. `tools/sprites-rodolpho.zip` (6,9 MB, 65 PNGs)
3. `tools/sprites-nuscas.zip` (7,9 MB, 65 PNGs)
4. `tools/sprites-alex.zip` (8,5 MB, 65 PNGs)
5. `tools/sprites-piu.zip` (7,4 MB, 65 PNGs)
6. `tools/sprites-mushi.zip` (7,6 MB, 65 PNGs)
7. `tools/sprites-sombra.zip` (10,4 MB, 65 PNGs)
8. `app/src/main/assets/cenarios/bar.png`
9. `app/src/main/assets/cenarios/terror.png`
10. `app/src/main/assets/cenarios/treino.png`
11. `app/src/main/assets/logo.png`
12. `app/src/main/res/mipmap-mdpi/ic_launcher.png` + `ic_launcher_round.png`
13. `app/src/main/res/mipmap-hdpi/ic_launcher.png` + `ic_launcher_round.png`
14. `app/src/main/res/mipmap-xhdpi/ic_launcher.png` + `ic_launcher_round.png`
15. `app/src/main/res/mipmap-xxhdpi/ic_launcher.png` + `ic_launcher_round.png`
16. `app/src/main/res/mipmap-xxxhdpi/ic_launcher.png` + `ic_launcher_round.png`
17. `app/src/main/res/values/strings.xml`
18. `app/src/main/res/values/themes.xml`
19. `app/src/main/AndroidManifest.xml`
20. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` (2,7 MB)
21. `app/build.gradle.kts` (versionCode 216, versionName 0.157.0)
22. `README.md` (0,5 MB)
23. **POR ÚLTIMO:** `.github/workflows/build.yml` (extrai os 7 zips, espera
    455 sprites, confere cenários/logo, artefato `Aquela-Galera-Mobile-debug`)

## Não subir

- `renders/` (regra das 3 imagens; renders-espelho 575–577 guardados)
- `tools/` inteiro (backups/testes/folhas) — só os 7 zips de sprites acima
- `app/src/main/assets/sprites/` solto (455 PNGs já vão nos zips)
- Fotos privadas: nenhuma no pacote (só sprites desenhados, cenários, logo, ícones)

## CI esperado

Push na main (ou workflow_dispatch) → JDK 17 + Gradle 8.9 → extrai 455 sprites
→ `gradle assembleDebug` → artefato `Aquela-Galera-Mobile-debug.apk`.
Sem Java/Kotlin/Android SDK local: APK **não** compilado aqui, sem teste em aparelho.
