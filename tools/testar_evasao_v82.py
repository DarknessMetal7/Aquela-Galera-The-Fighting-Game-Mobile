#!/usr/bin/env python3
"""ROLAMENTO EVASIVO / ESQUIVA (Mobile 0.82.0).

Era a mecanica classica do KOF que faltava: dash pra
tras foge curto e cancela defesa sai do blockstun,
mas nao havia como atravessar o oponente/projetil
nem sair do canto rolando. ESPECIAL+TAUNT juntos no
chao rola 27f (invulneravel 19f, fim punivel 8f,
sem pushbox, ~261px), conversao em ate 6f devolvendo
a energia do especial, CPU encurralada/projetil,
PvP ACT 12/13 + snapshot campo 35, boneco grava/
reproduz converte igual.

Espelho executavel da fisica/conversao + asserts na
fonte + intocaveis. Sem Java/Kotlin local: nao e o APK.
"""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.82.0 code 141',
        'versionCode = 141' in GRADLE and
        'versionName = "0.82.0"' in GRADLE and
        'VERSAO_JOGO = "0.82.0"' in KT)

# ---------- espelho: perfil de velocidade ----------
DUR = 27 / 60
INVULN = 19 / 60


def vel_ev(decorrido):
    if decorrido < 5.5 / 60:
        return 520.0
    if decorrido < 17.5 / 60:
        return 760.0
    return 380.0


def simular_roll(x0, dir_tela, outro_x, dt=1 / 60):
    """Espelho do branch de movimento da evasao."""
    x = x0
    evasao_t = DUR
    cruzou = False
    pontos = 0
    frames = 0
    while evasao_t > 0.0001:
        sinal_antes = 1 if x >= outro_x else -1
        decorrido = DUR - evasao_t
        passo = min(dt, evasao_t)  # sem 28o frame float
        x += dir_tela * vel_ev(decorrido) * passo
        x = max(50.0, min(960.0 - 50.0, x))  # parede
        sinal_depois = 1 if x >= outro_x else -1
        if not cruzou and sinal_depois != sinal_antes:
            cruzou = True
            pontos += 100
        evasao_t -= passo
        frames += 1
    return x, cruzou, pontos, frames


x, cruzou, pontos, frames = simular_roll(300, 1, 480)
confere('roll pra frente anda ~261px em 27f',
        abs((x - 300) - 261) < 1.5 and frames == 27,
        f'{x - 300:.1f}px {frames}f')
confere('roll de perto atravessa o oponente (+100 1x)',
        cruzou and pontos == 100 and x > 480,
        f'x={x:.0f}')
x2, cruzou2, pontos2, _ = simular_roll(400, -1, 480)
confere('roll pra tras afasta sem cruzar/pontos',
        abs(x2 - 139) < 1.5 and not cruzou2 and pontos2 == 0,
        f'x={x2:.0f}')
x3, _, _, _ = simular_roll(120, -1, 480)
confere('parede segura o roll (nao atravessa)',
        x3 == 50.0, f'x={x3:.0f}')
confere('invuln 19f + fim punivel 8f = 27f',
        abs(INVULN + 8 / 60 - DUR) < 1e-9)

# ---------- espelho: conversao ESPECIAL+TAUNT ----------
def converter(ataque, janela_neutra, decorrido,
              startup, dirs, energia, ja_acertou=False,
              conectou=False, evasao_cd=0.0,
              janela_rede=False):
    """Espelho de tentarConverterEvasao (regras)."""
    if ataque not in (3, 4, 7, 8) or not janela_neutra:
        return None
    if ja_acertou or conectou or evasao_cd > 0:
        return None
    if 'baixo' in dirs or 'cima' in dirs:
        return None
    if decorrido >= startup:
        return None
    if not janela_rede and decorrido > 6 / 60 + 0.001:
        return None
    devolve = {3: 30, 7: 20, 8: 20}.get(ataque, 0)
    return min(100.0, energia + devolve)


confere('especial neutro converte e devolve 30',
        converter(3, True, 3 / 60, 14 / 60, set(), 70) == 100)
confere('direcional converte e devolve 20',
        converter(7, True, 2 / 60, 12 / 60, {'dir'}, 50) == 70)
confere('taunt converte gratis (sem devolver)',
        converter(4, True, 2 / 60, 30 / 60, set(), 40) == 40)
confere('depois de 6f nao converte (local)',
        converter(3, True, 8 / 60, 14 / 60, set(), 70) is None)
confere('rede: 6f medidos no amigo, host aceita no startup',
        converter(3, True, 8 / 60, 14 / 60, set(), 70,
                  janela_rede=True) == 100)
