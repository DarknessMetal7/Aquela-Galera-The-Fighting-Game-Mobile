#!/usr/bin/env python3
"""MODO SOBREVIVENCIA (Mobile 0.78.0).

Simulacao espelhada: fila de oponentes (6 amigos
embaralhados + Assombrado forte fechando o ciclo
de 7, sem repetir dentro do ciclo), vida que
carrega com cura decrescente (30% -2%/vitoria,
piso 10%, teto na vida maxima), energia do
oponente crescente (30+5/vitoria, teto 100),
perder/empatar encerra e nova tentativa zera
pontos/vitorias (sem farm), vencer o Assombrado
nao vira campeao/ending, geometria do menu com
8/9 itens e asserts na fonte.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') +
          f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


ASSOMBRADO = 6


def cura(vitorias):
    return max(0.10, 0.30 - 0.02 * vitorias)


class Sobrevivencia:
    """Espelho de reiniciar/sortear/avancarEquipes."""

    def __init__(self, rng):
        self.rng = rng
        self.reiniciar()

    def reiniciar(self):
        self.vitorias = 0
        self.vida = -1.0  # cheia
        self.energia = 30.0
        self.fila = []
        self.oponente = self.sortear()
        self.pontos = 0

    def sortear(self):
        if not self.fila:
            self.fila = list(range(6))
            self.rng.shuffle(self.fila)
            self.fila.append(ASSOMBRADO)
        return self.fila.pop(0)

    def energia_oponente(self):
        return min(100.0, 30.0 + 5.0 * self.vitorias)

    def venceu(self, vida_restante, vida_max, energia):
        self.vida = min(vida_max, vida_restante +
                        vida_max * cura(self.vitorias))
        self.energia = energia
        self.vitorias += 1
        self.oponente = self.sortear()


# ---------- versao ----------
confere('versao 0.78.0 code 137',
        'versionCode = 137' in GRADLE
        and 'versionName = "0.78.0"' in GRADLE
        and 'VERSAO_JOGO = "0.78.0"' in KT)
confere('README 0.78.0 no topo',
        '**0.78.0 (MODO SOBREVIVÊNCIA' in README)

# ---------- fila / ciclo ----------
for semente in range(50):
    sv = Sobrevivencia(random.Random(semente))
    ciclo = [sv.oponente]
    for _ in range(13):
        sv.venceu(50.0, 110.0, 40.0)
        ciclo.append(sv.oponente)
    confere(f'ciclo semente {semente}: 7o e 14o Assombrado, '
            'sem repetir amigo no ciclo',
            ciclo[6] == ASSOMBRADO
            and ciclo[13] == ASSOMBRADO
            and sorted(ciclo[:6]) == list(range(6))
            and sorted(ciclo[7:13]) == list(range(6)))

# ---------- cura / vida que carrega ----------
confere('cura 30/28/.../10 piso',
        [round(cura(v), 2) for v in (0, 1, 5, 9, 10, 11, 30)]
        == [0.30, 0.28, 0.20, 0.12, 0.10, 0.10, 0.10])
sv = Sobrevivencia(random.Random(1))
sv.venceu(20.0, 110.0, 55.0)
confere('vida carrega 20 + 30% de 110 = 53',
        abs(sv.vida - 53.0) < 1e-9 and sv.energia == 55.0)
sv.venceu(100.0, 110.0, 55.0)
confere('cura nao passa da vida maxima',
        sv.vida == 110.0)
# sequencia longa: vida sempre entre 0 e max
sv = Sobrevivencia(random.Random(2))
vida = 110.0
for i in range(30):
    vida = max(1.0, vida - 40.0)  # apanhou na luta
    sv.venceu(vida, 110.0, 30.0)
    vida = sv.vida
    assert 0 < vida <= 110.0
confere('30 vitorias: vida sempre valida, cura no piso',
        sv.vitorias == 30 and cura(30) == 0.10)

# ---------- energia do oponente ----------
sv = Sobrevivencia(random.Random(3))
vals = []
for _ in range(16):
    vals.append(sv.energia_oponente())
    sv.venceu(50.0, 110.0, 30.0)
confere('energia oponente 30,35,...,100 teto',
        vals[0] == 30.0 and vals[1] == 35.0
        and vals[14] == 100.0 and vals[15] == 100.0)

# ---------- perder encerra / sem farm ----------
sv = Sobrevivencia(random.Random(4))
for _ in range(5):
    sv.venceu(50.0, 110.0, 30.0)
sv.pontos = 99999
sv.reiniciar()  # NOVA TENTATIVA apos perder
confere('nova tentativa zera vitorias/vida/pontos',
        sv.vitorias == 0 and sv.vida == -1.0
        and sv.pontos == 0 and sv.energia == 30.0)

# ---------- geometria do menu 8/9 itens ----------
for n, passo, y0, alt in ((8, 40, 196, 35), (9, 36, 188, 31)):
    fim = y0 + (n - 1) * passo + alt
    confere(f'menu {n} itens termina em {fim} (< 532 versao)',
            fim < 532)

# ---------- asserts na fonte ----------
for nome, trecho in [
    ('menu SOBREVIVENCIA apos DESAFIOS',
     '"TREINO", "DESAFIOS", "SOBREVIVÊNCIA"'),
    ('flag sobre o ARCADE', 'sobrevivenciaAtivo = true'),
    ('formato 1 forcado', 'formatoN = 1\n                            modo = Modo.ARCADE'),
    ('sem montar escada', 'if (!sobrevivenciaAtivo)'),
    ('cura decrescente na fonte',
     'max(0.10f, 0.30f - 0.02f * vitorias)'),
    ('fila fecha com Assombrado',
     'sobrevivenciaFila.add(ASSOMBRADO_IDX)'),
    ('vida carrega', 'vidaInicialJ1 = sobrevivenciaVida'),
    ('energia oponente crescente',
     '30f +\n                5f * sobrevivenciaVitorias'),
    ('campeao nunca na sobrevivencia',
     '!sobrevivenciaAtivo // 0.78.0 sem ending aqui'),
    ('perder = nova tentativa',
     'if (sobrevivenciaAtivo && !avancou)'),
    ('pausa reiniciar = nova tentativa',
     'reiniciar = nova tentativa'),
    ('rotulo proximo oponente', '"PRÓXIMO OPONENTE ▶"'),
    ('rotulo nova tentativa', '"NOVA TENTATIVA ▶"'),
    ('COMANDOS ensina', '"SOBREVIVÊNCIA (menu):'),
    ('icone coracao', '11 -> {'),
    ('menu 9 itens encolhe', 'itensMenu.size > 8 -> 36f'),
    ('Darkness so garra intacto', 'botaoEspecial = "GARRAS"'),
]:
    confere('fonte: ' + nome, trecho in KT)

print(f'\n{total - len(falhas)}/{total} checagens OK')
raise SystemExit(1 if falhas else 0)
