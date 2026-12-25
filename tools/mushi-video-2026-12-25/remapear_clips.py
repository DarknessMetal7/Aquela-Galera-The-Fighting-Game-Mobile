import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/mushi-video-2026-12-25/MainActivity-antes-0.229.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/mushi-video-2026-12-25/sprites-m2.json')))
pairs=[('m2_idle','m2_idle2'),('m2_andar','m2_andar2'),('m2_correr','m2_pular'),('m2_pular','m2_pular2'),
('m2_idle2','m2_agachar'),('m2_idle','m2_defender'),('m2_soco_prep','m2_soco'),('m2_idle','m2_soco'),
('m2_chute_prep','m2_chute'),('m2_especial_prep','m2_especial'),('m2_super_prep','m2_super'),
('m2_apanhar','m2_idle'),('m2_cair','m2_levantar'),('m2_levantar','m2_idle'),('m2_entrada','m2_idle'),
('m2_taunt','m2_idle'),('m2_vitoria','m2_idle'),('m2_andar','m2_correr'),('m2_agachar','m2_defender'),
('m2_idle','m2_agarrao_prep'),('m2_soco','m2_agarrao_prep'),('m2_agarrao_prep','m2_especial'),
('m2_taunt','m2_vitoria'),('m2_idle2','m2_entrada')]
blendmap={(a,b):f'm2_b_{a[3:]}_{b[3:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def judo_map(clip):
    if clip=='CLIP_ENTRADA_MUSHI': return 'm2_entrada'
    if clip=='CLIP_TAUNT_MUSHI': return 'm2_taunt'
    if clip=='CLIP_VITORIA_MUSHI': return 'm2_vitoria'
    if clip=='CLIP_MAX_MUSHI': return 'm2_super_prep'
    if clip=='CLIP_MUSHI_POSTURA_RECUO': return 'm2_defender'
    return 'm2_especial'
def base_map(p,clip):
    if p.startswith('u_m_'):
        q=p[4:]
        if q.startswith('judo'): return judo_map(clip)
        if q.startswith('agarra'): return 'm2_agarrao_prep'
        if q.startswith('contra'): return 'm2_defender'
        if q.startswith('avanco'): return 'm2_correr'
        if q.startswith('empurrao'): return 'm2_soco'
        if q.startswith('queda'): return 'm2_especial'
        if q.startswith('especial'): return 'm2_especial'
        if q.startswith('rasteira'): return 'm2_chute'
        if q.startswith('chute'): return 'm2_chute'
        if q.startswith('aereo'): return 'm2_pular2'
        if q.startswith('agachar'): return 'm2_agachar'
        if q.startswith('impag'): return 'm2_agachar'
        if q.startswith('imp'): return 'm2_defender'
        if q.startswith('idle3'): return 'm2_idle2'
        if q.startswith('idle'): return 'm2_idle2' if q.endswith('02') else 'm2_idle'
        if q.startswith('levantar'): return 'm2_levantar'
        if q.startswith('derrota'): return 'm2_cair'
        if q.startswith('cair'): return 'm2_cair'
        if q.startswith('recaerea'): return 'm2_cair'
        if q.startswith('andartras'): return 'm2_andar2'
        if q.startswith('correr') or q.startswith('dash'): return 'm2_correr'
        if q.startswith('pouso'): return 'm2_agachar'
        if q.startswith('pular'): return 'm2_pular2'
        if q.startswith('esquiva'): return 'm2_pular2'
        if q.startswith('tonto'): return 'm2_apanhar'
        if q.startswith('apanha'): return 'm2_apanhar'
        if q.startswith('virardef'): return 'm2_defender'
        if q.startswith('virar'): return 'm2_idle2'
        return 'm2_idle'
    q=re.sub(r'v(15|25)$','',p)
    if q=='m_agarra': return 'm2_agarrao_prep'
    if q=='m_judo': return judo_map(clip)
    if q=='m_palma': return 'm2_soco'
    if 'chute' in q: return 'm2_chute_prep' if 'chute2' in q else 'm2_chute'
    if 'bloquear' in q: return 'm2_defender'
    if 'agachar' in q: return 'm2_agachar'
    if 'cair' in q: return 'm2_levantar' if re.search(r'cair[56]',q) else 'm2_cair'
    if 'levantar' in q: return 'm2_levantar'
    if 'hit' in q or 'tonto' in q: return 'm2_apanhar'
    if 'pular' in q: return 'm2_pular2' if re.search(r'pular[456]',q) else 'm2_pular'
    if 'correr' in q or 'dash' in q: return 'm2_correr'
    if 'esquiva' in q: return 'm2_pular2'
    if 'virar' in q: return 'm2_idle2'
    if 'andar' in q: return 'm2_andar2' if re.search(r'andar[246]',q) else 'm2_andar'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_MUSHI': return 'm2_entrada'
        if clip=='CLIP_MAX_MUSHI': return 'm2_super_prep'
        if clip=='CLIP_VITORIA_MUSHI': return 'm2_vitoria'
        if clip=='CLIP_TAUNT_MUSHI': return 'm2_taunt'
        return 'm2_idle2' if ('idle2' in q or 'idle3' in q) else 'm2_idle'
    return 'm2_idle'
def map_pose(p,clip):
    mm=re.match(r'm_correr\d*v(15|25)$',p)
    if mm: return 'm2_b_correr_pular33' if mm.group(1)=='15' else 'm2_b_correr_pular67'
    if p.startswith(('m_','t_')) and p not in ('m_agarra','m_judo','m_palma') \
       and not re.match(r'm_(agarra|judo|palma)v(15|25)$',p):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','chute','chute2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','m_agarra','m_judo','m_palma']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=base_map(a,clip),base_map(b,clip)
                if A==B:
                    if A=='m2_correr': return blend_name('m2_correr','m2_pular',frac if frac!=0.5 else 0.33)
                    if A=='m2_andar': return blend_name('m2_andar','m2_andar2',frac if frac!=0.5 else 0.33)
                    if A=='m2_andar2': return blend_name('m2_andar','m2_andar2',0.67)
                    if A=='m2_agarrao_prep': return blend_name('m2_idle','m2_agarrao_prep',frac if frac!=0.5 else 0.33)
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
    if 'MUSHI' in name:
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
assert marker in src and '"m2_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.229.0 Mushi padrao video: 24 poses novas m2_ + blends m2_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
