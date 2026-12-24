#!/usr/bin/env python3
"""0.161.3 DECISOES DO GUIGO (2026-12-20 17:13-17:15 -03).

(a) Corredor do Terror fora dos comuns (opcoes/aleatorio/
PvP/attract) e cenario da luta do chefao Sombra (final do
Arcade + onda do Sombra na Sobrevivencia); save antigo com
Terror na opcao abre como Aleatorio; replay/snapshot
antigos com cenario 3 desenham sem crash.
(b) SOCD ultima apertada vence nos dois eixos; soltar a
ultima volta pra outra segurada; menus e luta.
(c) Plateia generica da Usina intacta (hash das funcoes
de desenho da plateia igual ao backup da 0.161.2).

Espelho em Python + asserts na fonte. Sem Java/Kotlin
local: nao e o APK no aparelho."""
import hashlib
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
BAK = (RAIZ / 'tools/MainActivity-antes-v1613-terror-socd.kt.bak').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
README = (RAIZ / 'README.md').read_text()
falhas = []
total = 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


# ---------- versao ----------
confere('versao 0.161.3 code 223',
        'versionCode = 223' in GRADLE
        and 'versionName = "0.161.3"' in GRADLE
        and 'VERSAO_JOGO = "0.161.3"' in KT)
confere('README 0.161.3 no topo',
        '**0.161.3 (DECISÕES DO GUIGO' in README)

# ---------- (b) SOCD ultima apertada: espelho ----------
class Canal:
    def __init__(self):
        self.prev = set()
        self.vence_h = 0
        self.vence_v = 0

    def resolver(self, dirs):
        prev = self.prev
        if 'esq' in dirs and 'esq' not in prev:
            self.vence_h = -1
        if 'dir' in dirs and 'dir' not in prev:
            self.vence_h = 1
        if 'cima' in dirs and 'cima' not in prev:
            self.vence_v = -1
        if 'baixo' in dirs and 'baixo' not in prev:
            self.vence_v = 1
        if self.vence_h == -1 and 'esq' not in dirs:
            self.vence_h = 1 if 'dir' in dirs else 0
        if self.vence_h == 1 and 'dir' not in dirs:
            self.vence_h = -1 if 'esq' in dirs else 0
        if self.vence_v == -1 and 'cima' not in dirs:
            self.vence_v = 1 if 'baixo' in dirs else 0
        if self.vence_v == 1 and 'baixo' not in dirs:
            self.vence_v = -1 if 'cima' in dirs else 0
        if self.vence_h == 0:
            self.vence_h = 1 if 'dir' in dirs else \
                -1 if 'esq' in dirs else 0
        if self.vence_v == 0:
            self.vence_v = 1 if 'baixo' in dirs else \
                -1 if 'cima' in dirs else 0
        self.prev = set(dirs)
        limpas = set()
        if self.vence_h == -1:
            limpas.add('esq')
        if self.vence_h == 1:
            limpas.add('dir')
        if self.vence_v == -1:
            limpas.add('cima')
        if self.vence_v == 1:
            limpas.add('baixo')
        return limpas


c = Canal()
confere('esq sozinha vale', c.resolver({'esq'}) == {'esq'})
confere('dir apertada depois vence esq segurada',
        c.resolver({'esq', 'dir'}) == {'dir'})
confere('soltar dir: esq segurada reassume',
        c.resolver({'esq'}) == {'esq'})
confere('dir de novo vence de novo',
        c.resolver({'esq', 'dir'}) == {'dir'})
confere('soltar tudo: neutro', c.resolver(set()) == set())
c = Canal()
confere('baixo vence cima apertada antes',
        c.resolver({'cima'}) == {'cima'}
        and c.resolver({'cima', 'baixo'}) == {'baixo'})
confere('soltar baixo: cima reassume (pulo nao re-dispara '
        'pela borda bruta, ver fonte)',
        c.resolver({'cima'}) == {'cima'})
c = Canal()
confere('dois lados no mesmo quadro: dir/baixo vencem',
        c.resolver({'esq', 'dir', 'cima', 'baixo'})
        == {'dir', 'baixo'})
c = Canal()
confere('diagonal intacta',
        c.resolver({'esq', 'baixo'}) == {'esq', 'baixo'})
# walk-block impossivel: tras+frente nunca os dois
c = Canal()
seq = [{'esq'}, {'esq', 'dir'}, {'esq'}, {'esq', 'dir'}]
confere('nunca anda e defende ao mesmo tempo',
        all(len(c.resolver(s) & {'esq', 'dir'}) == 1
            for s in seq))
# canais independentes (local/remoto/boneco)
a, b = Canal(), Canal()
a.resolver({'esq'})
confere('canais independentes',
        b.resolver({'dir'}) == {'dir'}
        and a.resolver({'esq', 'dir'}) == {'dir'})

