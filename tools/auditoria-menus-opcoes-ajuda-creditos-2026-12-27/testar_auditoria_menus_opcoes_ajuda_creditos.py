#!/usr/bin/env python3
"""Auditoria menus/opcoes/ajuda/creditos 2026-12-27 (host).

Prova os defeitos: a AJUDA (COMANDOS) do Mobile ainda dizia
12 jogaveis com o Jhonatan jogavel (golpes/SDM/projetil dele,
Sombra copiando os 5 novos, Sobrevivencia ciclo de 12) e
cenario Aleatorio alternando so Praca/Usina; os CREDITOS nao
nomeavam a turma toda (Mobile sem Gil/PV, 3DS sem os novos,
R36S generico "arte provisoria dos novos"); os COMANDOS do
3DS listavam o SUPER do Jhonatan e omitiam Alex/Mushi/Gil.
Tambem confere navegacao/voltar/salvar das opcoes nas tres.
"""
import pathlib, re, sys
ROOT = pathlib.Path.home() / "workspace"
MOB = (ROOT/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS = (ROOT/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (ROOT/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ")+nome)
    if not cond: falhas.append(nome)

# recortes das telas auditadas
def recorte(txt, ini, fim):
    a = txt.find(ini); b = txt.find(fim, a+1) if a >= 0 else -1
    return txt[a:b] if a >= 0 and b > a else ""
mob_ajuda = recorte(MOB, "private fun desenharComandos", "private fun paginasComandos")
mob_cred = recorte(MOB, "private fun desenharCreditos", "private fun desenharTitulo")
ds_cred = recorte(DS, "static void desenharCreditosTopo", "static void plateiaShowM")
ds_cmd = recorte(DS, "static void desenharComandosTopo", "static void caixaHitM")
r36_cred = recorte(R36, "static void desenhaCreditos", "static void desenhaLegendaFinal")
ok("recortes achados", all([mob_ajuda, mob_cred, ds_cred, ds_cmd, r36_cred]))

# --- defeito: ajuda Mobile desatualizada (Jhonatan fora) ---
ok("mobile ajuda sem 12 jogaveis", "12 JOGÁVEIS" not in mob_ajuda)
ok("mobile ajuda diz 11 jogaveis", "11 JOGÁVEIS" in mob_ajuda)
ok("mobile ajuda sem golpes do Jhonatan",
   "JONATHAN COUTINHO grappler" not in mob_ajuda
   and "JONATHAN Abraço" not in mob_ajuda
   and "JONATHAN TURNO" not in mob_ajuda
   and "JONATHAN (Pisada" not in mob_ajuda)
ok("mobile ajuda Jhonatan fora aguardando foto",
   "Jhonatan" in mob_ajuda and "aguardando foto" in mob_ajuda)
ok("mobile ajuda Sombra copia os 4 novos",
   "estilos dos 4 novos (Jão, Rafael, Gil e PV)" in mob_ajuda)
ok("mobile ajuda sobrevivencia ciclo de 11",
   "ciclo de 11" in mob_ajuda and "ciclo de 12" not in mob_ajuda)
ok("mobile ajuda cenario gira os 3",
   "gira Praça/Usina/Prática" in mob_ajuda
   and "alterna Praça/Usina" not in mob_ajuda)

# --- defeito: creditos sem a turma toda ---
for nome, txt in [("mobile", mob_cred), ("3ds", ds_cred), ("r36s", r36_cred)]:
    for quem in ["Gil", "PV", "Rafael"]:
        ok(f"{nome} creditos nomeia {quem}", quem in txt or quem.upper() in txt)
ok("r36s creditos sem generico arte provisoria",
   "ARTE PROVISORIA DOS NOVOS" not in r36_cred)
# largura R36S: textoLarg = chars*6*s-s, tela 640
for linha in re.findall(r'textoCSombra\(320,\d+,1,\s*"([^"]+)"', r36_cred):
    ok(f"r36s creditos cabe: {linha[:40]}", len(linha)*6-1 <= 630)

# --- defeito: comandos 3DS super do Jhonatan / faltando ---
ok("3ds comandos sem novos na tela de baixo (baixo limpo)",
   "Novos na tela de baixo" not in ds_cmd)
ok("3ds comandos sem TURNO COMPLETO (Jhonatan)",
   "TURNO COMPLETO" not in ds_cmd)
for nome_super in ["CORTE PELAS COSTAS", "KURTINHO TOTAL"]:
    ok(f"3ds comandos super {nome_super}", nome_super in ds_cmd)

# --- navegacao / voltar / salvar (auditado limpo) ---
itens = ["ARCADE","VS","TREINO","DESAFIOS","SOBREVIVÊNCIA",
         "REPLAYS","PONTUAÇÕES","FICHAS","OPÇÕES","CRÉDITOS"]
for nome, txt in [("mobile", MOB), ("3ds", DS),
                  ("r36s", recorte(R36, "MENU_ITENS", "MENU_DESC"))]:
    pos = [txt.find(f'"{i}"') for i in itens]
    ok(f"{nome} menu 10 itens na ordem",
       all(p >= 0 for p in pos) and pos == sorted(pos))
ok("mobile voltar Android cobre opcoes/creditos",
   'else -> apertar("voltar")' in MOB)
ok("mobile opcoes salva ao sair/mudar", MOB.count("salvarOpcoes()") >= 3)
ok("mobile opcoes voltar menu/luta",
   '"voltar" -> tela = if (opcoesDeLuta) Tela.LUTA else Tela.MENU' in MOB)
ok("mobile creditos voltar menu",
   'Tela.CREDITOS -> { if (nome == "voltar")' in MOB)
ok("mobile comandos pagina com teto no desenho",
   "paginaComandos.coerceIn(0, paginas.size - 1)" in MOB)
ok("3ds opcoes B volta e salva na hora",
   "if(down&KEY_B)" in DS and "salvarPontos()" in DS)
ok("3ds creditos B/A volta",
   "tela==TELA_CREDITOS){if(down&(KEY_B|KEY_A))" in DS)
ok("3ds menu gira 10", "(menuSel+9)%10" in DS and "(menuSel+1)%10" in DS)
ok("r36s opcoes B volta menu salvando",
   "tela=TELA_MENU; salvaAutomaticoAoVoltarMenu();" in R36)
ok("r36s creditos A/B volta", "creditosVolta();" in R36)
ok("r36s menu gira 10", "(menuSel+9)%10" in R36 and "(menuSel+1)%10" in R36)
print(f"FALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
