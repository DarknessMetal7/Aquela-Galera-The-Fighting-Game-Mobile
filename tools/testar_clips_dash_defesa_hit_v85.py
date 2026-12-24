#!/usr/bin/env python3
"""CLIPS PROPRIOS DASH TRAS/DEFESA AGACHADA/HIT AEREO
(Mobile 0.85.0).

Eram as 3 lacunas de animacao nomeadas na 0.84.0:
dash tras reusava o CLIP_ANDAR ao contrario, defesa
agachada desenhava a guarda em pe e hit aereo
reusava o apanhar de chao (saida pra guarda em pe
ainda no ar). Agora CLIP_DASH_TRAS (12 subquadros,
teto do dash tras mais longo), CLIP_BLOQUEAR_
AGACHADO (13, dx/hurt 1:1 do bloquear) e CLIP_
APANHAR_AEREO (17, dx/hurt 1:1 do apanhar); dash
tras mantem a hurtbox do andar via caixaHurtMundo.
Caixa por tick/frame data/PvP/replay intactos.

Parse dos clips na fonte + espelho das copias 1:1 +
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


confere('versao 0.154.0 code 213 (pino v154) (pino v153) (pino v152) (pino v151) (pino v149) (pino v148) (pino v147) (pino v146) (pino v145) (pino v144) (pino v143) (pino v142) (pino v141) (pino v140) (pino v139) (pino v137) (pino v136) (pino v135) (pino v134) (pino v131) (pino v130) (pino v129) (pino v128) (pino v126) (pino v125) (pino v124) (pino v123) (pino v122) (pino v121) (pino v119) (pino v118) (pino v117) (pino v116) (pino v115) (pino v114) (pino v113) (pino v112) (pino v111) (pino v110) (pino v109) (pino v108) (pino v107) (pino v106) (pino v105) (pino v104) (pino v103) (pino v102) (pino v101) (pino v100) (pino v99) (pino v98) (pino v97) (pino v132) (pino atualizado) (pino atualizado)',
        'versionCode = 213' in GRADLE and
        'versionName = "0.154.0"' in GRADLE and
        'VERSAO_JOGO = "0.154.0"' in KT)


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    quadros = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            KT[ini:fim], re.S):
        args = q.group(3)

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        hurt = re.search(r'hurt = ([^)]+(?:\([^)]*\))?)', args)
        h = hurt.group(1).strip() if hurt else None
        if h and h.count('(') > h.count(')'):
            h += ')'
        quadros.append({
            'pose': q.group(1), 'ticks': int(q.group(2)),
            'dx': num('dx', 0.0), 'dy': num('dy', 0.0),
            'escX': num('escX', 1.0), 'escY': num('escY', 1.0),
            'rot': num('rot', 0.0), 'ghost': num('ghost', 0.0),
            'hurt': h, 'hit': 'hit =' in args})
    return quadros


dash = parse_clip('DASH_TRAS')
defag = parse_clip('BLOQUEAR_AGACHADO')
hita = parse_clip('APANHAR_AEREO')
andar = parse_clip('ANDAR')
bloq = parse_clip('BLOQUEAR')
apan = parse_clip('APANHAR')

# ---------- dash tras ----------
confere('dash tras 12 subquadros/12 ticks (teto 0,20s)',
        len(dash) == 12 and sum(q['ticks'] for q in dash) == 12
        and all(q['ticks'] == 1 for q in dash))
confere('dash tras mais longo e 0,20s = 12f (Batuta)',
        '1.85f, 0.17f, 0.20f, 0.09f' in KT)
confere('dash tras entra/sai na guarda (idle2)',
        dash[0]['pose'] == 'idle2' and
        dash[-1]['pose'] == 'idle2')
confere('dash tras salta (dy topo -16, pousa dy=0)',
        min(q['dy'] for q in dash) == -16 and
        dash[0]['dy'] == 0 and dash[-1]['dy'] == 0)
confere('dash tras inclina pra tras no voo (rot -8)',
        min(q['rot'] for q in dash) == -8 and
        dash[0]['rot'] == 0 and dash[-1]['rot'] == 0)
confere('dash tras dx=0 e sem hitbox (igual andar)',
        all(q['dx'] == 0 and not q['hit'] for q in dash) and
        all(q['dx'] == 0 for q in andar))
confere('dash tras poses so aprovadas',
        {q['pose'] for q in dash} <=
        {'idle2', 'agachar2', 'levantar', 'cair3', 'pular4'})  # corpo v150
confere('dash tras selecao pelo dashTrasT do estilo',
        'CLIP_DASH_TRAS_DARKNESS else if (soloBatuta)' in KT and
        'estiloMecanica(l.def).dashTrasT' in KT and
        'l.dashDir != l.virado' in KT)
confere('dash tras hurtbox = andar pela fase (caixa intacta)',
        '"dashTras", "dashTrasDarkness", "dashTrasBatuta", "dashTrasNuscas", "dashTrasAlex", "dashTrasPiu", "dashTrasMushi" -> CLIP_ANDAR.quadros[' in KT and
        'indicePassoFrac(CLIP_ANDAR,' in KT)

# ---------- defesa agachada ----------
confere('defesa agachada 13/13 igual bloquear',
        len(defag) == 13 and len(bloq) == 13 and
        sum(q['ticks'] for q in defag) == 13)
confere('defesa agachada dx/hurt/ghost/escY/rot 1:1',
        all(a['dx'] == b['dx'] and a['hurt'] == b['hurt'] and
            a['ghost'] == b['ghost'] and
            a['escY'] == b['escY'] and a['rot'] == b['rot']
            for a, b in zip(defag, bloq)))
confere('defesa agachada so pose baixa (agachar/agachar2)',
        {q['pose'] for q in defag} == {'agachar', 'agachar2'} and
        defag[0]['pose'] == 'agachar')
confere('defesa agachada sem hitbox',
        all(not q['hit'] for q in defag))
confere('defesa agachada selecao bloqueioT+defendendo',
        KT.count('l.agachado -> CLIP_BLOQUEAR_AGACHADO') == 2)  # v96

# ---------- hit aereo ----------
confere('hit aereo 17/17 igual apanhar',
        len(hita) == 17 and len(apan) == 17 and
        sum(q['ticks'] for q in hita) == 17)
confere('hit aereo dx/hurt/ghost/esc 1:1 do apanhar',
        all(a['dx'] == b['dx'] and a['hurt'] == b['hurt'] and
            a['ghost'] == b['ghost'] and
            a['escX'] == b['escX'] and a['escY'] == b['escY']
            for a, b in zip(hita, apan)))
confere('hit aereo snap igual, tomba e abre aereo',
        hita[0]['pose'] == 'hit4' and  # corpo v150
        hita[0]['rot'] == apan[0]['rot'] and
        hita[-1]['pose'] == 'pular6' and  # corpo v150
        apan[-1]['pose'] == 'idle2')
confere('hit aereo rot tomba (min < -15) e volta parcial',
        min(q['rot'] for q in hita) < -15 and
        -6 < hita[-1]['rot'] < -5)
confere('hit aereo dy arco (topo -10, fim -2)',
        min(q['dy'] for q in hita) == -10 and
        hita[-1]['dy'] == -2)
confere('hit aereo sem hitbox, poses aprovadas',
        all(not q['hit'] for q in hita) and
        {q['pose'] for q in hita} <=
        {'hit4', 'cair3', 'cair2', 'cair4', 'pular4',
         'pular5', 'pular6'})  # corpo v150
confere('hit aereo selecao so no ar (chao intacto)',
        '!l.noChao() -> CLIP_APANHAR_AEREO' in KT and
        'else -> CLIP_APANHAR' in KT)

# ---------- geral ----------
nomes = re.findall(r'val CLIP_(\w+) = ClipAnim', KT)
soma = sum(len(parse_clip(n)) for n in nomes)
confere('total 5984 subquadros (pino v121), 389 clips', soma == 5984,
        f'soma={soma} clips={len(nomes)}')
confere('clips novos em CLIPS_ANIM',
        'CLIP_REC_AEREA, CLIP_DASH_TRAS,' in KT and
        'CLIP_BLOQUEAR_AGACHADO, CLIP_APANHAR_AEREO,' in KT)
confere('proporcao magrinha nos 3 clips',
        all(q['escX'] <= 1.02 and q['escY'] >= 0.97
            for q in dash + defag + hita))
confere('ghost baixo nos 3 clips (<=0.16)',
        all(q['ghost'] <= 0.16 for q in dash + defag + hita))
confere('ease reacao cobre clips novos',
        KT.count('clip.nome == "apanharAereo"') == 2 and
        KT.count('clip.nome == "bloquearAgachado"') == 2 and
        'clip.nome == "dashTras" ||' in KT and
        'clip.nome == "dashFrenteDarkness" || clip.nome == "dashFrenteBatuta" || clip.nome == "dashFrenteNuscas" || clip.nome == "dashFrenteAlex" || clip.nome == "dashFrentePiu" || clip.nome == "dashFrenteMushi" -> 0.22f' in KT)
confere('alfa/snap/transicao cobrem clips novos',
        'clipAtual.nome == "apanharAereo"' in KT and
        'clipAtual.nome == "bloquearAgachado"' in KT and
        '"dashTras"' in KT.split('val reacao = setOf')[1][:300])
confere('snapshot ja levava os estados (sem campo novo)',
        'l.dashT = f(25)' in KT and 'l.dashDir = v[26]' in KT and
        'l.agachado = b(10)' in KT and
        'l.defendendo = b(11)' in KT and
        'l.hitstun = f(15)' in KT and 'l.bloqueioT = f(37)' in KT)
confere('super canonico 70 intacto',
        re.search(r'super.{0,80}70', KT, re.I | re.S) is not None)
confere('sem raposa/bola roxa nos clips novos',
        all(q['pose'] != 'especial'
            for q in dash + defag + hita))

print(f'\n{total - len(falhas)}/{total} verdes')
raise SystemExit(1 if falhas else 0)
