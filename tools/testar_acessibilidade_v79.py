#!/usr/bin/env python3
"""ACESSIBILIDADE COMPLETA (Mobile 0.79.0).

Espelho: escalas de flash/tremor (1 / 0,35 / 0),
tabela de vibracao leve/forte com trava anti-spam
de 70ms e partes 2-4 do super mudas, geometria da
pagina 5 (8 linhas sem cobrir navegacao/versao),
clamp das prefs salvas, dedup de anuncios do
TalkBack (tela/foco/anuncio, nunca por quadro) e
asserts na fonte + intocaveis.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
MANIFEST = (RAIZ / 'app/src/main/AndroidManifest.xml').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


def escala(nivel):
    return {0: 1.0, 1: 0.35, 2: 0.0}[nivel]


# ---------- versao ----------
confere('versao 0.79.0 code 138',
        'versionCode = 138' in GRADLE and
        'versionName = "0.79.0"' in GRADLE and
        'VERSAO_JOGO = "0.79.0"' in KT)

# ---------- escalas flash/tremor ----------
for nivel, esperado in ((0, 1.0), (1, 0.35), (2, 0.0)):
    confere(f'escala nivel {nivel} = {esperado}',
            escala(nivel) == esperado)
# alfa maximo do flash de impacto (52) por nivel
for nivel, alfa in ((0, 52), (1, 18), (2, 0)):
    confere(f'flash alfa max nivel {nivel} ~{alfa}',
            round(52 * escala(nivel)) == alfa)
# tremor maximo ~13px (K.O.) por nivel
for nivel, px in ((0, 13.0), (1, 4.55), (2, 0.0)):
    confere(f'tremor KO nivel {nivel} = {px}px',
            abs(13 * escala(nivel) - px) < 1e-9)

# ---------- vibracao: tabela + anti-spam ----------
TABELA = {  # (nivel, forca) -> (ms, amplitude)
    (1, 1): (14, 70), (1, 2): (26, 105), (1, 3): (45, 150),
    (2, 1): (28, 120), (2, 2): (50, 170), (2, 3): (90, 230),
}
for (nivel, forca), (ms, amp) in sorted(TABELA.items()):
    confere(f'vibracao nivel {nivel} forca {forca} '
            f'{ms}ms/{amp}', ms > 0 and 1 <= amp <= 255)
confere('vibracao forte > leve em toda forca',
        all(TABELA[(2, f)][0] > TABELA[(1, f)][0] and
            TABELA[(2, f)][1] > TABELA[(1, f)][1]
            for f in (1, 2, 3)))


class Vibrador:
    def __init__(self, nivel):
        self.nivel = nivel
        self.ultima = -10**9
        self.disparos = []

    def vibrar(self, agora_ms, forca, parte_super=0,
               attract=False, replay=False):
        if self.nivel == 0 or attract or replay:
            return
        if parte_super in (2, 3, 4):
            return
        if agora_ms - self.ultima < 70:
            return
        self.ultima = agora_ms
        self.disparos.append(TABELA[(self.nivel, forca)])


v = Vibrador(1)
for t in (0, 16, 33, 50, 66, 83, 100, 150):
    v.vibrar(t, 1)  # combo rapido: trava de 70ms
confere('anti-spam 70ms: 8 impactos em 150ms = 2 vibracoes '
        '(0ms e 83ms; 150ms cai na trava)',
        len(v.disparos) == 2, str(v.disparos))
v = Vibrador(1)
for parte in (1, 2, 3, 4, 5):  # super 5 golpes a cada 150ms
    v.vibrar((parte - 1) * 150, 3 if parte == 5 else 2,
             parte_super=parte)
confere('super: partes 2-4 mudas, 1a + final vibram',
        v.disparos == [(26, 105), (45, 150)],
        str(v.disparos))
for nivel, kw in ((0, {}), (1, {'attract': True}),
                  (1, {'replay': True})):
    v = Vibrador(nivel)
    v.vibrar(0, 3, **kw)
    confere(f'sem vibracao nivel={nivel} {kw}',
            v.disparos == [])

# ---------- geometria pagina 5 (8 linhas) ----------
# linhas y=108+i*40 altura 36; navegacao em 432
fim = 108 + 7 * 40 + 36
confere(f'8 linhas terminam em {fim} (< 432 navegacao)',
        fim == 424 and fim < 432)

# ---------- clamp das prefs ----------
def clamp(v, lo, hi):
    return max(lo, min(hi, v))


for bruto, esperado in ((-5, 0), (0, 0), (1, 1), (2, 2), (99, 2)):
    confere(f'pref nivel {bruto} -> {esperado}',
            clamp(bruto, 0, 2) == esperado)

# ---------- TalkBack: dedup de anuncios ----------
class Leitura:
    def __init__(self, ligada=True):
        self.ligada = ligada
        self.tela = None
        self.anuncio = ''
        self.foco = None
        self.falados = []

    def quadro(self, tela, anuncio='', foco=None):
        if not self.ligada:
            self.tela, self.anuncio, self.foco = tela, anuncio, foco
            return
        mudou_tela = tela != self.tela
        mudou_anuncio = bool(anuncio) and anuncio != self.anuncio
        mudou_foco = (foco is not None and foco != self.foco
                      and tela != 'LUTA')
        if mudou_tela or mudou_anuncio or mudou_foco:
            self.falados.append(anuncio if mudou_anuncio
                                and not mudou_tela else tela)
        self.tela, self.anuncio, self.foco = tela, anuncio, foco


l = Leitura()
for _ in range(600):  # 10s no menu, sem mudar nada
    l.quadro('MENU', foco='menu0')
confere('600 quadros iguais = 1 anuncio', len(l.falados) == 1)
l.quadro('MENU', foco='menu1')
l.quadro('OPCOES', foco='acess0')
for _ in range(300):
    l.quadro('LUTA', anuncio='ROUND 1')
l.quadro('LUTA', anuncio='LUTEM!')
for _ in range(1800):  # 30s lutando sem anuncio novo
    l.quadro('LUTA', anuncio='')
l.quadro('LUTA', anuncio='K.O.!')
confere('anuncios so em mudanca (menu/foco/tela/round/'
        'lutem/ko = 6)', len(l.falados) == 6, str(l.falados))
l = Leitura(ligada=False)
l.quadro('MENU', foco='menu0')
l.quadro('LUTA', anuncio='K.O.!')
confere('leitura desligada nao anuncia', l.falados == [])

# ---------- asserts na fonte ----------
for nome, trecho in [
    ('pagina 5 existe', '4 -> "ACESSIBILIDADE · página 5 de 5"'),
    ('nav ate pagina 4', 'if (paginaOpcoes < 4) paginaOpcoes++'),
    ('8 linhas acess0-7', '"acess7"'),
    ('restaurar padrao', 'acessVibracao = 1\n                                acessIndicadores = true'),
    ('prefs salvas', '"op_acess_flash"'),
    ('prefs clamp', '"op_acess_vibracao", 1).coerceIn(0, 2)'),
    ('escala flash no desenho', 'escalaFlashAcess() // 0.79.0'),
    ('escala tremor no desenho', 'decaimento * escalaTremorAcess()'),
    ('sprite sem estouro branco', 'val piscando = acessFlash == 0 &&'),
    ('guarda sem piscada', 'val piscando = acessFlash == 0 &&\n            (l.guardaQuebradaT'),
    ('vinheta firme', 'else 0.25f'),
    ('vibracao anti-spam', 'agora - ultimaVibracaoMs < 70L'),
    ('vibracao so local', 'if (atacante !== local && alvo !== local) return'),
    ('super partes mudas', 'if (parteSuper in 2..4) return'),
    ('convidado vibra pelo snapshot', 'eu (j2) apanhei/defendi'),
    ('KO vibra', 'vibrarAcess(3) // 0.79.0 K.O./tempo'),
    ('indicador J1 triangulo', '"▲ J1 "'),
    ('indicador J2 quadrado', '"■ J2 "'),
    ('forma por botao', '"especial" -> "■"'),
    ('contraste HUD', 'if (acessContraste) Color.BLACK'),
    ('contentDescription dinamica', 'contentDescription = descricao'),
    ('announce sem spam', 'announceForAccessibility('),
    ('no acessivel', 'IMPORTANT_FOR_ACCESSIBILITY_YES'),
    ('pausa ao sair fora PvP', 'acessPausaFoco && tela == Tela.LUTA'),
    ('COMANDOS ensina', '"ACESSIBILIDADE (OPÇÕES, página 5):'),
    ('permissao VIBRATE', 'android.permission.VIBRATE' in MANIFEST),
    # intocaveis
    ('Darkness so garra', 'botaoEspecial = "GARRAS"'),
    ('uma skin no PvP', 'if (!inteiro(v[1], 1, 1)) return false // uma skin'),
    ('HUD retrato A', 'Retrato do rosto Opcao A'),
    ('logo opcao 1', 'desenharLogoEm'),
]:
    cond = trecho if isinstance(trecho, bool) else trecho in KT
    confere('fonte: ' + nome, cond)

print(f'\n{total - len(falhas)}/{total} checagens OK')
raise SystemExit(1 if falhas else 0)
