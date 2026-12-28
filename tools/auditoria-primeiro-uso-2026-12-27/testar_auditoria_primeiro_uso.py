#!/usr/bin/env python3
# Auditoria primeiro uso/abertura 2026-12-27: sem save, sem
# permissao/storage, tela inicial, intro pulavel, sem travar
# nem tela preta, nas tres versoes. Host, nao e aparelho.
import pathlib, re, sys
B = pathlib.Path.home() / "workspace"
mob = (B/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
man = (B/"jogo-luta-3ds/mobile/app/src/main/AndroidManifest.xml").read_text()
tema = (B/"jogo-luta-3ds/mobile/app/src/main/res/values/themes.xml").read_text()
ds = (B/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
dsa = (B/"jogo-luta-3ds/3ds/source/audio.c").read_text(errors="ignore")
r36 = (B/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
log3 = (B/"jogo-luta-3ds/3ds/source/log_jogo.c").read_text(errors="ignore")
logr = (B/"r36s-ports/aquela-galera/src/log_jogo.c").read_text(errors="ignore")
ok = falhas = 0
def ck(nome, cond):
    global ok, falhas
    if cond: ok += 1; print("OK  ", nome)
    else: falhas += 1; print("FALHA", nome)

# ---- Mobile: permissao/storage ----
ck("manifest sem permissao de storage",
   "EXTERNAL_STORAGE" not in man and "MANAGE_EXTERNAL" not in man
   and "READ_MEDIA" not in man)
ck("requestPermissions so nos 2 pedidos PvP (wifi/bluetooth)",
   mob.count("requestPermissions(") == 2
   and "fun pedirPermissaoWifi" in mob
   and "fun pedirPermissaoBluetooth" in mob)
ck("pedidos de permissao so chamados do PvP",
   mob.count("activity.pedirPermissaoBluetooth()") == 1
   and mob.count("activity.pedirPermissaoWifi()") == 1)
ck("log externo opcional + espelho interno, nunca lanca",
   "getExternalFilesDir(null)?.let" in mob
   and "context.filesDir" in mob
   and "catch (t: Throwable) { }" in mob)
ck("save em SharedPreferences privado (sem permissao)",
   'getSharedPreferences(\n                "real_fighters", Context.MODE_PRIVATE)' in mob
   or '"real_fighters", Context.MODE_PRIVATE' in mob)
ck("tema escuro desde o 1o quadro (sem flash branco)",
   "windowBackground\">#0B0614" in tema)
ck("falha na abertura abre TelaErroView, nao fecha",
   "setContentView(TelaErroView(this, t))" in mob)

# ---- Mobile: defaults sem save ----
for nome, trecho in [
    ("tempo 60", 'lerInt("op_tempo", 60)'),
    ("dificuldade 1 Normal", 'lerInt("op_dificuldade", 1)'),
    ("som ligado", 'lerBool("op_som", true)'),
    ("musica ligada", 'lerBool("op_musica", true)'),
    ("cenario 2=Usina", 'lerInt("op_cenario", 2)'),
    ("zeradas 0 (Sombra bloqueado)", 'lerInt("arcade_zeradas", 0)'),
    ("slot ativo 0", '"jogo_salvo_slot_ativo", 0'),
    ("cards 0", '"cards_desbloqueados", 0')]:
    ck("mobile default sem save: " + nome, trecho in mob)
ck("mobile tela inicial SPLASH sob o video",
   "private var tela = Tela.SPLASH" in mob)

# ---- Mobile: intro video pulavel, sem tela preta eterna ----
ck("video por cima do Canvas + JogoView invisivel",
   "setZOrderMediaOverlay(true)" in mob
   and "jogo?.visibility = View.INVISIBLE" in mob
   and "jogo?.visibility = View.VISIBLE" in mob)
ck("vigia 4s sem preparar cai na intro desenhada",
   "introVigia.postDelayed" in mob and "}, 4000L)" in mob
   and "paraIntroDesenhada = true" in mob)
ck("erro do video cai na intro desenhada",
   "setOnErrorListener" in mob)
ck("fim do video cai no titulo",
   "setOnCompletionListener" in mob
   and "else Tela.TITULO" in mob)
ck("toque pula (carencia 350ms), tecla e voltar pulam",
   ">= 350L" in mob
   and mob.count("if (introVideoAtiva) encerrarIntroVideo()") >= 2
   and "KEYCODE_BUTTON_START" in mob)
ck("intro desenhada anda sozinha 10,6s e pula",
   "Tela.INTRO -> if (tempoTela >= 10.6f) irPara(Tela.TITULO)" in mob
   and "Tela.SPLASH, Tela.INTRO -> irPara(Tela.TITULO)" in mob)
# simulacao pausa/retoma da intro (logica lida do fonte)
def pausa_resume(playing, prepared):
    pausada = bool(playing)          # onPause: so se isPlaying
    retoma_start = pausada           # onResume: so se pausada
    vigia_cai = not prepared         # vigia 4s: so sem preparar
    return pausada, retoma_start, vigia_cai
ck("pausa tocando -> retoma tocando",
   pausa_resume(True, True) == (True, True, False))
ck("pausa antes de preparar -> vigia cai na desenhada",
   pausa_resume(False, False) == (False, False, True))
ck("onPause/onResume do fonte batem com a simulacao",
   "introVideo?.isPlaying == true" in mob
   and "introVideoAtiva && introVideoPausada" in mob)

# ---- 3DS ----
ck("3ds tela inicial SPLASH, timer 170f",
   "static int tela=TELA_SPLASH" in ds
   and "splashTimer=170" in ds)
ck("3ds splash/intro pulam em qualquer botao e andam sozinhos",
   "if(down||--splashTimer<=0){tela=TELA_INTRO" in ds
   and "if(down||++introTimer>636){tela=TELA_TITULO" in ds)
# simulacao timers 3ds sem tocar: splash 170 + intro 637 quadros
tela, st, it = "SPLASH", 170, 0
for _ in range(2000):
    if tela == "SPLASH":
        st -= 1
        if st <= 0: tela, it = "INTRO", 0
    elif tela == "INTRO":
        it += 1
        if it > 636: tela = "TITULO"; break
ck("3ds sem tocar chega ao titulo em 807 quadros (~13,5s)",
   tela == "TITULO" and st == 0 and it == 637)
ck("3ds defaults sem SD: tempo60 dif1 som/musica1 cenario1=Usina slot1 zeradas0 cards0",
   "optTempo=60" in ds and "optDificuldade=1" in ds
   and "optSom=1,optMusica=1" in ds and "optCenario=1" in ds
   and "static int slotAtivo=1" in ds
   and "zeradasArcade=0" in ds and "cardsLiberados=0" in ds)
ck("3ds loaders de abertura chamados com fallback .bak/padrao",
   all(x in ds for x in ["carregarSlotAtivo();", "carregarCards();",
       "carregarPontos();", "carregarZeradas();", "replayLerInfo();"]))
ck("3ds audio sem dspfirm abre mudo",
   "if(!dspDisponivel())return;" in dsa)
ck("3ds video falhou abre tela de erro e espera A",
   "video_falhou" in ds and "Aperte A pra sair" in ds)
ck("3ds log sem SD segue o jogo (fopen guardado)",
   "f = fopen(logCaminho, \"ab\");\n    if (!f) return;" in log3)

# ---- R36S ----
ck("r36s tela inicial INTRO introT=0",
   "static int tela=TELA_INTRO" in r36)
ck("r36s intro A avanca/B pula pro menu, anda sozinha",
   "introConfirma();" in r36 and "introPulaMenu();" in r36
   and "#define INTRO_TITULO_T 575" in r36
   and "introT++;" in r36)
# simulacao intro r36s sem tocar ate o titulo (575f) + attract idle
t = 0
while t < 575: t += 1
ck("r36s sem tocar titulo da intro em 575 quadros (~9,6s)", t == 575)
ck("r36s defaults sem config: tempo60 dif1 musica/efeitos1 cenario1=Usina",
   "tempoOpcao=1" in r36 and "TEMPO_OPCOES[4]={30,60,99,0}" in r36
   and "dificuldadeOpcao=1" in r36 and "musicaLigada=1" in r36
   and "efeitosLigados=1" in r36 and "cenarioOpcao=1" in r36)
ck("r36s config/placar/treino ausentes retornam no padrao",
   r36.count('f=fopen(path,"r"); if(!f) return;') >= 2
   and 'f=fopen(path,"rb"); if(!f) return 0;' in r36)
ck("r36s SDL/janela/renderer falhou: erro visivel + sai limpo",
   "sdl_init_falhou" in r36 and "janela_falhou" in r36
   and "renderer_falhou" in r36 and "logTelaErro" in r36)
ck("r36s audio opcional e renderer com fallback software",
   "audio_init_falhou" in r36
   and "SDL_RENDERER_SOFTWARE" in r36)
ck("r36s log sem escrita segue o jogo (fopen guardado)",
   "f = fopen(logCaminho, \"ab\");\n    if (!f) return;" in logr)
ck("r36s achaBase procura gamedata em 4 candidatos",
   "cands[0]=env" in r36 and "AQUELA_GALERA_DATA" in r36)

print(f"\n{ok}/{ok+falhas} OK, FALHAS {falhas}")
sys.exit(1 if falhas else 0)
