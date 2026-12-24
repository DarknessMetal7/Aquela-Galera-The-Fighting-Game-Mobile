#!/usr/bin/env python3
"""SOCD ULTIMA APERTADA (Mobile 0.161.3).

ATUALIZADO da 0.77.0 (neutro de torneio) pra decisao do
Guigo de 2026-12-20: "vale a ultima apertada" --
esquerda+direita e cima+baixo seguradas juntas, vale a
ULTIMA direcao apertada no eixo; soltar a ultima volta
pra outra ainda segurada. Simulacao espelhada do canal
(resolverDirecoesSocd) em todas as fontes (dedo+tecla+
analogico, amigo remoto, sequencia do boneco), sem
walk-block (nunca anda e defende ao mesmo tempo),
diagonal intacta, bordas (dash/pulo/hop/mash) pela
direcao bruta sem re-disparo, idade da guarda pelo tras
bruto sem farm de defesa perfeita, tipo do especial e
leitor do SUPER pelo resolvido, e asserts na fonte.

Sem Java/Kotlin local: nao e o APK no aparelho.
"""
import itertools
import pathlib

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


DIRS = ('esq', 'dir', 'cima', 'baixo')


class Canal:
    """Espelho de resolverDirecoesSocd + EstadoEntrada."""

    def __init__(self):
        self.prev = set()
        self.vh = 0
        self.vv = 0

    def resolver(self, dirs):
        prev = self.prev
        if 'esq' in dirs and 'esq' not in prev:
            self.vh = -1
        if 'dir' in dirs and 'dir' not in prev:
            self.vh = 1
        if 'cima' in dirs and 'cima' not in prev:
            self.vv = -1
        if 'baixo' in dirs and 'baixo' not in prev:
            self.vv = 1
        if self.vh == -1 and 'esq' not in dirs:
            self.vh = 1 if 'dir' in dirs else 0
        if self.vh == 1 and 'dir' not in dirs:
            self.vh = -1 if 'esq' in dirs else 0
        if self.vv == -1 and 'cima' not in dirs:
            self.vv = 1 if 'baixo' in dirs else 0
        if self.vv == 1 and 'baixo' not in dirs:
            self.vv = -1 if 'cima' in dirs else 0
        if self.vh == 0:
            self.vh = 1 if 'dir' in dirs else \
                -1 if 'esq' in dirs else 0
        if self.vv == 0:
            self.vv = 1 if 'baixo' in dirs else \
                -1 if 'cima' in dirs else 0
        self.prev = set(dirs)
        limpas = set()
        if self.vh == -1:
            limpas.add('esq')
        if self.vh == 1:
            limpas.add('dir')
        if self.vv == -1:
            limpas.add('cima')
        if self.vv == 1:
            limpas.add('baixo')
        return limpas


# ---------- versao ----------
confere('versao 0.161.3 code 223',
        'versionCode = 223' in GRADLE
        and 'versionName = "0.161.3"' in GRADLE
        and 'VERSAO_JOGO = "0.161.3"' in KT)
confere('README 0.161.3 no topo',
        '**0.161.3 (DECISÕES DO GUIGO' in README)

# ---------- sequencias: ultima vence, soltar volta ----------
c = Canal()
confere('esq vale', c.resolver({'esq'}) == {'esq'})
confere('dir apertada depois vence',
        c.resolver({'esq', 'dir'}) == {'dir'})
confere('soltar dir: esq reassume',
        c.resolver({'esq'}) == {'esq'})
confere('dir vence outra vez',
        c.resolver({'esq', 'dir'}) == {'dir'})
confere('soltar tudo neutro', c.resolver(set()) == set())
c = Canal()
confere('cima vale', c.resolver({'cima'}) == {'cima'})
confere('baixo depois vence (agacha, nao pula)',
        c.resolver({'cima', 'baixo'}) == {'baixo'})
confere('soltar baixo: cima reassume',
        c.resolver({'cima'}) == {'cima'})
c = Canal()
confere('mesmo quadro: dir/baixo vencem',
        c.resolver(set(DIRS)) == {'dir', 'baixo'})
confere('diagonal baixo+tras intacta',
        Canal().resolver({'esq', 'baixo'})
        == {'esq', 'baixo'})
confere('diagonal cima+frente intacta',
        Canal().resolver({'dir', 'cima'})
        == {'dir', 'cima'})
ok = True
for n in range(5):
    for combo in itertools.combinations(DIRS, n):
        limpo = Canal().resolver(set(combo))
        if {'esq', 'dir'} <= limpo or \
                {'cima', 'baixo'} <= limpo:
            ok = False
confere('nenhum combo resolve com opostos', ok)


# ---------- walk-block impossivel ----------
def estado(bruto_seq, dir_oponente):
    canal = Canal()
    limpo = set()
    for bruto in bruto_seq:
        limpo = canal.resolver(bruto)
    andando = -1 if 'esq' in limpo else \
        1 if 'dir' in limpo else 0
    tras = (dir_oponente == 1 and 'esq' in limpo) or \
        (dir_oponente == -1 and 'dir' in limpo)
    return andando, tras


