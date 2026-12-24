# Subida em bloco — Aquela Galera - The Fighting Game Mobile 0.161.1 (code 221)

Preparado em 2026-12-20 (auditoria local: HUD do combo sem duplicar + nome
oficial com hifen). **Nada subido ainda** (Regras: editar tudo, subir em
bloco, workflow por ultimo; link pro Guigo so depois de CI verde + teste
em aparelho + Darkness zerar inicio/meio/fim + aprovacao no padrao do
video). Ainda **nao** e a vez do Guigo testar; sem declarar 100% nem
igual ao video. Progresso dito a ele segue uns 92%, faltam uns 8%.

Repositorio de destino: `DarknessMetal7/Aquela-Galera-The-Fighting-Game-Mobile`

Diferenca pra 0.161.0 (CI verde antigo run #158, 59,2 MB): so
`MainActivity.kt` (HUD do combo mostra so "Combinacao de N golpes!",
sem "N ACERTOS!" duplicado; nome oficial com hifen em creditos/TalkBack;
VERSAO_JOGO 0.161.1), `app/src/main/res/values/strings.xml` (app_name
com hifen, 133 -> 135 bytes), `app/build.gradle.kts` (0.161.1/code 221),
`README.md` (topo 0.161.1) e `.github/workflows/build.yml` (cabecalho
0.161.1/code 221). Teste local novo `tools/testar_auditoria_v1611.py`
(nao sobe, ver "Nao subir"). Sprites/cenarios/logo/icones identicos aos
da SUBIDA-V161 (sha256 conferidos abaixo, nenhum PNG alterado).
Sem tocar dano/caixas/super 70/save (3 slots + autosave + Carregar
jogo salvo, slot vazio nao relocka, Sombra apos zerar)/folhas aprovadas
Darkness D, Batuta D, Nuscas D, Alex D, Piu C cordao reto, Mushi E,
Sombra D; Praca da Roldao; Darkness penultimo, Sombra chefao.

Testes locais rodados em 2026-12-20: `testar_auditoria_v1611.py` 13/13,
`testar_zeradas_v161.py` 33/33, `testar_quadro_a_quadro_v161.py` 45/45.
Testes historicos com pino de versao antiga (slots v154 43/48, save
v153 39/43, sombra v152 42/44) falham so nos pinos de versao/README/
clips de levas posteriores — esperado, nao e defeito da 0.161.1.
Sem Java/Kotlin local: APK nao compilado aqui, sem teste em aparelho.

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
22. `app/src/main/res/values/strings.xml` (135 bytes, sha256 645bddf01237a67dd2afab43e57d7d5c6fc973904bffbce104f47a89e3f7610a)
23. `app/src/main/res/values/themes.xml` (480 bytes, sha256 beba73db24dc357d241b354bed8b9562342da7c868b992ae9c9d1e055b3213f6)
24. `app/src/main/AndroidManifest.xml` (3234 bytes, sha256 95da698d0e69f6de4aae772299c673efe4a64239a9ae45229c54e3f7ed49b97d)
25. `app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt` (2687963 bytes, sha256 348f16e9617ceb9d74de501d90bae2d4356b19114c6f2ccaafe9b01f9fb20fd3)
26. `app/build.gradle.kts` (824 bytes, sha256 23167ee73ea9066b81e03b11915c8d8df683a71cfbc17c86796768b859926cbd)
27. `build.gradle.kts` (197 bytes, sha256 a209e5feb101b4f04cd40b72c2d5b744833e366e759d26cc0e18aa4942a31b23)
28. `settings.gradle.kts` (337 bytes, sha256 d069395b72272495edf7b9d2323ddaadc52cbd63ecb3ad65f6cb1890087debc2)
29. `gradle.properties` (100 bytes, sha256 d5f372c6d46ad7c8d33f714bfae564eb5e1d73a159c495df9bc782b33e3567c2)
30. `README.md` (481515 bytes, sha256 2392407f193eb5dda11de2aa74b2c2fdec91cc197ec09529c922654e0325a18b)
31. `.github/workflows/build.yml` (1986 bytes, sha256 0b1ef7499c54515fd8795260d417d93beef8c6f8f21c5d571100045e66169c32) **POR ULTIMO** (dispara o CI)

Total: 31 arquivos, 63772420 bytes (63,8 MB).

## Nao subir

- `renders/` (regra das 3 imagens a cada 3 horas)
- `tools/` inteiro (backups `*antes-v1611*`, testes incluindo
  `testar_auditoria_v1611.py`, inventario, esta SUBIDA) — so os 7 zips
  de sprites listados acima
- `app/src/main/assets/sprites/` solto (455 PNGs ja vao nos zips, 65
  por lutador)
- Fotos privadas: nenhuma no pacote (so sprites desenhados, cenarios,
  logo, icones)

## CI esperado

Push na main (ou workflow_dispatch) -> JDK 17 + Gradle 8.9 -> extrai
455 sprites -> `gradle assembleDebug` -> artefato
`Aquela-Galera-Mobile-debug.apk`. Workflow sobe **por ultimo** pra nao
disparar CI com pacote incompleto.
