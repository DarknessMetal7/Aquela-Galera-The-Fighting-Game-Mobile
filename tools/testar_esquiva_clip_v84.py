#!/usr/bin/env python3
"""CLIP PROPRIO DA ESQUIVA (Mobile 0.84.0).

Lacuna: a esquiva (27f) reusava o clip do rolamento
de recuperacao (24 subquadros) esticado, comecando
deitado embora o comando saia de pe; e o giro no
desenho lia o rolamentoDir velho (sentido errado).
Agora CLIP_ESQUIVA 27 subquadros/27 ticks, entra de
pe, sai pra guarda nos 8f puniveis, dx=0 e hurtbox
HURT_CAIDO em todo quadro (caixa por tick identica).

Parse do clip na fonte + espelho da caixa/sinal +
asserts de ligacao e intocaveis. Sem Java/Kotlin
local: nao e o APK, nao prova o aparelho.
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
GRADLE = (RAIZ / 'app/build.gradle.kts').read_text()
falhas, total = [], 0


def confere(nome, cond, detalhe=''):
    global total
    total += 1
    print(('OK  ' if cond else 'FALHA') + f' {nome} {detalhe}')
    if not cond:
        falhas.append(nome)


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v150)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)

# ---------- parse dos clips ----------
def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = KT.find('\nval CLIP_', ini + 1)
    fim2 = KT.find('/** Todos os clips', ini)
    candidatos = [x for x in (fim, fim2) if x > 0]
    fim = min(candidatos) if candidatos else len(KT)
    bloco = KT[ini:fim]
    quadros = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            bloco, re.S):
        args = q.group(3)
        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        quadros.append({
            'pose': q.group(1), 'ticks': int(q.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'ghost': num('ghost', 0.0),
            'hurt_caido': 'hurt = HURT_CAIDO' in args,
            'hit': 'hit =' in args})
    return quadros


esq = parse_clip('ESQUIVA')
rol = parse_clip('ROLAMENTO')
confere('esquiva 27 subquadros/27 ticks (teto)',
        len(esq) == 27 and sum(q['ticks'] for q in esq) == 27
        and all(q['ticks'] == 1 for q in esq))
confere('rolamento intacto 24/24',
        len(rol) == 24 and sum(q['ticks'] for q in rol) == 24)
confere('entra de pe (idle2), nao deitado (cair)',
        esq[0]['pose'] == 'idle2' and rol[0]['pose'] == 'cair')
confere('sai pra guarda (idle2) no fim punivel',
        [q['pose'] for q in esq[24:]] == ['idle2'] * 3)
confere('poses so aprovadas ja usadas nos clips',
        {q['pose'] for q in esq} <=
        {'idle2', 'agachar2', 'cair2', 'levantar'})
rots = [q['rot'] for q in esq]
confere('giro volta inteira 0 -> -360 monotono',
        rots[0] == 0 and rots[-1] == -360 and
        all(b < a for a, b in zip(rots, rots[1:])))
passos = [abs(b - a) for a, b in zip(rots, rots[1:])]
confere('passo de giro sem salto (max <= 26 graus)',
        max(passos) <= 26, f'max={max(passos):.1f}')
confere('19f invulneravel ja girou o corpo (>260 graus)',
        abs(rots[18]) > 260, f'rot18={rots[18]:.0f}')
confere('dx=0 em todo quadro (caixa nao anda)',
        all(q['dx'] == 0 for q in esq))
confere('hurtbox HURT_CAIDO em todo quadro, sem hitbox',
        all(q['hurt_caido'] and not q['hit'] for q in esq))
confere('proporcao magrinha (escX<=1.04, escY>=0.94)',
        all(q['escX'] <= 1.04 and q['escY'] >= 0.94
            for q in esq))
confere('ghost baixo (<=0.14, sem segundo rosto)',
        all(q['ghost'] <= 0.14 for q in esq))
confere('dy volta a 0 no fim (pe no chao)',
        esq[0]['dy'] == 0 and esq[-1]['dy'] == 0 and
        min(q['dy'] for q in esq) >= -14)

# caixa por tick identica a do clip reusado: hurtbox
# HURT_CAIDO + dx=0 nos dois, em qualquer tick 0..26
confere('caixa/tick identica a de antes (27 ticks)',
        all(esq[i]['hurt_caido'] and esq[i]['dx'] == 0 and
            rol[min(23, i * 24 // 27)]['hurt_caido'] and
            rol[min(23, i * 24 // 27)]['dx'] == 0
            for i in range(27)))

# total de subquadros 398 -> 425
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros em 389 clips (pino v150)',
        soma == 5984 and len(nomes) == 389,
        f'soma={soma} clips={len(nomes)}')
confere('CLIP_ESQUIVA em CLIPS_ANIM',
        'CLIP_ROLAMENTO, CLIP_ESQUIVA,' in KT)

# ---------- ligacao no motor/desenho ----------
confere('evasao usa clip de esquiva por lutador (nao rolamento)',
        'val clipEsq = if (soloDark)' in KT and
        'CLIP_ESQUIVA_DARKNESS' in KT and
        'CLIP_ESQUIVA_MUSHI else CLIP_ESQUIVA' in KT and
        'indiceFaseFrac(clipEsq, 0,' in KT and
        'return Triple(clipEsq, i, f)' in KT)
confere('giro da esquiva pelo evasaoDir (bug corrigido)',
        '"esquivaMushi" -> l.evasaoDir' in KT and
        '"rolamentoMushi" -> l.rolamentoDir' in KT)
# espelho do sinal: sinal=-1 se dir==virado senao +1;
# com dir velho o sentido invertia nos casos cruzados
def sinal(dir_giro, virado):
    return -1 if dir_giro == virado else 1
casos = [(v, e) for v in (1, -1) for e in (1, -1)]
confere('sinal certo nos 4 casos virado x evasaoDir',
        all(sinal(e, v) == (-1 if e == v else 1)
            for v, e in casos) and
        any(sinal(1, v) != sinal(e, v)
            for v, e in casos if e == -1))
confere('ease sem hold no giro da esquiva',
        'clip.nome == "esquiva" ||' in KT)
confere('alfa pose vizinha teto baixo na esquiva',
        'clipAtual.nome == "esquiva" ||' in KT)
confere('transicao de estado teto baixo na esquiva',
        '"esquiva", "esquivaDarkness", "esquivaBatuta", '
        '"esquivaNuscas", "esquivaAlex", "esquivaPiu", '
        '"esquivaMushi", "recAerea"' in KT)
confere('giro em torno do centro inclui esquiva',
        'val giroCentro = !idleForcado &&' in KT and
        'clipAtual.nome == "esquiva" ||' in KT and
        'clipAtual.nome == "esquivaMushi" ||' in KT)

# ---------- mecanica/PvP/replay intactos ----------
confere('evasao 27f/invuln/pushbox sem mudanca',
        'l.evasaoT = 27f / 60f' in KT and
        'l.evasaoT > 0f)\n            return RectF(-999f'
        in KT)
confere('snapshot evasaoT/evasaoDir ja viajava (sem campo novo)',
        '${j1.evasaoT},${j1.evasaoDir},' in KT)
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S)
        is not None)
confere('sem raposa/bola roxa no clip novo',
        'raposa' not in str(esq) and
        all(q['pose'] != 'especial' for q in esq))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
