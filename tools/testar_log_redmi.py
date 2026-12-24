#!/usr/bin/env python3
"""Log persistente + abertura blindada (Redmi nao abre).
Confere fonte/manifest; APK/aparelho confirmam de verdade."""
import pathlib, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(encoding="utf-8")
MF = (RAIZ/"app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
falhas = []
def chk(nome, cond):
    print(("OK   " if cond else "FALHA"), nome)
    if not cond: falhas.append(nome)

chk("manifest Application AppJogo", 'android:name=".AppJogo"' in MF)
chk("LogJogo existe", "object LogJogo" in KT)
chk("log externo visivel", "getExternalFilesDir(null)" in KT and "aquela-galera.log" in KT)
chk("espelho interno", 'File(context.filesDir, "logs")' in KT)
chk("rotacao 512KiB", "512L * 1024L" in KT and '".1"' in KT)
chk("crash capturado antes da Activity",
    "setDefaultUncaughtExceptionHandler" in KT and "crash_nao_tratado" in KT)
chk("pilha gravada", "printStackTrace(PrintWriter(sw))" in KT)
chk("log nunca lanca", "log nunca fecha o jogo" in KT)
chk("abertura blindada", "abertura_falhou" in KT and "TelaErroView(this, t)" in KT)
chk("jogo anulavel", "private var jogo: JogoView? = null" in KT)
chk("sem lateinit jogo", "lateinit var jogo" not in KT)
chk("tela cheia blindada", KT.count("tela_cheia_falhou") >= 2)
chk("init etapas isoladas",
    "carregar_opcoes_falhou" in KT and "carregar_recordes_falhou" in KT)
chk("ToneGenerator preguiçoso",
    "so nasce no primeiro bip" in KT)
chk("eventos abertura", all(x in KT for x in
    ["app_iniciou", "activity_criando", "jogo_view_criada",
     "activity_abriu", "primeiro_quadro", "loop_retomou"]))
chk("eventos funcionalidade", all(x in KT for x in
    ['"tela"', '"botao"', "partida_comecou",
     "autosave_menu", "carregar_jogo_salvo"]))
chk("erro quadro com pilha", "erro_quadro_fonte" in KT)
chk("sprite faltando logado", "sprite_nao_carregou" in KT)
chk("musica Throwable", "gerar_musica_falhou" in KT and "tocar_musica_falhou" in KT)
chk("memoria apertada logada", "memoria_apertada" in KT)
chk("sem IP no log de botao", "botao=$nome" in KT)
chk("versao real do pacote", "getPackageInfo" in KT and "versionName" in KT)
chk("tela na abertura", "displayMetrics" in KT and "tela=" in KT)
chk("sessao anterior sem encerramento",
    "sessao_anterior_sem_encerramento" in KT)
print(f"\n{25-len(falhas)}/25 checagens OK" if not falhas else f"\nFALHAS: {falhas}")
sys.exit(1 if falhas else 0)