confere('cancel de combo nao converte (janela neutra)',
        converter(3, False, 2 / 60, 14 / 60, set(), 70) is None)
confere('forte BAIXO/unico CIMA/SUPER nao convertem',
        converter(5, True, 2 / 60, 14 / 60, {'baixo'}, 70)
        is None and
        converter(6, True, 2 / 60, 14 / 60, {'cima'}, 70)
        is None and
        converter(10, True, 2 / 60, 14 / 60, set(), 70)
        is None)
confere('conectou/ja acertou nao converte',
        converter(3, True, 2 / 60, 14 / 60, set(), 70,
                  conectou=True) is None)
confere('cooldown anti-encadear bloqueia',
        converter(4, True, 2 / 60, 30 / 60, set(), 40,
                  evasao_cd=0.2) is None)

# ---------- espelho: sequencia do boneco (bit 10) ----------
NOMES = ['soco', 'chute', 'especial', 'taunt',
         'empurrao', 'max', 'evasao']
quadro_antigo = (1 << (4 + 0)) | 1  # soco + frente
confere('sequencia antiga decodifica igual',
        [NOMES[i] for i in range(6)
         if quadro_antigo & (1 << (4 + i))] == ['soco'])
quadro_novo = 1 << (4 + 6)
confere('evasao no bit 10 sem colidir com antigos',
        quadro_novo == 1024 and
        not (quadro_novo & 0b1111110000))

# ---------- asserts na fonte ----------
for nome, trecho in [
        ('estado da evasao no lutador', 'var evasaoT = 0f'),
        ('ocupado rolando', 'evasaoT > 0f || // 0.82.0'),
        ('iniciarEvasao 27f invuln 19f',
         'l.evasaoT = 27f / 60f'),
        ('invuln 19f', 'max(l.invulnT, 19f / 60f)'),
        ('conversao devolve energia',
         'l.energia = min(100f, l.energia + devolve)'),
        ('janela neutra so 3/4/7/8',
         'tipo in listOf(3, 4, 7, 8) && l.noChao()'),
        ('pushbox vazia rolando',
         'superSumido(l) || l.evasaoT > 0f'),
        ('pose reusa clip rolamento aprovado',
         'l.evasaoT / (27f / 60f)'),
        ('apanhar no fim cancela',
         'alvo.evasaoT = 0f // 0.82.0'),
        ('CPU encurralada/projetil',
         'val projetilVindo = projeteis.any'),
        ('CPU chance teto 65 chefao',
         'chefeAtivo && difCpuEv == 2 -> 0.65f'),
        ('aviso ESQUIVA desenhado', '"ESQUIVA!"'),
        ('som proprio evasao', '"evasao" -> { dur = 0.30'),
        ('COMANDOS ensina',
         'ESQUIVA (rolamento evasivo): ESPECIAL+TAUNT'),
        ('local converte', 'tentarConverterEvasao(j1,'),
        ('convidado ACT 12/13',
         '"ACT 13" else "ACT 12"'),
        ('receptor ACT 1..13', 'tipo in 1..13'),
        ('host tipo 12/13', 'if (tipo == 12 || tipo == 13)'),
        ('snapshot campo 35 monta',
         'campo 35): tempo/'),
        ('snapshot campo 35 parse',
         'campos.getOrNull(35)'),
        ('boneco converte', 'tentarConverterEvasao(j2, dirs)'),
        ('sequencia bit 10', '"evasao")'),
        ('reset do round limpa', 'l.evasaoT = 0f; l.evasaoCd'),
        ('nao vira atravessando', 'l.evasaoT <= 0f && // 0.82.0 atravessando'),
        ('cooldown 0,35 anti-encadear',
         'l.evasaoCd = 0.35f'),
]:
    confere(nome, trecho in KT)

# ---------- intocaveis ----------
sprites = list((RAIZ / 'app/src/main/assets/sprites')
               .glob('*/skin1/*.png'))
confere('180 sprites aprovados, 1 skin',
        len(sprites) == 180, str(len(sprites)))
confere('logo presente',
        (RAIZ / 'app/src/main/assets/logo.png').exists())
confere('Darkness penultimo + Assombrado chefao',
        'PENULTIMA' in KT and 'ASSOMBRADO' in KT)
confere('sem raposa no elenco/assets',
        '"RAPOSA"' not in KT and
        not (RAIZ / 'app/src/main/assets/sprites/'
             'raposa').exists())
confere('super canonico intacto (70/SDM)',
        'superSDM' in KT and 'GARRAS DO ECLIPSE' in KT)

print(f'\n{total - len(falhas)}/{total} passaram')
if falhas:
    print('FALHAS:', falhas)
    raise SystemExit(1)
