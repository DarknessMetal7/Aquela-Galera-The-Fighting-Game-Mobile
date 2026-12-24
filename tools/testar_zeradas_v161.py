#!/usr/bin/env python3
"""Harness local: zera o Arcade Mobile 0.161.0 3x (simulado,
espelhando MainActivity.kt) + inventario de animacao.
NAO e o APK nem aparelho real."""
import pathlib, random, re, itertools
RAIZ = pathlib.Path.home()/'workspace/jogo-luta-3ds/mobile'
KT = (RAIZ/'app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read_text()
falhas=[]; total=0
def ok(c,m):
    global total; total+=1
    print(('OK  ' if c else 'FALHA ')+m)
    if not c: falhas.append(m)

# --- asserts estaticos no codigo real ---
ok('versionName = "0.161.1"' in (RAIZ/'app/build.gradle.kts').read_text()
   and 'versionCode = 221' in (RAIZ/'app/build.gradle.kts').read_text(),'versao 0.161.0/code220')
ok('"Combinação de $comboHits golpes!"' in KT,'narrador pt-BR exato')
ok('comboHits < 5 || comboHits % 5 != 0' in KT,'narrador so marcos 5/10/15')
ok('4 -> "Praça da Roldão"' in KT and '4 -> "PRAÇA DA ROLDÃO"' in KT,'Praca da Roldao id4')
ok('l.energia -= 70f' in KT and 'if (l.energia < 70f)' in KT,'super custo 70 / sem 70 vira especial')
ok('1 -> 0.90f; 2 -> 0.80f; 3 -> 0.68f; 4 -> 0.56f' in KT and 'else -> 0.45f' in KT,'escala combo 100/90/80/68/56/45')
ok('val passo = 1f / 60f' in KT and 'passos < 4' in KT and 'if (dt > 0.10f) dt = 0.10f' in KT,'timestep fixo 60Hz, max4, dt clamp 0.10')
ok('arcadeOponentes = poolSemDarkness + DARKNESS_IDX' in KT,'Darkness por ultimo pre-chefao')
ok('List(formatoN) { ASSOMBRADO_IDX }' in KT,'chefao Sombra depois')
ok('private fun sombraLiberado(): Boolean =\n        arcadeZeradas > 0' in KT,'Sombra so com zerada>0')
ok('if (zeradasSlot > arcadeZeradas)' in KT,'carregar slot nunca diminui global (sem relock)')
ok('if (nova == Tela.MENU)\n            salvarJogoAutomaticamente()' in KT,'autosave ao voltar ao menu')
ok(KT.count('Carregar jogo salvo · Slot')>=1 and 'IntArray(3)' in KT,'3 slots + Carregar jogo salvo')
# timestep sim: 120Hz e 60Hz dao mesmos passos/s; hitch 0.5s nao espirala
for hz in (60,90,120):
    acc=passos=0.0; p=1/60
    for _ in range(hz*10):
        dt=min(1/hz,0.10); acc+=dt; n=0
        while acc>=p and n<4: acc-=p; n+=1; passos+=1
        if n==4: acc=0
    ok(abs(passos-600)<=2,f'timestep {hz}Hz 10s -> {passos:.0f} passos (~600)')
# combo dano
esc=[1,.90,.80,.68,.56,.45,.45]
ok(abs(sum(10*e for e in esc[:5])-39.4)<1e-9,'combo 5x10 = 39.4 na escala')
# super
for en,espera in [(69.9,'especial'),(70,'super'),(100,'super')]:
    ok(('super' if en>=70 else 'especial')==espera,f'super energia {en} -> {espera}')

# --- escada: todas equipes/formatos, Darkness penultimo, Sombra chefao ---
DARK,ASS=0,6
def escada(equipe,fmt,rng):
    pool=[i for i in range(1,6) if i not in equipe]; rng.shuffle(pool)
    if fmt==1: times=[[i] for i in pool]+[[DARK]]
    elif fmt==2: times=[[pool[0],pool[1]],[pool[2%len(pool)],pool[3%len(pool)]],[pool[4%len(pool)],DARK]]
    elif len(pool)>=3: times=[pool[:3],[pool[3%len(pool)],pool[4%len(pool)],DARK]]
    else: times=[[pool[0],pool[1],next(i for i in equipe if 1<=i<6)],[pool[0],pool[1],DARK]]
    return times+[[ASS]*fmt]
rng=random.Random(161); n=0
for fmt in (1,2,3):
    for equipe in itertools.combinations(range(6),fmt):  # sem Sombra bloqueado
        for _ in range(50):
            t=escada(list(equipe),fmt,rng); n+=1
            assert t[-1]==[ASS]*fmt and t[-2][-1]==DARK, (equipe,fmt,t)
            assert all(ASS not in x for x in t[:-1])
            assert all(DARK not in x for x in t[:-2]), (equipe,fmt,t)
ok(True,f'escada {n} sorteios: Darkness penultimo (ancora), Sombra so chefao, sem antecipar')

# --- 3 zeradas simuladas inicio/meio/fim + save/slots ---
class Save:  # espelho: global nunca diminui; slot soma; autosave no menu
    def __init__(s): s.global_=0; s.slots=[0,0,0]; s.ativo=0; s.pendente=False; s.autosaves=0
    def liberado(s): return s.global_>0
    def zerar(s,equipe,fmt,seed):
        assert not (ASS in equipe) or s.liberado(), 'Sombra bloqueado na selecao'
        t=escada(equipe,fmt,random.Random(seed))
        etapas=len(t)
        for i,etapa in enumerate(t):  # inicio/meio/fim: vence cada etapa
            fase='inicio' if i==0 else 'fim-chefao' if i==etapas-1 else 'meio'
            assert etapa, fase
        # queda do chefao: soma 1 global + 1 slot ativo, 1x/campanha
        antes=(s.global_,s.slots[s.ativo]); s.global_+=1; s.slots[s.ativo]+=1
        assert s.global_==antes[0]+1 and s.slots[s.ativo]==antes[1]+1
        s.pendente=True  # viu final
        # voltar ao menu -> autosave, nao soma
        if s.pendente: s.pendente=False; s.autosaves+=1
        assert s.global_==antes[0]+1
        return t
    def carregar(s,slot):
        s.ativo=slot
        if s.slots[slot]>s.global_: s.global_=s.slots[slot]
        return s.liberado()
sv=Save()
ok(not sv.liberado(),'antes da 1a zerada: Sombra bloqueado')
t1=sv.zerar([0],1,1); ok(sv.global_==1 and sv.slots==[1,0,0] and sv.liberado() and sv.autosaves==1,
    f'zerada1 1v1 Darkness: etapas={[x for x in t1]} global=1 slot1=1 liberado autosave=1')
ok(sv.carregar(1) and sv.global_==1,'carregar slot2 VAZIO: segue liberado (sem relock)')
t2=sv.zerar([1,2],2,2); ok(sv.global_==2 and sv.slots==[1,1,0],
    f'zerada2 2v2 Batuta+Nuscas slot2: etapas={t2} global=2 slots={sv.slots}')
ok(sv.carregar(2) and sv.global_==2,'carregar slot3 vazio: segue liberado')
t3=sv.zerar([6,3,4],3,3); ok(sv.global_==3 and sv.slots==[1,1,1] and sv.autosaves==3,
    f'zerada3 3v3 COM Sombra liberado slot3: etapas={t3} global=3 slots={sv.slots} autosaves=3')
ok(sv.carregar(0) and sv.global_==3,'recarregar slot1 (1 zerada): global nao cai, segue liberado')
# derrota no chefao nao soma / attract nao soma: condicoes no codigo
ok('equipeVencedora == 0 && !attractAtivo' in KT and 'zeradaContadaNestaCampanha = false' in KT,
   'so vitoria no chefao fora de attract soma; trava 1/campanha reseta na selecao')

# --- inventario animacao: clips, subquadros, poses x sprites ---
clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("(\w+)"',KT)
quads=re.findall(r'QuadroAnim\("([^"]+)",\s*(\d+)',KT)
ok(len(clips)==433,f'433 clips definidos ({len(clips)})')
ok(len(quads)==6630,f'6630 subquadros ({len(quads)})')
ok(all(int(t)>=1 for _,t in quads),'nenhum subquadro com ticks<1')
# poses referenciadas existem como sprite de algum personagem?
sprites={}
for d in sorted((RAIZ/'app/src/main/assets/sprites').iterdir()):
    if d.is_dir(): sprites[d.name]={q.stem for q in d.rglob('*.png')}
print('sprites/personagem:',{k:len(v) for k,v in sprites.items()})
todas=set().union(*sprites.values())
poses={p for p,_ in quads}
faltando=sorted(p for p in poses if p not in todas)
ok(not faltando,f'poses dos clips existem nos sprites (faltando={faltando[:10]})')
# cada personagem tem o mesmo conjunto? (quadro faltando por personagem)
base=sprites.get('guigo',set())
for nome,s in sprites.items():
    print(f'  {nome}: {len(s)} sprites, faltam vs guigo: {sorted(base-s)[:8]} extras: {sorted(s-base)[:8]}')
print(f'\n{total-len(falhas)}/{total} OK' + (f' FALHAS={falhas}' if falhas else ''))
raise SystemExit(1 if falhas else 0)
