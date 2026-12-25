import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/alex-video-2026-12-25/MainActivity-antes-0.227.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/alex-video-2026-12-25/sprites-a.json')))
pairs=[('a_idle','a_idle2'),('a_andar','a_andar2'),('a_correr','a_pular'),('a_pular','a_pular2'),
('a_idle2','a_agachar'),('a_idle','a_defender'),('a_soco_prep','a_soco'),('a_idle','a_soco'),
('a_chute_prep','a_chute'),('a_especial_prep','a_especial'),('a_super_prep','a_super'),
('a_apanhar','a_idle'),('a_cair','a_levantar'),('a_levantar','a_idle'),('a_entrada','a_idle'),
('a_taunt','a_idle'),('a_vitoria','a_idle'),('a_andar','a_correr'),('a_agachar','a_defender'),
('a_idle','a_corte_costas'),('a_soco','a_corte_costas'),('a_correr','a_corte_costas'),
('a_corte_costas','a_chute'),('a_idle2','a_entrada')]
blendmap={(a,b):f'a_b_{a[2:]}_{b[2:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def base_map(p,clip):
    if p.startswith('u_a_'):
        q=p[4:]
        if q.startswith('entrada'): return 'a_entrada'
        if q.startswith('taunt'): return 'a_taunt'
        if q.startswith('vitoria'): return 'a_vitoria'
        if q.startswith('max'): return 'a_super' if q[-2:] in('03','04') else 'a_super_prep'
        if q.startswith('derrota'): return 'a_cair'
        if q.startswith('impag'): return 'a_agachar'
        if q.startswith('imp'): return 'a_defender'
        if q.startswith('corte'): return 'a_corte_costas'
        if q.startswith('sumico'): return 'a_entrada'
        if q.startswith('rasteira'): return 'a_chute'
        if q.startswith('empurrao'): return 'a_soco'
        if q.startswith('forte'): return 'a_especial'
        if q.startswith('aereo'): return 'a_pular2'
        if q.startswith('baixo'): return 'a_agachar'
        if q.startswith('especial'): return 'a_especial'
        if q.startswith('chute'): return 'a_chute'
        if q.startswith('soco'): return 'a_soco'
        if q.startswith('idle'): return 'a_idle2' if q.endswith('02') else 'a_idle'
        if q.startswith('levantar'): return 'a_levantar'
        if q.startswith('cair'): return 'a_cair'
        if q.startswith('andartras'): return 'a_andar2'
        if q.startswith('correr') or q.startswith('dash') or q.startswith('rapido'): return 'a_correr'
        if q.startswith('pouso'): return 'a_agachar'
        if q.startswith('esquiva'): return 'a_pular2'
        if q.startswith('rolamento'): return 'a_cair'
        if q.startswith('tonto'): return 'a_apanhar'
        if q.startswith('virarag'): return 'a_agachar'
        if q.startswith('virar'): return 'a_idle2'
        if q.startswith('entrarag'): return 'a_agachar'
        if q.startswith('entrar'): return 'a_defender'
        if q.startswith('agachar'): return 'a_agachar'
        return 'a_idle'
    q=re.sub(r'^a_','',p); q=re.sub(r'v(15|25)$','',q)
    if q=='aponta': return 'a_taunt'
    if q=='corte': return 'a_corte_costas'
    if q=='sumico': return 'a_entrada'
    if 'especial' in q: return 'a_especial_prep' if 'especial2' in q else 'a_especial'
    if 'chute' in q: return 'a_chute_prep' if 'chute2' in q else 'a_chute'
    if 'soco' in q: return 'a_soco_prep' if 'soco2' in q else 'a_soco'
    if 'bloquear' in q: return 'a_defender'
    if 'agachar' in q: return 'a_agachar'
    if 'cair' in q: return 'a_cair'
    if 'levantar' in q: return 'a_levantar'
    if 'hit' in q or 'tonto' in q: return 'a_apanhar'
    if 'pular' in q: return 'a_pular2' if re.search(r'pular[456]',q) else 'a_pular'
    if 'correr' in q or 'dash' in q: return 'a_correr'
    if 'esquiva' in q: return 'a_pular2'
    if 'virar' in q: return 'a_idle2'
    if 'andar' in q: return 'a_andar2' if re.search(r'andar[246]',q) else 'a_andar'
    if 'taunt' in q: return 'a_taunt'
    if 'vitoria' in q: return 'a_vitoria'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_ALEX': return 'a_entrada'
        if clip=='CLIP_MAX_ALEX': return 'a_super_prep'
        if clip=='CLIP_VITORIA_ALEX': return 'a_vitoria'
        if clip=='CLIP_TAUNT_ALEX': return 'a_taunt'
        return 'a_idle2' if ('idle2' in q or 'idle3' in q) else 'a_idle'
    return 'a_idle'
def map_pose(p,clip):
    if p.startswith(('m_','t_')):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','soco','soco2','chute','chute2','especial','especial2','taunt','taunt2','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','a_aponta','a_corte','a_sumico']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=base_map(a,clip),base_map(b,clip)
                if A==B:
                    if A=='a_correr': return blend_name('a_correr','a_pular',frac if frac!=0.5 else 0.33)
                    if A=='a_andar': return blend_name('a_andar','a_andar2',frac if frac!=0.5 else 0.33)
                    if A=='a_andar2': return blend_name('a_andar','a_andar2',0.67)
                    if A=='a_corte_costas': return blend_name('a_idle','a_corte_costas',frac if frac!=0.5 else 0.33)
                    return A
                return blend_name(A,B,frac)
    return base_map(p,clip)
pat=re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
matches=list(pat.finditer(src))
changed=0; clips_changed=[]; out=[]; last=0; usados=set()
for i,mm in enumerate(matches):
    name=mm.group(1); start=mm.start(); end=matches[i+1].start() if i+1<len(matches) else len(src)
    seg=src[start:end]
    mEnd=re.search(r'\n(?=val |// |/\*|private |fun |class |object )',seg[50:])
    seg_end=50+mEnd.start()+1 if mEnd else len(seg)
    body=seg[:seg_end]
    if 'ALEX' in name:
        def rep(x):
            novo=map_pose(x.group(1),name); usados.add(novo)
            return f'QuadroAnim("{novo}"'
        newbody,n=re.subn(r'QuadroAnim\("([a-z0-9_]+)"',rep,body)
        assert re.sub(r'QuadroAnim\("[a-z0-9_]+"','QuadroAnim("X"',body)==re.sub(r'QuadroAnim\("[a-z0-9_]+"','QuadroAnim("X"',newbody),name
        if n: clips_changed.append((name,n)); changed+=n
        seg=newbody+seg[seg_end:]
    out.append(src[last:start]); out.append(seg); last=end
out.append(src[last:]); src=''.join(out)
print('clips remapeados',len(clips_changed),'quadros',changed)
print('poses usadas',len(usados),sorted(usados))
faltando=[u for u in usados if u not in sprites]
print('sem sprite/fator',faltando)
assert not faltando
entries='\n'.join(f'        "{n}" -> {sprites[n]["fator"]}f' for n in sprites)
marker='    private fun fatorPose(pose: String): Float = when (pose) {\n'
assert marker in src and '"a_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.227.0 Alex padrao video: 24 poses novas a_ + blends a_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
