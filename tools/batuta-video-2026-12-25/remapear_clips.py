import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/batuta-video-2026-12-25/MainActivity-antes-0.225.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/batuta-video-2026-12-25/sprites-v.json')))
pairs=[('v_idle','v_idle2'),('v_andar','v_andar2'),('v_correr','v_pular'),('v_pular','v_pular2'),
('v_idle2','v_agachar'),('v_idle','v_defender'),('v_soco_prep','v_soco'),('v_idle','v_soco'),
('v_chute_prep','v_chute'),('v_especial_prep','v_especial'),('v_super_prep','v_super'),
('v_apanhar','v_idle'),('v_cair','v_levantar'),('v_levantar','v_idle'),('v_entrada','v_idle'),
('v_taunt','v_idle'),('v_vitoria','v_idle'),('v_andar','v_correr'),('v_agachar','v_defender'),
('v_idle','v_ombrada'),('v_soco','v_ombrada'),('v_correr','v_ombrada')]
blendmap={(a,b):f'v_b_{a[2:]}_{b[2:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def base_map(p,clip):
    if p.startswith('u_b_'):
        q=p[4:]
        if q.startswith('entrada'): return 'v_entrada'
        if q.startswith('taunt'): return 'v_taunt'
        if q.startswith('vitoria'): return 'v_vitoria'
        if q.startswith('max'): return 'v_super' if q[-2:] in('03','04') else 'v_super_prep'
        if q.startswith('derrota'): return 'v_cair'
        if q.startswith('imp'): return 'v_especial'
        if q.startswith('ombrada'): return 'v_ombrada'
        if q.startswith('agarrao'): return 'v_soco'
        if q.startswith('empurrao'): return 'v_ombrada'
        if q.startswith('andartras'): return 'v_andar2'
        if q.startswith('aereo'): return 'v_pular2'
        if q.startswith('baixo'): return 'v_agachar'
        if q.startswith('rasteira'): return 'v_agachar'
        if q.startswith('chute'): return 'v_chute'
        if q.startswith('especial'): return 'v_especial'
        if q.startswith('idle'): return 'v_idle2' if q.endswith('02') else 'v_idle'
        if q.startswith('levantar'): return 'v_levantar'
        if q.startswith('cair'): return 'v_cair'
        if q.startswith('correr') or q.startswith('dash'): return 'v_correr'
        if q.startswith('pouso'): return 'v_agachar'
        if q.startswith('recuo'): return 'v_defender'
        if q.startswith('tonto'): return 'v_apanhar'
        if q.startswith('virar'): return 'v_idle2'
        if q.startswith('agachar'): return 'v_agachar'
        return 'v_idle'
    if p=='b_carga' or p.startswith('b_cargav'): return 'v_especial_prep'
    if p=='b_punho' or p.startswith('b_punhov'): return 'v_especial'
    if p=='b_retorno' or p.startswith('b_retornov'): return 'v_idle2'
    q=re.sub(r'^b_','',p); q=re.sub(r'v(15|25)$','',q)
    if 'especial' in q: return 'v_especial_prep' if 'especial2' in q else 'v_especial'
    if 'chute' in q: return 'v_chute_prep' if 'chute2' in q else 'v_chute'
    if 'soco' in q: return 'v_soco_prep' if 'soco2' in q else 'v_soco'
    if 'bloquear' in q: return 'v_defender'
    if 'agachar' in q: return 'v_agachar'
    if 'cair' in q: return 'v_cair'
    if 'levantar' in q: return 'v_levantar'
    if 'hit' in q or 'tonto' in q: return 'v_apanhar'
    if 'pular' in q: return 'v_pular2' if re.search(r'pular[456]',q) else 'v_pular'
    if 'correr' in q or 'dash' in q: return 'v_correr'
    if 'esquiva' in q: return 'v_pular2'
    if 'virar' in q: return 'v_idle2'
    if 'andar' in q: return 'v_andar2' if re.search(r'andar[246]',q) else 'v_andar'
    if 'taunt' in q: return 'v_taunt'
    if 'vitoria' in q: return 'v_vitoria'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_BATUTA': return 'v_entrada'
        if clip=='CLIP_MAX_BATUTA': return 'v_super_prep'
        if clip=='CLIP_VITORIA_BATUTA': return 'v_vitoria'
        if clip=='CLIP_TAUNT_BATUTA': return 'v_taunt'
        return 'v_idle2' if ('idle2' in q or 'idle3' in q) else 'v_idle'
    return 'v_idle'
def map_pose(p,clip):
    if p.startswith(('m_','t_')):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','soco','soco2','chute','chute2','especial','especial2','taunt','taunt2','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','b_carga','b_punho','b_retorno']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=base_map(a,clip),base_map(b,clip)
                if A==B:
                    if A=='v_correr': return blend_name('v_correr','v_pular',frac if frac!=0.5 else 0.33)
                    if A=='v_andar': return blend_name('v_andar','v_andar2',frac if frac!=0.5 else 0.33)
                    if A=='v_andar2': return blend_name('v_andar','v_andar2',0.67)
                    return A
                return blend_name(A,B,frac)
    return base_map(p,clip)
pat=re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
matches=list(pat.finditer(src))
changed=0; clips_changed=[]; out=[]; last=0
for i,mm in enumerate(matches):
    name=mm.group(1); start=mm.start(); end=matches[i+1].start() if i+1<len(matches) else len(src)
    seg=src[start:end]
    mEnd=re.search(r'\n(?=val |// |/\*|private |fun |class |object )',seg[50:])
    seg_end=50+mEnd.start()+1 if mEnd else len(seg)
    body=seg[:seg_end]
    if 'BATUTA' in name:
        newbody,n=re.subn(r'QuadroAnim\("([a-z0-9_]+)"',lambda x:f'QuadroAnim("{map_pose(x.group(1),name)}"',body)
        # frame data preserved: only pose names changed
        assert re.findall(r'QuadroAnim\("[a-z0-9_]+",\s*([0-9.]+)f',body)==re.findall(r'QuadroAnim\("[a-z0-9_]+",\s*([0-9.]+)f',newbody),name
        if n: clips_changed.append((name,n)); changed+=n
        seg=newbody+seg[seg_end:]
    out.append(src[last:start]); out.append(seg); last=end
out.append(src[last:]); src=''.join(out)
print('clips remapeados',len(clips_changed),'quadros',changed)
entries='\n'.join(f'        "{n}" -> {sprites[n]["fator"]}f' for n in sprites)
marker='    private fun fatorPose(pose: String): Float = when (pose) {\n'
assert marker in src
src=src.replace(marker,marker+'        // 0.225.0 Batuta padrao video: 23 poses novas v_ + v_idle2/blends derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