confere('segura tras, aperta frente: anda sem defender',
        estado([{'esq'}, {'esq', 'dir'}], 1) == (1, False))
confere('solta frente: defende de novo',
        estado([{'esq'}, {'esq', 'dir'}, {'esq'}], 1)
        == (-1, True))
confere('espelhado: tras ultima vence sem defender andando',
        estado([{'dir'}, {'dir', 'esq'}], -1) == (-1, False))


# ---------- bordas: dash/pulo/hop/mash ----------
class Entrada:
    """Espelho das bordas da entradaLutador (bruto)."""

    def __init__(self):
        self.canal = Canal()
        self.prev = set()
        self.ultimo_dir = 0
        self.ultimo_t = -1.0
        self.dashes = []
        self.pulos = 0
        self.cortes_hop = 0
        self.mash = 0

    def tick(self, bruto, dt=1 / 60):
        limpo = self.canal.resolver(bruto)
        for d in DIRS:
            if d in bruto and d not in self.prev:
                self.mash += 1
        if self.ultimo_t > 0:
            self.ultimo_t -= dt
        apertou = 0
        if 'esq' in limpo and 'esq' in bruto \
                and 'esq' not in self.prev:
            apertou = -1
        elif 'dir' in limpo and 'dir' in bruto \
                and 'dir' not in self.prev:
            apertou = 1
        if apertou:
            if self.ultimo_dir == apertou \
                    and self.ultimo_t > 0:
                self.dashes.append(apertou)
                self.ultimo_dir = 0
                self.ultimo_t = -1.0
            else:
                self.ultimo_dir = apertou
                self.ultimo_t = 0.32
        if 'cima' in limpo and 'cima' in bruto \
                and 'cima' not in self.prev:
            self.pulos += 1
        if 'cima' not in bruto and 'cima' in self.prev:
            self.cortes_hop += 1
        self.prev = set(bruto)


e = Entrada()
for bruto in ({'dir'}, set(), {'dir'}):
    e.tick(bruto)
confere('dash toque duplo normal', e.dashes == [1])
e = Entrada()
for bruto in ({'esq'}, {'esq', 'dir'}, {'esq'},
              {'esq', 'dir'}):
    e.tick(bruto)
confere('dash na ultima apertada com oposto segurado',
        e.dashes == [1], f'dashes={e.dashes}')
e = Entrada()
for bruto in ({'dir'}, {'dir', 'esq'}, {'dir'}):
    e.tick(bruto)
confere('soltar vencedora nao re-dispara dash',
        e.dashes == [], f'dashes={e.dashes}')
e = Entrada()
for bruto in ({'baixo'}, {'baixo', 'cima'},
              {'baixo'}, set(), {'cima'}):
    e.tick(bruto)
confere('cima ultima pula, sem pulo fantasma',
        e.pulos == 2, f'pulos={e.pulos}')
e = Entrada()
for bruto in ({'cima'}, {'cima', 'baixo'},
              {'cima'}, set()):
    e.tick(bruto)
confere('baixo nao corta hop, soltar cima corta',
        e.cortes_hop == 1 and e.pulos == 1)
e = Entrada()
for bruto in ({'esq'}, {'esq', 'dir'}, {'esq'},
              {'esq', 'dir'}, {'esq'}):
    e.tick(bruto)
confere('mash 1 por aperto novo, sem farm',
        e.mash == 3, f'mash={e.mash}')


# ---------- idade da guarda sem farm (bruto) ----------
def idade_guarda(sequencia_bruta, dir_oponente=1):
    idade = 999
    for bruto in sequencia_bruta:
        tras_bruto = (dir_oponente == 1
                      and 'esq' in bruto) or \
            (dir_oponente == -1 and 'dir' in bruto)
        if tras_bruto:
            idade = 1 if idade >= 999 \
                else min(999, idade + 1)
        else:
            idade = 999
    return idade


seq = [{'esq'}] * 30 + [{'esq', 'dir'}] * 2 + [{'esq'}]
confere('oposto nao renova defesa perfeita',
        idade_guarda(seq) == 33)
seq = [{'esq'}] * 30 + [set()] + [{'esq'}] * 3
confere('soltar e re-apertar tras renova',
        idade_guarda(seq) == 3)


# ---------- tipo do especial pelo resolvido ----------
def tipo_especial(sequencia, virado=1):
    canal = Canal()
    apert = set()
    for bruto in sequencia:
        apert = canal.resolver(bruto)
    if 'cima' in apert:
        return 6
    if 'baixo' in apert:
        return 5
    if (virado == 1 and 'dir' in apert) or \
            (virado == -1 and 'esq' in apert):
        return 7
    if (virado == 1 and 'esq' in apert) or \
            (virado == -1 and 'dir' in apert):
        return 8
    return 3


confere('cima depois de baixo = unico (6)',
        tipo_especial([{'baixo'}, {'baixo', 'cima'}]) == 6)
