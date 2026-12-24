# Subida em bloco — Aquela Galera - The Fighting Game Mobile 0.161.0 (code 220)

Preparado em 2026-12-20 (quadro a quadro: intermediarios distintos religados). **Nada subido ainda**
(Regras: editar tudo, subir em bloco, workflow por ultimo; link pro Guigo
so depois de CI verde + teste em aparelho + Darkness zerar inicio/meio/fim
+ aprovacao no padrao do video).

Diferenca pra SUBIDA-V160: so MainActivity.kt (178 subquadros religados em
54 clips, ticks/caixas/dano intactos), app/build.gradle.kts (0.161.0/220),
README.md e workflow (cabecalho). Sprites/cenarios/logo/icones identicos
(nenhum PNG alterado, nenhuma midia nova).

## Ordem exata de upload (mesmo caminho no repo)

1. `tools/sprites-guigo.zip` (10864267 bytes, sha256 4254c3afc4f880f246ba2a5e1b860883db3d94f91e618839b455f283b4e13ee0)
2. `tools/sprites-rodolpho.zip` (7029762 bytes, sha256 ad26ceec55fc5327c3bf6c0fb0581ff98e85077bc50294d2a4731b6823917530)
3. `tools/sprites-nuscas.zip` (7876270 bytes, sha256 df511d556a0118244235e7751b93bdccefd07a5000d1387d10b970774973fbb6)
4. `tools/sprites-alex.zip` (8485137 bytes, sha256 3e2d482f66509e5a735d8934f50e8eea31ca7182af3ac2afc60278c49b4c9896)
5. `tools/sprites-piu.zip` (7597449 bytes, sha256 8f8f29143a9458a3807fbacafb7822cee4c0cf65d1dbcc3ad927fa1efa5dd274)
6. `tools/sprites-mushi.zip` (7624241 bytes, sha256 11c44a7a353b81e814e72188de54e7f47b409e82f711719b22a41266deef896a)
7. `tools/sprites-sombra.zip` (10350930 bytes, sha256 f82a43d9b01ef88e41125549c00fd1ee36467d52324bed4efc8c27fc964ecd0d)
8. `app/src/main/assets/cenarios/bar.png` (125327 bytes, sha256 bc98b37e19de76eded90314420ea531c6f5f280e38a6b3c80cbf7a23475b1a9d)
9. `app/src/main/assets/cenarios/terror.png` (107007 bytes, sha256 3e4533b258339761130366cb7be584840abfccc5fc29f6c74d2a94f227973a78)
10. `app/src/main/assets/cenarios/treino.png` (133272 bytes, sha256 db02710e476c6ffabdb052efab4d13cfdce034a2e71856250608963470671c2a)
11. `app/src/main/assets/logo.png` (134570 bytes, sha256 2bbe03ebee484e6baa2835f59e9193263aca3c519daa26e826f14f962b5f78df)
12. `app/src/main/res/mipmap-mdpi/ic_launcher.png` (5257 bytes, sha256 90076a186bd107ff3eb3c013b6e9758a47d35b0577dbd62dd4f8984febbfa99f)
13. `app/src/main/res/mipmap-mdpi/ic_launcher_round.png` (5919 bytes, sha256 3b07339f6ad77dec11113ed52f266b850c252fbdce55eccd4aa21de39f009164)
14. `app/src/main/res/mipmap-hdpi/ic_launcher.png` (10660 bytes, sha256 7f316d4c1b80da20575b63908a70d9511ab83578bf4b2e46c1cc8d7c9a534df8)
15. `app/src/main/res/mipmap-hdpi/ic_launcher_round.png` (12016 bytes, sha256 1d75851aa3b411bec8c24aa121692fa051f785af1f2bec113cab572c05ccf6d9)
16. `app/src/main/res/mipmap-xhdpi/ic_launcher.png` (17557 bytes, sha256 4c36faed013680b50598e3ea3e79ef8730ba18748efc54fcb74fa6907b6713bc)
17. `app/src/main/res/mipmap-xhdpi/ic_launcher_round.png` (19794 bytes, sha256 d88628b415e4087c4bd4f745f3632b33f40af6bb094a680801abff319705b5d2)
18. `app/src/main/res/mipmap-xxhdpi/ic_launcher.png` (35095 bytes, sha256 a477c2ed8ad9573728048429a80f4afa9f68d73f4c2700d62f9f8adb1509197e)
19. `app/src/main/res/mipmap-xxhdpi/ic_launcher_round.png` (39554 bytes, sha256 8f6bda4774942aa119b3358ee03b9a1537196bb32441230c8065827cfb5382f8)
20. `app/src/main/res/mipmap-xxxhdpi/ic_launcher.png` (57887 bytes, sha256 36e23b240dc05150feac825f71e0a5b6951bc8e137fab2a6af262ce37dc2f676)
21. `app/src/main/res/mipmap-xxxhdpi/ic_launcher_round.png` (63678 bytes, sha256 0fcd19b1a016134f287843017cd8fc9d62ef406e3657796e1f69b4f0cde6e3f0)
22. `app/src/main/res/values/strings.xml` (133 bytes, sha256 8c635c371e2cc3e44930d07ab99593568883ec71f266b9969d55aad3b2cec625)
23. `app/src/main/res/values/themes.xml` (480 bytes, sha256 beba73db24dc357d241b354bed8b9562342da7c868b992ae9c9d1e055b3213f6)
24. `app/src/main/AndroidManifest.xml` (3234 bytes, sha256 95da698d0e69f6de4aae772299c673efe4a64239a9ae45229c54e3f7ed49b97d)
25. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` (2687207 bytes, sha256 7a14eced8c50edd63b36de8838ff30fe007feebb6aa5453edcebbe5928fd349b)
26. `app/build.gradle.kts` (824 bytes, sha256 5b263c0758c1f4bb1bedffae17de7c698373d84ba44a026f8c4c11242836702e)
27. `build.gradle.kts` (197 bytes, sha256 a209e5feb101b4f04cd40b72c2d5b744833e366e759d26cc0e18aa4942a31b23)
28. `settings.gradle.kts` (337 bytes, sha256 d069395b72272495edf7b9d2323ddaadc52cbd63ecb3ad65f6cb1890087debc2)
29. `gradle.properties` (100 bytes, sha256 d5f372c6d46ad7c8d33f714bfae564eb5e1d73a159c495df9bc782b33e3567c2)
30. `README.md` (480403 bytes, sha256 f7bf55a8523f5a95af5f3a75bd79bade385c6a5d7254d8564f01aee086580160)
31. `.github/workflows/build.yml` (1984 bytes, sha256 b627be61fcaee90bd36468b4d2e8764ccb5ac34d52e42460b27c2ab39c9aba2a) **POR ULTIMO** (dispara o CI)

Total: 31 arquivos, 63770548 bytes (63.8 MB).

## Nao subir

- `renders/` (regra das 3 imagens; 584-586 guardados)
- `tools/` inteiro (backups/testes/inventario/SUBIDA) — so os 7 zips de sprites acima
- `app/src/main/assets/sprites/` solto (455 PNGs ja vao nos zips, 65 por lutador)
- Fotos privadas: nenhuma no pacote (so sprites desenhados, cenarios, logo, icones)

## CI esperado

Push na main (ou workflow_dispatch) -> JDK 17 + Gradle 8.9 -> extrai 455 sprites
-> `gradle assembleDebug` -> artefato `Aquela-Galera-Mobile-debug.apk`.
Sem Java/Kotlin/Android SDK local: APK **nao** compilado aqui, sem teste em
aparelho, sem zerar inicio/meio/fim — ainda **nao** e a vez do Guigo testar.
