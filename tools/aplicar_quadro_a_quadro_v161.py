#!/usr/bin/env python3
"""QUADRO A QUADRO V161 (Mobile 0.161.0).

Liga quadros DISTINTOS ja aprovados/existentes (nenhuma midia
nova, nenhum PNG alterado) nos clips onde a auditoria achou
reuso longo da mesma pose:

- agachar/descer/subir: agachar3 (agachar fundo da folha
  corpo2) no meio/fim/inicio, fator 0,873 ~ agachar 0,875;
- levantar: cair6 (ajoelhado) entre cair5 e levantar --
  nos seis cair6 e byte-identico a levantar (sem ganho
  visual, so liga o asset orfao); no Sombra e distinto;
- idle Darkness/Batuta: idle3 no pico da respiracao
  (Sombra NAO: idle3 dele e agachado de garra, nao idle);
- golpes baixos/rasteiras: agachar3 na antecipacao e na
  recuperacao (nunca no ativo com hitbox), escY compensado
  por 0,914/0,873 pra altura desenhada nao saltar;
- golpes aereos: pular (encolhido) na antecipacao e
  pular6 (guarda) na recuperacao, nunca no ativo, escY
  compensado pela razao de fatorPose.

Ticks, dx/dy, rot, smear, ghost, hurt e hit de cada
QuadroAnim ficam EXATAMENTE iguais; so a pose (e o escY
compensador onde o fatorPose muda) troca. Timing, dano,
hitboxes, gameplay, save/PvP/replay intactos.
Honestidade: intermediarios sao quadros aprovados ja
existentes religados; subquadros repetidos seguem
derivados por transformacao de codigo. Nao e desenho a
mao quadro a quadro padrao KOF 2002.
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = RAIZ / ('app/src/main/java/br/com/darknessmetal7/'
             'guigofighters/MainActivity.kt')

# clip -> {indice: (pose_esperada, pose_nova, fator_escY)}
REGRAS = {}


def regra(clips, indices, de, para, fator=1.0):
    for c in clips:
        for i in indices:
            REGRAS.setdefault(c, {})[i] = (de, para, fator)


SUF = ['', '_DARKNESS', '_SOMBRA', '_BATUTA', '_NUSCAS',
       '_ALEX', '_PIU', '_MUSHI']
regra([f'CLIP_AGACHAR{s}' for s in SUF], [6, 7, 8],
      'agachar', 'agachar3')
regra([f'CLIP_DESCER{s}' for s in SUF], [6, 7],
      'agachar', 'agachar3')
regra([f'CLIP_SUBIR{s}' for s in SUF], [0, 1],
      'agachar', 'agachar3')
regra([f'CLIP_LEVANTAR{s}' for s in SUF], [6, 7, 8, 9],
      'levantar', 'cair6')
regra(['CLIP_IDLE_DARKNESS'], [7, 8, 35, 36],
      'idle2', 'idle3')
regra(['CLIP_IDLE_BATUTA'], [11, 12, 13, 14, 34, 35],
      'idle2', 'idle3')

BAIXOS_16 = ['CLIP_GARRA_BAIXA', 'CLIP_BATUTA_SOCO_BAIXO',
             'CLIP_NUSCAS_SOCO_BAIXO', 'CLIP_ALEX_SOCO_BAIXO']
BAIXOS_18 = ['CLIP_GARRA_RASTEIRA', 'CLIP_BATUTA_RASTEIRA',
             'CLIP_NUSCAS_RASTEIRA', 'CLIP_ALEX_RASTEIRA',
             'CLIP_PIU_RASTEIRA', 'CLIP_MUSHI_RASTEIRA_JUDO']
F_AGACHAR3 = 0.914 / 0.873
regra(BAIXOS_16, [2, 3, 12, 13], 'agachar2', 'agachar3',
      F_AGACHAR3)
regra(BAIXOS_18, [2, 3, 13, 14], 'agachar2', 'agachar3',
      F_AGACHAR3)

AEREOS_16 = ['CLIP_BATUTA_SOCO_AEREO',
             'CLIP_NUSCAS_SOCO_AEREO',
             'CLIP_ALEX_SOCO_AEREO', 'CLIP_PIU_SOCO_AEREO',
             'CLIP_MUSHI_PALMA_AEREA']
AEREOS_18 = ['CLIP_BATUTA_CHUTE_AEREO',
             'CLIP_NUSCAS_CHUTE_AEREO',
             'CLIP_ALEX_CHUTE_AEREO',
             'CLIP_PIU_CHUTE_AEREO',
             'CLIP_MUSHI_CHUTE_AEREO']
regra(AEREOS_16 + AEREOS_18, [1, 2], 'pular2', 'pular',
      0.986 / 0.939)
regra(AEREOS_16, [12, 13], 'pular2', 'pular6',
      0.986 / 0.973)
regra(AEREOS_18, [14, 15], 'pular2', 'pular6',
      0.986 / 0.973)


def quadros(body):
    """(inicio, fim, pose) de cada QuadroAnim, parenteses
    balanceados (CaixaAnim aninhada)."""
    out = []
    for m in re.finditer(r'QuadroAnim\("([^"]+)",\s*\d+', body):
        i = body.find('(', m.start())
        prof, j = 0, i
        while j < len(body):
            if body[j] == '(':
                prof += 1
            elif body[j] == ')':
                prof -= 1
                if prof == 0:
                    break
            j += 1
        out.append((m.start(), j + 1, m.group(1)))
    return out


def aplicar(src):
    total = 0
    # processa de tras pra frente pra nao invalidar offsets
    clips = list(re.finditer(
        r'val (CLIP_\w+) by lazy \{ ClipAnim\("(\w+)"', src))
    for idx in range(len(clips) - 1, -1, -1):
        m = clips[idx]
        nome = m.group(1)
        if nome not in REGRAS:
            continue
        ini = m.start()
        fim = (clips[idx + 1].start()
               if idx + 1 < len(clips) else len(src))
        body = src[ini:fim]
        qs = quadros(body)
        for qi in sorted(REGRAS[nome], reverse=True):
            de, para, fator = REGRAS[nome][qi]
            s, e, pose = qs[qi]
            seg = body[s:e]
            assert pose == de, (nome, qi, pose, de)
            assert 'hit =' not in seg, (nome, qi, 'ativo!')
            novo = seg.replace(f'QuadroAnim("{de}"',
                               f'QuadroAnim("{para}"', 1)
            if fator != 1.0:
                me = re.search(r'escY = ([\d.]+)f', novo)
                if me:
                    v = float(me.group(1)) * fator
                    novo = (novo[:me.start()]
                            + f'escY = {v:.4f}f'
                            + novo[me.end():])
                else:
                    novo = re.sub(
                        r'(QuadroAnim\("[^"]+", \d+)',
                        rf'\1, escY = {fator:.4f}f',
                        novo, count=1)
            body = body[:s] + novo + body[e:]
            total += 1
        src = src[:ini] + body + src[fim:]
    return src, total


if __name__ == '__main__':
    src = KT.read_text()
    novo, total = aplicar(src)
    esperado = sum(len(v) for v in REGRAS.values())
    print(f'quadros religados: {total} (esperado {esperado})')
    assert total == esperado == 178
    if novo != src:
        KT.write_text(novo)
        print('MainActivity.kt atualizado')
    else:
        print('sem mudanca (ja aplicado?)')
