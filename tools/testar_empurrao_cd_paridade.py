#!/usr/bin/env python3
"""Auditoria do EMPURRAO CD (blowback KOF) em paridade:
Mobile 0.48.0/code107, 3DS 0.41.0, R36S v1.23.0.
SOCO+CHUTE juntos no chao sem BAIXO, segundo botao em
ate 6f do primeiro convertendo o golpe ainda no startup
e sem conectar (simultaneo idem); nao sai no ar,
agachado, hitstun, blockstun (la a resposta continua o
CANCELA DEFESA com ESPECIAL), caido nem cancelando
combo. Tipo chute + flag empurraoCD: startup 14f, ativo
4f, recuperacao 20f (38f), dano 9 (R36S 90 na escala
dele), sem custo; acerto joga longe e derruba, aviso
EMPURRAO! ~0,9s, som proprio e +150 no Arcade (Mobile/
3DS; R36S sem pontos); defendido chip normal, blockstun
16f, empurrao grande dos dois lados, drena guarda
normal. CPU de perto contra defendendo/encurralado/
guarda baixa, uma decisao por aproximacao, cooldown
4s/240f mesmo se nao usar, chance por dificuldade com
teto 65%, nunca sempre; treino/PvP nao sorteiam.
COMANDOS ensina pt-BR; snapshot PvP aditivo no fim
(Mobile campo 28 aviso+dono, ACT 10 do convidado).
Spoilers Mobile 258-260."""
import pathlib, json
H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
falhas = []
def ok(cond, msg):
    print(('OK  ' if cond else 'FALHA ') + msg)
    if not cond:
        falhas.append(msg)

mob = (MOB / 'app/src/main/java/br/com/darknessmetal7/'
       'guigofighters/MainActivity.kt').read_text()
gradle = (MOB / 'app/build.gradle.kts').read_text()
readme = (MOB / 'README.md').read_text()
ds = (H / 'workspace/jogo-luta-3ds/3ds/source/main.c').read_text()
audh = (H / 'workspace/jogo-luta-3ds/3ds/source/audio.h').read_text()
r36 = (H / 'workspace/r36s-ports/aquela-galera/src/main.c').read_text()
port = json.loads((H / 'workspace/r36s-ports/aquela-galera/'
                   'port.json').read_text())

ok('versionCode = 107' in gradle and
   'versionName = "0.48.0"' in gradle, 'Mobile 0.48.0/code107')
ok('**0.48.0 (EMPURRÃO CD' in readme.splitlines()[2],
   'README 0.48.0 no topo')
ok('#define VERSAO_JOGO "0.41.0"' in ds, '3DS 0.41.0')
ok('#define VERSAO "1.23.0"' in r36, 'R36S v1.23.0')
ok('1.23.0' in port['attr']['desc'][:60] and
   'EMPURR' in port['attr']['desc'][:80],
   'port.json v1.23.0 EMPURRAO CD no topo')

# --- simulacao numerica da especificacao ---
ok(14 + 4 + 20 == 38 and abs(38 / 60 - 0.633) < 0.001,
   'simulacao frame data 14+4+20=38f (~0,633s)')
ok(6 / 60 == 0.10, 'simulacao janela do 2o botao 6f=0,10s')
# empurrao: vx 900 com decaimento do hitstun de chute (11)
# desliza ~82px, bem mais que o chute normal (~165/11=15px)
ok(900 / 11 > 5 * (165 / 11), 'simulacao empurrao 900 >> chute')
ok(min(22.0, max(4.0, 9 * 1.6)) == 14.4,
   'simulacao dreno de guarda do CD defendido = 14,4')

# --- Mobile: entrada/conversao ---
ok('var empurraoCD = false' in mob and
   'var cdJanelaNeutra = false' in mob,
   'Mobile flag empurraoCD + janela neutra')
ok('l.cdJanelaNeutra = prevAtaqueGarra == 0 &&' in mob,
   'Mobile so converte golpe nascido do neutro (sem combo)')
ok('l.decorridoAtaque() > 6f / 60f + 0.001f' in mob and
   'l.decorridoAtaque() >= l.ataqueStartup' in mob and
   'l.jaAcertou || l.ataqueConectou' in mob,
   'Mobile conversao: 6f, ainda no startup, sem conectar')
ok('!apertados.contains("baixo")' in mob and
   'tentarConverterEmpurraoCD(j1,' in mob,
   'Mobile SOCO+CHUTE sem BAIXO converte')
ok('l.blockstun > 0f ||' in mob.split('private fun iniciarEmpurraoCD')[1][:600]
   and 'l.hitstun > 0f' in mob.split('private fun iniciarEmpurraoCD')[1][:600]
   and 'l.agachado' in mob.split('private fun iniciarEmpurraoCD')[1][:600]
   and '!l.noChao()' in mob.split('private fun iniciarEmpurraoCD')[1][:600],
   'Mobile nao sai no ar/agachado/hitstun/blockstun/caido')