confere('baixo depois de cima = forte (5)',
        tipo_especial([{'cima'}, {'cima', 'baixo'}]) == 5)
confere('frente depois de tras = direcional frente (7)',
        tipo_especial([{'esq'}, {'esq', 'dir'}]) == 7)
confere('tras depois de frente = direcional tras (8)',
        tipo_especial([{'dir'}, {'dir', 'esq'}]) == 8)
confere('neutro = normal (3)',
        tipo_especial([set()]) == 3)


# ---------- leitor do SUPER pelo resolvido ----------
def leitor_super(sequencia, virado=1):
    canal = Canal()
    passo = 0
    pronto = False
    for bruto in sequencia:
        limpo = canal.resolver(bruto)
        frente = (virado == 1 and 'dir' in limpo) \
            or (virado == -1 and 'esq' in limpo)
        tras = (virado == 1 and 'esq' in limpo) \
            or (virado == -1 and 'dir' in limpo)
        if tras and 'baixo' not in limpo:
            passo = 0
        if 'cima' in limpo:
            passo = 0
        if passo == 0:
            if 'baixo' in limpo and not frente:
                passo = 1
        elif passo == 1:
            if frente:
                passo = 2
        elif passo == 2:
            if 'baixo' in limpo and not frente:
                passo = 3
        elif passo == 3:
            if frente:
                passo = 0
                pronto = True
    return pronto


confere('comando super normal intacto',
        leitor_super([{'baixo'}, {'baixo', 'dir'},
                      {'baixo'}, {'baixo', 'dir'}]))
confere('comando com tras segurada: frente ultima avanca',
        leitor_super([{'baixo', 'esq'},
                      {'baixo', 'esq', 'dir'},
                      {'baixo', 'esq'},
                      {'baixo', 'esq', 'dir'}]))


# ---------- fontes unidas / PvP / sequencia ----------
def recalcular(canal, dedos, teclas, analogico):
    bruta = set()
    for d in dedos:
        bruta |= d
    bruta |= teclas
    bruta |= analogico
    return bruta, canal.resolver(bruta)


canal = Canal()
bruta, limpa = recalcular(canal, [{'esq'}], set(), set())
confere('dedo esq vale', limpa == {'esq'})
bruta, limpa = recalcular(canal, [{'esq'}, {'dir'}],
                           set(), set())
confere('segundo dedo dir vence, bruta guarda os dois',
        limpa == {'dir'} and bruta == {'esq', 'dir'})
bruta, limpa = recalcular(canal, [{'esq'}], set(), set())
confere('soltar segundo dedo: esq reassume',
        limpa == {'esq'})


def bits(dirs):
    b = 0
    if 'esq' in dirs:
        b |= 1
    if 'dir' in dirs:
        b |= 2
    if 'cima' in dirs:
        b |= 4
    if 'baixo' in dirs:
        b |= 8
    return b


confere('bits PvP novos nunca opostos',
        bits(Canal().resolver({'esq', 'dir', 'baixo'}))
        == 2 | 8)
confere('gravacao nova nunca salva oposto',
        all(not ({'esq', 'dir'} <= Canal().resolver(set(c)))
            and not ({'cima', 'baixo'}
                     <= Canal().resolver(set(c)))
            for c in itertools.chain.from_iterable(
                itertools.combinations(DIRS, n)
                for n in range(5))))

# ---------- asserts na fonte ----------
trechos = [
    ('funcao resolverDirecoesSocd',
     'private fun resolverDirecoesSocd('),
    ('canal local', 'private val socdLocal = EstadoEntrada()'),
    ('bruta local guardada',
     'private val direcoesBrutasLocais'),
    ('entrada resolve canal',
     'val limpas = resolverDirecoesSocd(dirs, estado)'),
    ('mash borda bruta',
     'if (brutaEsq && !estado.prevEsq) mashTontura(l)'),
    ('dash borda bruta ativa',
     'esq && brutaEsq && !estado.prevEsq -> -1'),
    ('prev guarda bruto', 'estado.prevEsq = brutaEsq'),
    ('super le limpas', 'atualizarLeitorSuper(l, limpas, dt)'),
    ('menu repeticao vencedora',
     'if (dir != null && dir in apertados &&'),
    ('idade guarda tras bruto campo',
     'var segurandoTrasBruto = false'),
    ('COMANDOS ensina SOCD novo',
     'vale a ÚLTIMA direção apertada'),
    ('changelog 0.161.3', 'Mobile 0.161.3 (DECISOES DO GUIGO'),
]
for nome, trecho in trechos:
    confere(f'fonte: {nome}', trecho in KT)
confere('brutas passadas 2x',
        KT.count('dirsBrutas = direcoesBrutasLocais') == 2)
confere('sem limparDirecoesSocd no codigo',
        KT.count('limparDirecoesSocd') == 1)
confere('super canonico intacto', '24.336' in KT)

print()
if falhas:
    print(f'{len(falhas)} FALHA(S) de {total}: '
          + ', '.join(falhas))
    raise SystemExit(1)
print(f'TODOS OS {total} TESTES PASSARAM')
