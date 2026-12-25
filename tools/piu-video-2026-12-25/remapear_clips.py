import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/piu-video-2026-12-25/MainActivity-antes-0.228.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/piu-video-2026-12-25/sprites-p.json')))
pairs=[('p_idle','p_idle2'),('p_andar','p_andar2'),('p_correr','p_pular'),('p_pular','p_pular2'),
('p_idle2','p_agachar'),('p_idle','p_defender'),('p_soco_prep','p_soco'),('p_idle','p_soco'),
('p_chute_prep','p_chute'),('p_especial_prep','p_especial'),('p_super_prep','p_super'),
('p_apanhar','p_idle'),('p_cair','p_levantar'),('p_levantar','p_idle'),('p_entrada','p_idle'),
('p_taunt','p_idle'),('p_vitoria','p_idle'),('p_andar','p_correr'),('p_agachar','p_defender'),
('p_idle','p_aponta'),('p_soco','p_aponta'),('p_aponta','p_taunt'),('p_aponta','p_vitoria'),
('p_idle2','p_entrada')]
blendmap={(a,b):f'p_b_{a[2:]}_{b[2:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def base_map(p,clip):
    if p.startswith('u_p_'):
        q=p[4:]
        if q.startswith('aponta'): return 'p_aponta'
        if q.startswith('taunt'): return 'p_taunt'
        if q.startswith('vitoria'): return 'p_vitoria'
        if q.startswith('max'): return 'p_super' if q[-2:] in('03','04') else 'p_super_prep'
        if q.startswith('derrota'): return 'p_cair'
        if q.startswith('impag'): return 'p_agachar'
        if q.startswith('imp'): return 'p_defender'
        if q.startswith('rasteira'): return 'p_chute'
        if q.startswith('empurrao'): return 'p_soco'
        if q.startswith('forte'): return 'p_especial'
        if q.startswith('curto'): return 'p_chute'
        if q.startswith('aereo'): return 'p_pular2'
        if q.startswith('baixo'): return 'p_agachar'
        if q.startswith('especial'): return 'p_especial'
        if q.startswith('chute'): return 'p_chute'
        if q.startswith('soco'): return 'p_soco'
        if q.startswith('idle'): return 'p_idle2' if q.endswith('02') else 'p_idle'
        if q.startswith('levantar'): return 'p_levantar'
        if q.startswith('cair'): return 'p_cair'
        if q.startswith('andartras'): return 'p_andar2'
        if q.startswith('correr') or q.startswith('dash') or q.startswith('rapido'): return 'p_correr'
        if q.startswith('pouso'): return 'p_agachar'
        if q.startswith('prepulo'): return 'p_agachar'
        if q.startswith('esquiva'): return 'p_pular2'
        if q.startswith('rolamento'): return 'p_cair'
        if q.startswith('tonto'): return 'p_apanhar'
        if q.startswith('apanha'): return 'p_apanhar'
        if q.startswith('recaerea'): return 'p_cair'
        if q.startswith('recuo'): return 'p_apanhar'
        if q.startswith('virarag'): return 'p_agachar'
        if q.startswith('virardef'): return 'p_defender'
        if q.startswith('virar'): return 'p_idle2'
        if q.startswith('entrarag'): return 'p_agachar'
        if q.startswith('entrar'): return 'p_defender'
        if q.startswith('agachar'): return 'p_agachar'
        return 'p_idle'
    q=re.sub(r'^p_','',p); q=re.sub(r'v(15|25)$','',q)
    if q=='aponta': return 'p_aponta'
    if q=='rastro': return 'p_soco'
    if 'especial' in q: return 'p_especial_prep' if 'especial2' in q else 'p_especial'
    if 'chute' in q: return 'p_chute_prep' if 'chute2' in q else 'p_chute'
    if 'soco' in q: return 'p_soco_prep' if 'soco2' in q else 'p_soco'
    if 'bloquear' in q: return 'p_defender'
    if 'agachar' in q: return 'p_agachar'
    if 'cair' in q: return 'p_cair'
    if 'levantar' in q: return 'p_levantar'
    if 'hit' in q or 'tonto' in q: return 'p_apanhar'
    if 'pular' in q: return 'p_pular2' if re.search(r'pular[456]',q) else 'p_pular'
    if 'correr' in q or 'dash' in q: return 'p_correr'
    if 'esquiva' in q: return 'p_pular2'
    if 'virar' in q: return 'p_idle2'
    if 'andar' in q: return 'p_andar2' if re.search(r'andar[246]',q) else 'p_andar'
    if 'taunt' in q: return 'p_taunt'
    if 'vitoria' in q: return 'p_vitoria'
    if 'idle' in q:
        if clip=='CLIP_ENTRADA_PIU': return 'p_entrada'
        if clip=='CLIP_MAX_PIU': return 'p_super_prep'
        if clip=='CLIP_VITORIA_PIU': return 'p_vitoria'
        if clip=='CLIP_TAUNT_PIU': return 'p_taunt'
        return 'p_idle2' if ('idle2' in q or 'idle3' in q) else 'p_idle'
    return 'p_idle'
def map_pose(p,clip):
    if p.startswith(('m_','t_')):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        toks=['idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','soco','soco2','chute','chute2','especial','especial2','taunt','taunt2','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2','p_aponta','p_soco','p_rastro']
        for a in sorted(toks,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=base_map(a,clip),base_map(b,clip)
                if A==B:
                    if A=='p_correr': return blend_name('p_correr','p_pular',frac if frac!=0.5 else 0.33)
                    if A=='p_andar': return blend_name('p_andar','p_andar2',frac if frac!=0.5 else 0.33)
                    if A=='p_andar2': return blend_name('p_andar','p_andar2',0.67)
                    if A=='p_aponta': return blend_name('p_idle','p_aponta',frac if frac!=0.5 else 0.33)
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
    if 'PIU' in name:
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
assert marker in src and '"p_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.228.0 Piu padrao video: 24 poses novas p_ + blends p_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