# --- Mobile: golpe ---
ok('l.ataque = 2; l.empurraoCD = true' in mob and
   'l.ataqueStartup = 14f / 60f' in mob and
   'l.ataqueAtivoT = 4f / 60f' in mob and
   'l.ataqueRecuperacao = 20f / 60f' in mob and
   'l.ataqueDur = 38f / 60f' in mob,
   'Mobile tipo chute 2, 14/4/20=38f')
ok('val danoNormal = if (l.empurraoCD) 9f' in mob and
   'l.golpeRotulo = "Empurrão CD"' in mob and
   'l.golpeDerruba = true' in mob.split('private fun iniciarEmpurraoCD')[1][:1600],
   'Mobile dano 9, rotulo Empurrao CD, derruba')
ok('if (l.empurraoCD) return false // 0.48.0 CD nao cancela' in mob,
   'Mobile CD nao cancela pra especial/combo')
ok('900f * (if (defesaPerfeita) 0.5f' in mob and
   'empurraoCdHit -> 16f / 60f' in mob and
   'empurraoCdHit && defesaPerfeita -> 8f / 60f' in mob,
   'Mobile empurrao ~900, blockstun 16f (perfeita 8f)')
ok('atacante.vx = -atacante.virado * empurrao *' in mob and
   'if (noCanto) 0.55f else 0.5f' in mob,
   'Mobile defendido empurra os dois (canto volta)')
ok('empurraoCdHit && !defendeu && !escudado' in mob and
   'empurraoAvisoT = 0.9f' in mob and
   '"EMPURRÃO!"' in mob and '"empurraoCD" ->' in mob,
   'Mobile aviso EMPURRAO! + som proprio so no acerto')
ok('if (empurraoCdHit) pontuacaoArcade += 150' in mob,
   'Mobile +150 no Arcade ao acertar')
ok('drenarGuarda(alvo, atacante, dano, defesaPerfeita)' in mob,
   'Mobile defendido drena guarda normal (via aplicarDano)')

# --- Mobile: CPU / PvP / comandos / reset ---
ok('j2.empurraoCpuCd = 4f' in mob and
   'dist <= 155f && j2.empurraoCpuCd <= 0f' in mob and
   'j1.guarda < 30f' in mob.split('CPU EMPURRAO CD')[1][:900],
   'Mobile CPU de perto, cooldown 4s armado antes do sorteio')
ok('chefeAtivo && difCpu == 2 -> 0.65f' in mob and
   'difCpu == 0 -> 0.10f' in mob and
   'difCpu == 2 -> 0.55f' in mob and 'else -> 0.30f' in mob,
   'Mobile CPU chance 10/30/55, chefao teto 65, nunca sempre')
ok('pvpEnviar("ACT 10")' in mob and 'if (tipo == 10)' in mob and
   'janelaRede = true' in mob,
   'Mobile PvP convidado ACT 10, host decide/converte')
ok('campos.getOrNull(28)' in mob and
   '"|$empurraoAvisoT,$empurraoLado"' in mob,
   'Mobile snapshot aditivo no fim (campo 28 aviso+dono)')
ok('EMPURRÃO CD: SOCO+CHUTE juntos no chão (sem BAIXO)' in mob and
   'no blockstun responda com ESPECIAL (cancela defesa)' in mob,
   'Mobile COMANDOS ensina CD + resposta no blockstun')
ok('l.empurraoCD = false; l.cdJanelaNeutra = false; '
   'l.empurraoCpuCd = 0f' in mob and
   'empurraoAvisoT = 0f; tonturaAvisoT = 0f; bufferNome' in mob,
   'Mobile round novo zera flag/janela/cooldown/aviso')

# --- 3DS / R36S: mesma especificacao ---
ok('#define CD_STARTUP 14' in ds and 'empurraoCD' in ds and
   'SOM_EMPURRAO_CD' in audh,
   '3DS flag empurraoCD, startup 14f, som proprio')
ok('startup 14f, ativo 4f, recuperacao 20f (38f), dano 9' in ds
   and 'blockstun 16f' in ds and 'cooldown 240f' in ds,
   '3DS 14/4/20 dano 9, blockstun 16f, cooldown CPU 240f')
ok('g.startup=14; g.active=4; g.total=38; g.dmg=90;' in r36 and
   'g.blockstun=16' in r36 and 'empurraoCD' in r36,
   'R36S ACT_KICK+flag 14/4/38 dano 90, blockstun 16')
ok('f->apertoSocoT<=6' in r36 and 'f->apertoChuteT<=6' in r36,
   'R36S conversao com 2o botao em ate 6f')

for nome in ['258-empurrao-cd-darkness-alex.png',
             '259-empurrao-cd-batuta-nuscas.png',
             '260-empurrao-cd-cpu-mushi-piu.png']:
    ok((MOB / 'renders' / nome).exists(), f'spoiler {nome}')

print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