# ---------- (a) cenario: espelho de escolherCenario ----------
def escolher(modo_arcade, chefe, opcao, sobrevivencia=False,
             vitorias=0, etapa=0, etapas=6, sorteio=1):
    if modo_arcade and chefe:
        return 3
    if opcao in (1, 2, 4):
        return opcao
    if sobrevivencia and modo_arcade:
        return 4 if vitorias % 2 == 0 else 2
    if modo_arcade and etapa == etapas - 1:
        return 4
    return (1, 2, 4)[sorteio % 3]


confere('chefao final Arcade = Terror (1v1/2v2/3v3)',
        escolher(True, True, 0) == 3)
confere('chefao vence ate a opcao fixa',
        escolher(True, True, 2) == 3
        and escolher(True, True, 4) == 3)
confere('onda do Sombra na Sobrevivencia = Terror',
        escolher(True, True, 1, sobrevivencia=True) == 3)
confere('penultima (Darkness) no Aleatorio = Praca',
        escolher(True, False, 0, etapa=5, etapas=6) == 4)
confere('comuns fixos: Pratica/Usina/Praca',
        [escolher(False, False, o) for o in (1, 2, 4)]
        == [1, 2, 4])
confere('aleatorio nunca sorteia Terror',
        all(escolher(False, False, 0, sorteio=s) != 3
            for s in range(30)))
confere('opcao antiga 3 nao e comum (vira Aleatorio)',
        escolher(False, False, 3, sorteio=0) == 1)
# ciclo das opcoes: 0->1->2->4->0, sem Terror
ciclo = {0: 1, 1: 2, 2: 4, 4: 0}
v, vistos = 0, []
for _ in range(4):
    v = ciclo[v]
    vistos.append(v)
confere('ciclo opcoes sem Terror', vistos == [1, 2, 4, 0])

# ---------- (c) plateia intacta ----------
def trecho(texto, inicio, fim):
    i = texto.index(inicio)
    return texto[i:texto.index(fim, i)]


for nome, ini, fim in [
        ('desenharUsinaViva', 'private fun desenharUsinaViva',
         'private fun desenharTrevoRadiacao'),
        ('desenharFiguraPlateia',
         'private fun desenharFiguraPlateia',
         'private fun desenharBarrilUsina')]:
    h_novo = hashlib.sha256(
        trecho(KT, ini, fim).encode()).hexdigest()
    h_bak = hashlib.sha256(
        trecho(BAK, ini, fim).encode()).hexdigest()
    confere(f'plateia intacta: {nome}', h_novo == h_bak,
            h_novo[:12])

# ---------- asserts na fonte ----------
trechos = [
    ('resolver SOCD', 'private fun resolverDirecoesSocd('),
    ('canal local', 'private val socdLocal = EstadoEntrada()'),
    ('recalcular resolve', 'resolverDirecoesSocd(\n            direcoesBrutasLocais, socdLocal)'),
    ('entrada resolve canal', 'val limpas = resolverDirecoesSocd(dirs, estado)'),
    ('boneco resolve canal', 'val dirsLimpos = resolverDirecoesSocd(dirs,'),
    ('menu repeticao vencedora', 'if (dir != null && dir in apertados &&'),
    ('chefao Terror', 'if (modo == Modo.ARCADE && chefeAtivo) return 3'),
    ('comuns opcao', 'if (cenarioOpcao in listOf(1, 2, 4))'),
    ('aleatorio comuns', 'return listOf(1, 2, 4).random()'),
    ('save antigo Terror vira Aleatorio', 'if (it == 3) 0 else it'),
    ('pvp comuns', 'else listOf(1, 2, 4).random()'),
    ('attract comuns', 'cenarioOpcao = listOf(1, 2, 4).filter {'),
    ('ciclo opcoes', '0 -> 1; 1 -> 2; 2 -> 4; else -> 0'),
    ('nome Terror fica (VS do chefao)',
     '3 -> "CORREDOR DO TERROR"'),
    ('snapshot antigo cenario 3 abre',
     'cenario = campos[4].toInt().coerceIn(1, 4)'),
    ('comandos SOCD novo', 'vale a ÚLTIMA direção apertada'),
    ('comandos Terror chefao',
     'O Corredor do Terror não é cenário comum'),
    ('plateia fica registrada', 'PLATEIA FICA'),
]
for nome, trecho_txt in trechos:
    confere(f'fonte: {nome}', trecho_txt in KT)
confere('sem limparDirecoesSocd no codigo (so changelog)',
        KT.count('limparDirecoesSocd') == 1)
confere('opcoes sem rotulo Terror',
        '3 -> "Terror"' not in KT)
# intocaveis
confere('super canonico intacto', '24.336' in KT)
confere('narrador pt-BR', 'Combinação de' in KT
        or 'COMBINAÇÃO DE' in KT)
confere('sem nome antigo visivel',
        'Real Fighters' not in KT.split('Mobile 0.161.3')[1]
        .split('Mobile 0.161.2')[0])

print()
if falhas:
    print(f'{len(falhas)} FALHA(S) de {total}: '
          + ', '.join(falhas))
    raise SystemExit(1)
print(f'TODOS OS {total} TESTES PASSARAM')
