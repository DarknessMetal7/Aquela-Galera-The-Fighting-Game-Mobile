import re, json, os
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/darkness-video-2026-12-25/sprites-w.json')))
pairs=[('w_idle','w_idle2'),('w_andar','w_andar2'),('w_correr','w_pular'),('w_pular','w_pular2'),
('w_idle2','w_agachar'),('w_idle','w_defender'),('w_garra_prep','w_garra'),('w_idle','w_soco'),
('w_chute_prep','w_chute'),('w_especial_prep','w_especial'),('w_super_prep','w_super'),
('w_apanhar','w_idle'),('w_cair','w_levantar'),('w_levantar','w_idle'),('w_entrada','w_idle'),
('w_taunt','w_idle'),('w_vitoria','w_idle'),('w_andar','w_correr'),('w_agachar','w_defender')]
blendmap={}
for a,b in pairs:
    blendmap[(a,b)]=f'w_b_{a[2:]}_{b[2:]}'
def blend_name(a,b,frac):  # frac from a toward b: .33/.67
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def base_map(p,clip):
    if p.startswith('u_entrada'): return 'w_entrada'
    if p.startswith('u_taunt'): return 'w_taunt'
    if p.startswith('u_vitoria'): return 'w_vitoria'
    if p.startswith('u_max'): return 'w_super' if p[-2:] in('03','04') else 'w_super_prep'
    if p.startswith('u_derrota'): return 'w_cair'
    if p.startswith('u_imp'): return 'w_especial'
    if p.startswith('u_andartras'): return 'w_andar2'
    if p.startswith('d_garra'): return 'w_super' if clip=='CLIP_MAX_DARKNESS' else 'w_garra'
    if p.startswith('d_guarda'): return 'w_garra_prep'
    if p.startswith('d_cruzado'): return 'w_entrada'
    q=re.sub(r'^[mdtu]_','',p); q=re.sub(r'v(15|25)$','',q); q=re.sub(r'\d+$','',q) if False else q
    if 'especial' in q: return 'w_especial_prep' if 'especial2' in q else 'w_especial'
    if 'chute' in q: return 'w_chute_prep' if 'chute2' in q else 'w_chute'
    if 'soco' in q: return 'w_garra_prep' if 'soco2' in q else 'w_soco'
    if 'bloquear' in q: return 'w_defender'
    if 'agachar' in q: return 'w_agachar'
    if 'cair' in q: return 'w_cair'
    if 'levantar' in q: return 'w_levantar'
    if 'hit' in q or 'tonto' in q: return 'w_apanhar'
    if 'pular' in q: return 'w_pular2' if re.search(r'pular[456]',q) else 'w_pular'
    if 'correr' in q or 'dash' in q: return 'w_correr'
    if 'esquiva' in q: return 'w_pular2'
    if 'virar' in q: return 'w_idle2'
    if 'andar' in q: return 'w_andar2' if re.search(r'andar[246]',q) else 'w_andar'
    if 'taunt' in q: return 'w_taunt'
    if 'vitoria' in q: return 'w_vitoria'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_DARKNESS': return 'w_entrada'
        if clip=='CLIP_MAX_DARKNESS': return 'w_super_prep'
        if clip=='CLIP_VITORIA_DARKNESS': return 'w_entrada'
        return 'w_idle2' if 'idle2' in q else 'w_idle'
    if 'garra' in q: return 'w_garra'
    if 'guarda' in q: return 'w_garra_prep'
    if 'baixa' in q or 'rasteira' in q: return 'w_agachar'
    return 'w_idle'
def map_pose(p,clip):
    if clip=='CLIP_TAUNT_DARKNESS' and p.startswith('d_garra'): return 'w_taunt'
    m=re.match(r'^[mt]_(.+)_(.+?)(?:_(33|67))?$',p)
    if p.startswith(('m_','t_')) and '_' in p[2:]:
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        # split rest into two known pose tokens: try all splits
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','soco','soco2','chute','chute2','especial','especial2','taunt','taunt2','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','d_garra','d_guarda2','d_cruzado2']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                if b in toks or True:
                    A,B=base_map(a,clip),base_map(b,clip)
                    if A==B:
                        # same key: use blend toward idle2/pular for motion variety in loops
                        if A=='w_correr': return blend_name('w_correr','w_pular',frac if frac!=0.5 else 0.33)
                        if A=='w_andar': return blend_name('w_andar','w_andar2',frac if frac!=0.5 else 0.33)
                        if A=='w_andar2': return blend_name('w_andar','w_andar2',0.67)
                        return A
                    return blend_name(A,B,frac)
    return base_map(p,clip)
# find clip definitions
pat=re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
matches=list(pat.finditer(src))
changed=0; clips_changed=[]
out=[]; last=0
for i,mm in enumerate(matches):
    name=mm.group(1)
    start=mm.start(); end=matches[i+1].start() if i+1<len(matches) else len(src)
    # clip body ends at 'loop = false) }' or ')))) }' first occurrence after start
    seg=src[start:end]
    # limit to definition: up to first '\nval ' or '\n// ' after some point? definitions end with ') }' line
    mEnd=re.search(r'\n(?=val |// |/\*|private |fun |class |object )',seg[50:])
    if mEnd: seg_end=50+mEnd.start()+1
    else: seg_end=len(seg)
    body=seg[:seg_end]
    if ('DARKNESS' in name or name.startswith('CLIP_GARRA') or name=='CLIP_TELEPORTE_SOMBRIO') and 'BATUTA' not in name and 'MUSHI' not in name:
        newbody,n=re.subn(r'QuadroAnim\("([a-z0-9_]+)"',lambda x:f'QuadroAnim("{map_pose(x.group(1),name)}"',body)
        if n: clips_changed.append((name,n)); changed+=n
        seg=newbody+seg[seg_end:]
    out.append(src[last:start]); out.append(seg); last=end
out.append(src[last:])
src=''.join(out)
print('clips remapeados',len(clips_changed),'quadros',changed)
for c in clips_changed: print(c)
# fatorPose entries after first 'when (pose) {'
entries='\n'.join(f'        "{n}" -> {sprites[n]["fator"]}f' for n in sprites)
marker='    private fun fatorPose(pose: String): Float = when (pose) {\n'
assert marker in src and '"w_idle"' not in src.split(marker)[1][:200]
src=src.replace(marker,marker+'        // 0.224.0 Darkness padrao video: 24 poses novas w_ + blends derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
