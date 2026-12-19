import score, json, math, glob
rows=[]
for f in sorted(glob.glob('solo_*.dat')):
    nm=f[:-4]
    try: r=score.solo(nm,0)
    except Exception as e: continue
    a=open(nm+'.args').read().split()
    r['K']=float(a[12]); r['seed']=float(a[8]); r['amp']=float(a[7]); r['T']=float(a[3])
    rows.append(r)
for f in ['src_only.dat']:
    nm=f[:-4]
    r=score.solo(nm,1); a=open(nm+'.args').read().split()
    r['K']=0.0; r['seed']=float(a[8]); r['amp']=float(a[7]); r['T']=float(a[3]); r['name']='src_only(body1)'
    rows.append(r)
# reference = zero speed, same seed/amp
ref={}
for r in rows:
    if abs(r['speed'])<1e-6 and r['name'].startswith('solo'): ref[(r['seed'],r['amp'])]=r
print("%-18s %7s %7s %7s %7s  %s"%("name","v","gamma","ret","kappa","kappa per band / longitudinal ratio per band"))
out=[]
for r in rows:
    key=(r['seed'],r['amp']); R=ref.get(key)
    if R is None: continue
    v=abs(r['speed']); g=1/math.sqrt(max(1e-9,1-v*v))
    kT=[a/b for a,b in zip(r['rings_T'],R['rings_T'])]
    kL=[a/b for a,b in zip(r['rings_L'],R['rings_L'])]
    kTm=sum(kT[:3])/3; kLm=sum(kL[:3])/3
    out.append(dict(name=r['name'],v=v,gamma=g,ret=r['retention'],kT=kT,kL=kL,kTm=kTm,kLm=kLm,
                    seed=r['seed'],amp=r['amp'],T=r['T'],shells=r['shells_end'],shells0=r['shells_0']))
    print("%-18s %7.4f %7.4f %7.4f %7.4f  T:%s L:%s (1/g=%.4f)"%(r['name'],v,g,r['retention'],kTm,
          ' '.join('%.4f'%x for x in kT),' '.join('%.4f'%x for x in kL),1/g))
json.dump(out,open('kappa.json','w'),indent=1)
