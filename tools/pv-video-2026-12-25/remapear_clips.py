import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/pv-video-2026-12-25/MainActivity-antes-0.234.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/pv-video-2026-12-25/sprites-pv2.json')))
pairs=[('pv2_idle','pv2_idle2'),('pv2_andar','pv2_andar2'),('pv2_correr','pv2_pular'),('pv2_pular','pv2_pular2'),
('pv2_idle2','pv2_agachar'),('pv2_idle','pv2_defender'),('pv2_soco_prep','pv2_soco'),('pv2_idle','pv2_soco'),
('pv2_chute_prep','pv2_chute'),('pv2_especial_prep','pv2_especial'),('pv2_super_prep','pv2_super'),
('pv2_apanhar','pv2_idle'),('pv2_cair','pv2_levantar'),('pv2_levantar','pv2_idle'),('pv2_entrada','pv2_idle'),
('pv2_taunt','pv2_idle'),('pv2_vitoria','pv2_idle'),('pv2_andar','pv2_correr'),('pv2_agachar','pv2_defender'),
('pv2_idle','pv2_soco_prep'),('pv2_soco','pv2_palma'),('pv2_palma','pv2_especial'),
('pv2_taunt','pv2_vitoria'),('pv2_idle2','pv2_entrada')]
blendmap={(a,b):f'pv2_b_{a[4:]}_{b[4:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def variante(base_pose,frac):
    for a,b in pairs:
        if base_pose in (a,b): return blend_name(a,b,frac) if base_pose==a else blend_name(b,a,frac)
    return base_pose
# Quebra a sequencia identica especial=forte=unico=frente=recuo=super
# (mesmos tokens especial2/especial) com poses desenhadas distintas por
# clip, sem tocar ticks/dx/dy/esc/rot/hurt/hit (frame data intacto).
ESPECIAIS={
 'CLIP_ESPECIAL_PV':('pv2_especial_prep','pv2_especial'),
 'CLIP_FORTE_PV':('pv2_soco_prep','pv2_palma'),
 'CLIP_UNICO_PV':('pv2_chute_prep','pv2_chute'),
 'CLIP_FRENTE_PV':('pv2_andar','pv2_palma'),
 'CLIP_RECUO_PV':('pv2_defender','pv2_chute'),
 'CLIP_SUPER_PV':('pv2_super_prep','pv2_super'),
}
def core_map(q,clip):
    if q.startswith('especial'):
        prep,hit=ESPECIAIS.get(clip,('pv2_especial_prep','pv2_especial'))
        return prep if q=='especial2' else hit
    if q.startswith('taunt'):
        if clip=='CLIP_ENTRADA_PV': return 'pv2_entrada'
        if clip=='CLIP_MAX_PV': return 'pv2_super_prep' if q=='taunt2' else 'pv2_super'
        return 'pv2_taunt'
    if q.startswith('vitoria'): return 'pv2_vitoria'
    if q.startswith('soco'): return 'pv2_soco_prep' if q=='soco2' else 'pv2_soco'
    if q.startswith('chute'): return 'pv2_chute_prep' if q=='chute2' else 'pv2_chute'
    if q.startswith('bloquear'): return 'pv2_defender'
    if q.startswith('agachar'):
        return 'pv2_especial_prep' if clip=='CLIP_MAX_PV' else 'pv2_agachar'
    if q.startswith('cair'): return 'pv2_levantar' if re.search(r'cair[56]',q) else 'pv2_cair'
    if q.startswith('levantar'): return 'pv2_levantar'
    if q.startswith('hit') or q.startswith('tonto'): return 'pv2_apanhar'
    if q.startswith('pular'): return 'pv2_pular2' if re.search(r'pular[456]',q) else 'pv2_pular'
    if q.startswith('correr') or q.startswith('dash'): return 'pv2_correr'
    if q.startswith('esquiva'): return 'pv2_pular2'
    if q.startswith('virar'): return 'pv2_idle2'
    if q.startswith('andar'): return 'pv2_andar2' if re.search(r'andar[246]',q) else 'pv2_andar'
    if q.startswith('idle'):
        if clip=='CLIP_MAX_PV': return 'pv2_super_prep'
        return 'pv2_idle2' if ('idle2' in q or 'idle3' in q) else 'pv2_idle'
    return 'pv2_idle'
def base_map(p,clip):
    m=re.match(r'(.+?)v(15|25)$',p)
    if m:
        b=core_map(m.group(1),clip)
        return variante(b,0.33 if m.group(2)=='15' else 0.67)
    return core_map(p,clip)
TOKS=['especial2','especial','taunt2','taunt','vitoria2','vitoria','soco2','soco','chute2','chute','idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2']
def map_pose(p,clip):
    if p.startswith(('m_','t_')):
        rest=p[2:]; frac=0.5
        mm=re.match(r'(.+)_(33|67)$',rest)
        if mm: rest,frac=mm.group(1),int(mm.group(2))/100
        for a in sorted(TOKS,key=len,reverse=True):
            if rest.startswith(a+'_'):
                b=rest[len(a)+1:]
                A,B=core_map(a,clip),core_map(b,clip)
                if A==B:
                    if A=='pv2_correr': return blend_name('pv2_correr','pv2_pular',frac if frac!=0.5 else 0.33)
                    if A=='pv2_andar': return blend_name('pv2_andar','pv2_andar2',frac if frac!=0.5 else 0.33)
                    if A=='pv2_andar2': return blend_name('pv2_andar','pv2_andar2',0.67)
                    return variante(A,frac if frac!=0.5 else 0.33)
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
    if name.endswith('_PV'):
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
assert not faltando and len(clips_changed)==61
entries='\n'.join(f'        "{n}" -> {sprites[n]["fator"]}f' for n in sprites)
marker='    private fun fatorPose(pose: String): Float = when (pose) {\n'
assert marker in src and '"pv2_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.234.0 PV padrao video: 24 poses novas pv2_ + blends pv2_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
