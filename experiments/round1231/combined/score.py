from launch import *
# Reuse unmodified estimation and clocks, matching input schema.
s=Path('../../round1227/observer/score.py').read_text()
s=s.replace('if len(rows)==96:', 'if len(rows)==32:')
s=s.replace('        rows.append(base)', '''        ref=np.load(name(key))['ref']
        rest=np.load(name((h,a,1,0)))['ref']
        orig=np.load(origin/'data'/f'{h}_4_{r}_1.npz')['q']
        idx=[0,1,6,7,8,10,11,12,14,15,16,17,18,19]
        assert np.max(abs(orig[:,idx]-ref[:,idx]))<1e-8
        rr=min(s[w,j+10]);re=min(s[w,j+10]*rest[w,18]/rest[0,18])
        rel=min(q[w,j+10]*ref[w,18]/ref[0,18])
        base.update(restRet=rr,restRel=re,relative=rel,refRet=min(ref[w,17]),refRel=min(ref[w,17]*ref[w,18]/ref[0,18]),
                    refX=ref[960,6],centroid=ref[960,16],maxDx=max(abs(ref[w,6]-x[w])),
                    centroidOK=int(abs(ref[960,16]-pred*c)<=.25),loc50=int(min(rr,base['ret'])>.5),loc80=int(min(rr,base['ret'])>.8),
                    rel50=int(min(re,rel)>.5),rel80=int(min(re,rel)>.8))
        for z in ['analytic','measured']:
            base[z+'OK']=int(not base[z+'Bad'] and base['offsetOK'] and base['xOK'] and base['margin']>0 and base['amp']>.05 and base['lo']>0 and base['hi']<np.pi and base['loc50'] and base['rel50'])
        rows.append(base)''')
exec(s)
for r in rows:
    if not r['start']:print('gates',*[round(r[x],6) if x!='tracker' else r[x] for x in ['h','r','tracker','amp','ret','relative','restRet','restRel','refRet','centroid','analyticOK','measuredOK','loc80','rel80']])
