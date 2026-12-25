import re, json, os, shutil
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
kt=os.path.join(base,'mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt')
shutil.copy(kt,os.path.join(base,'mobile/tools/sombra-video-2026-12-25/MainActivity-antes-0.230.kt.bak'))
src=open(kt).read()
sprites=json.load(open(os.path.join(base,'mobile/tools/sombra-video-2026-12-25/sprites-s2.json')))
pairs=[('s2_idle','s2_idle2'),('s2_andar','s2_andar2'),('s2_correr','s2_pular'),('s2_pular','s2_pular2'),
('s2_idle2','s2_agachar'),('s2_idle','s2_defender'),('s2_garra_prep','s2_garra'),('s2_idle','s2_garra'),
('s2_chute_prep','s2_chute'),('s2_especial_prep','s2_especial'),('s2_super_prep','s2_super'),
('s2_apanhar','s2_idle'),('s2_cair','s2_levantar'),('s2_levantar','s2_idle'),('s2_entrada','s2_idle'),
('s2_taunt','s2_idle'),('s2_vitoria','s2_idle'),('s2_andar','s2_correr'),('s2_agachar','s2_defender'),
('s2_idle','s2_garra_prep'),('s2_soco','s2_garra'),('s2_garra','s2_especial'),
('s2_taunt','s2_vitoria'),('s2_idle2','s2_entrada')]
blendmap={(a,b):f's2_b_{a[3:]}_{b[3:]}' for a,b in pairs}
def blend_name(a,b,frac):
    if (a,b) in blendmap: return blendmap[(a,b)]+('33' if frac<0.5 else '67')
    if (b,a) in blendmap: return blendmap[(b,a)]+('67' if frac<0.5 else '33')
    return a
def variante(base_pose,frac):
    # v15/v25 antigos viram blend derivado da pose nova (declarado)
    for a,b in pairs:
        if base_pose in (a,b): return blend_name(a,b,frac) if base_pose==a else blend_name(b,a,frac)
    return base_pose
def assinatura(p,clip):
    # d_garra/d_guarda2/d_cruzado2: assinatura do Sombra D
    if clip=='CLIP_MAX_SOMBRA':
        return {'d_garra':'s2_super','d_guarda2':'s2_super_prep','d_cruzado2':'s2_super'}[p]
    return {'d_garra':'s2_garra','d_guarda2':'s2_garra_prep','d_cruzado2':'s2_soco'}[p]
def core_map(q,clip):
    # q = nome antigo sem prefixo s_/u_s_ e sem sufixo v15/v25
    if q in ('d_garra','d_guarda2','d_cruzado2'): return assinatura(q,clip)
    if q.startswith('andartras'): return 's2_andar2'
    if q.startswith('impag'): return 's2_agachar'
    if q.startswith('imp'): return 's2_defender'
    if q.startswith('derrota'): return 's2_cair'
    if q.startswith('tonto'): return 's2_apanhar'
    if q.startswith('cruzado'): return 's2_soco'
    if q.startswith('garra'): return 's2_garra'
    if q.startswith('trans'): return 's2_idle2'
    if q.startswith('virardef'): return 's2_defender'
    if q.startswith('vitoria'): return 's2_vitoria'
    if q.startswith('bloquear'): return 's2_defender'
    if q.startswith('agachar'): return 's2_agachar'
    if q.startswith('cair'): return 's2_levantar' if re.search(r'cair[56]',q) else 's2_cair'
    if q.startswith('levantar'): return 's2_levantar'
    if q.startswith('hit'): return 's2_apanhar'
    if q.startswith('pular'): return 's2_pular2' if re.search(r'pular[456]',q) else 's2_pular'
    if q.startswith('correr') or q.startswith('dash'): return 's2_correr'
    if q.startswith('esquiva'): return 's2_pular2'
    if q.startswith('virar'): return 's2_idle2'
    if q.startswith('andar'): return 's2_andar2' if re.search(r'andar[246]',q) else 's2_andar'
    if q.startswith('idle'):
        if clip=='CLIP_ENTRADA_SOMBRA': return 's2_entrada'
        if clip=='CLIP_TAUNT_SOMBRA': return 's2_taunt'
        if clip=='CLIP_VITORIA_SOMBRA': return 's2_vitoria'
        if clip=='CLIP_MAX_SOMBRA': return 's2_super_prep'
        return 's2_idle2' if ('idle2' in q or 'idle3' in q) else 's2_idle'
    return 's2_idle'
def base_map(p,clip):
    if p.startswith('u_s_'):
        q=re.sub(r'\d+$','',p[4:].rstrip('_'))
        q=re.sub(r'(_\d+)$','',p[4:])
        # u_s_idle01 -> idle ; u_s_idle2_01 -> idle2 ; u_s_bloquear3_01 -> bloquear3
        return core_map(q,clip)
    q=p[2:] if p.startswith('s_') else p
    m=re.match(r'(.+?)v(15|25)$',q)
    if m:
        b=core_map(m.group(1),clip)
        return variante(b,0.33 if m.group(2)=='15' else 0.67)
    return core_map(q,clip)
TOKS=['d_cruzado2','d_guarda2','d_garra','idle','idle2','idle3','andar','andar2','andar3','andar4','andar5','andar6','correr','correr2','correr3','correr4','correr5','correr6','pular','pular2','pular3','pular4','pular5','pular6','agachar','agachar2','agachar3','bloquear','bloquear2','bloquear3','hit','hit2','hit3','hit4','hit5','hit6','cair','cair2','cair3','cair4','cair5','cair6','levantar','vitoria','vitoria2','dash','dash2','dash3','dash4','esquiva','esquiva2','esquiva3','esquiva4','virar','virar2','tonto','tonto2']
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
                    if A=='s2_correr': return blend_name('s2_correr','s2_pular',frac if frac!=0.5 else 0.33)
                    if A=='s2_andar': return blend_name('s2_andar','s2_andar2',frac if frac!=0.5 else 0.33)
                    if A=='s2_andar2': return blend_name('s2_andar','s2_andar2',0.67)
                    return variante(A,frac if frac!=0.5 else 0.33)
                return blend_name(A,B,frac)
    return base_map(p,clip)
# So os 48 clips PROPRIOS do Sombra (corpo/assinatura). Golpe/especial/
# super do estilo copiado seguem a logica atual (silhueta do copiado,
# sem texto do que copiou) e o unlock (sombraLiberado) nao e tocado.
pat=re.compile(r'val (CLIP_[A-Z_0-9]+) by lazy \{ ClipAnim\(')
matches=list(pat.finditer(src))
changed=0; clips_changed=[]; out=[]; last=0; usados=set()
for i,mm in enumerate(matches):
    name=mm.group(1); start=mm.start(); end=matches[i+1].start() if i+1<len(matches) else len(src)
    seg=src[start:end]
    mEnd=re.search(r'\n(?=val |// |/\*|private |fun |class |object )',seg[50:])
    seg_end=50+mEnd.start()+1 if mEnd else len(seg)
    body=seg[:seg_end]
    if name.endswith('_SOMBRA'):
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
assert not faltando and len(clips_changed)==48
entries='\n'.join(f'        "{n}" -> {sprites[n]["fator"]}f' for n in sprites)
marker='    private fun fatorPose(pose: String): Float = when (pose) {\n'
assert marker in src and '"s2_idle" ->' not in src
src=src.replace(marker,marker+'        // 0.230.0 Sombra padrao video: 24 poses novas s2_ + blends s2_b_ derivados\n'+entries+'\n',1)
open(kt,'w').write(src)
