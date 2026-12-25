import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/nuscas-video-2026-12-25/MainActivity-antes-0.226.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/nuscas-video-2026-12-25/sprites-u.json')))
pairs=[('u_idle','u_idle2'),('u_andar','u_andar2'),('u_correr','u_pular'),('u_pular','u_pular2'),
('u_idle2','u_agachar'),('u_idle','u_defender'),('u_soco_prep','u_soco'),('u_idle','u_soco'),
('u_chute_prep','u_chute'),('u_especial_prep','u_especial'),('u_super_prep','u_super'),
('u_apanhar','u_idle'),('u_cair','u_levantar'),('u_levantar','u_idle'),('u_entrada','u_idle'),
('u_taunt','u_idle'),('u_vitoria','u_idle'),('u_andar','u_correr'),('u_agachar','u_defender'),
('u_idle','u_giro'),('u_soco','u_giro'),('u_correr','u_giro'),('u_giro','u_chute'),
('u_chute','u_giro')]
blendmap={(a,b):f'u_b_{a[2:]}_{b[2:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def base_map(p,clip):
    if p.startswith('u_n_'):
        q=p[4:]
        if q.startswith('entrada'): return 'u_entrada'
        if q.startswith('taunt'): return 'u_taunt'
        if q.startswith('vitoria'): return 'u_vitoria'
        if q.startswith('max'): return 'u_super' if q[-2:] in('03','04') else 'u_super_prep'
        if q.startswith('derrota'): return 'u_cair'
        if q.startswith('impag'): return 'u_agachar'
        if q.startswith('imp'): return 'u_defender'
        if q.startswith('giratorio'): return 'u_giro'
        if q.startswith('rodado'): return 'u_chute'
        if q.startswith('rasteira'): return 'u_agachar'
        if q.startswith('empurrao'): return 'u_giro'
        if q.startswith('aereo'): return 'u_pular2'
        if q.startswith('baixo'): return 'u_agachar'
        if q.startswith('especial'): return 'u_especial'
        if q.startswith('idle'): return 'u_idle2' if q.endswith('02') else 'u_idle'
        if q.startswith('levantar'): return 'u_levantar'
        if q.startswith('cair'): return 'u_cair'
        if q.startswith('andartras'): return 'u_andar2'
        if q.startswith('correr') or q.startswith('dash'): return 'u_correr'
        if q.startswith('pouso'): return 'u_agachar'
        if q.startswith('esquiva'): return 'u_pular2'
        if q.startswith('tonto'): return 'u_apanhar'
        if q.startswith('virarag'): return 'u_agachar'
        if q.startswith('virar'): return 'u_idle2'
        if q.startswith('entrarag'): return 'u_agachar'
        if q.startswith('entrar'): return 'u_defender'
        if q.startswith('agachar'): return 'u_agachar'
        return 'u_idle'
    q=re.sub(r'^n_','',p); q=re.sub(r'v(15|25)$','',q)
    if q=='giro_alto' or q=='giro_baixo': return 'u_giro'
    if q=='chama': return 'u_especial'
    if 'especial' in q: return 'u_especial_prep' if 'especial2' in q else 'u_especial'
    if 'chute' in q: return 'u_chute_prep' if 'chute2' in q else 'u_chute'
    if 'soco' in q: return 'u_soco_prep' if 'soco2' in q else 'u_soco'
    if 'bloquear' in q: return 'u_defender'
    if 'agachar' in q: return 'u_agachar'
    if 'cair' in q: return 'u_cair'
    if 'levantar' in q: return 'u_levantar'
    if 'hit' in q or 'tonto' in q: return 'u_apanhar'
    if 'pular' in q: return 'u_pular2' if re.search(r'pular[456]',q) else 'u_pular'
    if 'correr' in q or 'dash' in q: return 'u_correr'
    if 'esquiva' in q: return 'u_pular2'
    if 'virar' in q: return 'u_idle2'
    if 'andar' in q: return 'u_andar2' if re.search(r'andar[246]',q) else 'u_andar'
    if 'taunt' in q: return 'u_taunt'
    if 'vitoria' in q: return 'u_vitoria'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_NUSCAS': return 'u_entrada'
        if clip=='CLIP_MAX_NUSCAS': return 'u_super_prep'
        if clip=='CLIP_VITORIA_NUSCAS': return 'u_vitoria'
        if clip=='CLIP_TAUNT_NUSCAS': return 'u_taunt'
        return 'u_idle2' if ('idle2' in q or 'idle3' in q) else 'u_idle'
    return 'u_idle'
def map_pose(p,clip):
    if p.startswith(('m_','t_')):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','soco','soco2','chute','chute2','especial','especial2','taunt','taunt2','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','n_giro_alto','n_giro_baixo','n_chama']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=base_map(a,clip),base_map(b,clip)
                if A==B:
                    if A=='u_correr': return blend_name('u_correr','u_pular',frac if frac!=0.5 else 0.33)
                    if A=='u_andar': return blend_name('u_andar','u_andar2',frac if frac!=0.5 else 0.33)
                    if A=='u_andar2': return blend_name('u_andar','u_andar2',0.67)
                    if A=='u_giro': return blend_name('u_idle','u_giro',frac if frac!=0.5 else 0.33)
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
    if 'NUSCAS' in name:
        def rep(x):
            novo=map_pose(x.group(1),name); usados.add(novo)
            return f'QuadroAnim("{novo}"'
        newbody,n=re.subn(r'QuadroAnim\("([a-z0-9_]+)"',rep,body)
        # frame data preservado: so nomes de pose mudaram (ticks e resto identicos)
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
assert marker in src and '"u_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.226.0 Nuscas padrao video: 24 poses novas u_ + blends u_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
