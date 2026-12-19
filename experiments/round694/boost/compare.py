from score import *
print('name count maxabsppm boost−canonical boost−fourth impulse−canonical analytic4−direct boost−fourth−dacc')
for p in sorted(Path('.').glob('*.dat')):
 if p.stat().st_size==0:continue
 d=np.loadtxt(p)
 if len(d)!=12:continue
 q=np.array(list(score(p.with_suffix('.txt'))))
 if len(q)!=len(d):continue
 t,r,E,S,H,Y,N,cor,I2,I4,ac=d.T
 lim=q[:,6]
 base=E+H
 assert np.array_equal(t,q[:,0]) and np.array_equal(r,q[:,1])
 print(p.stem,len(d),*[round(np.max(abs(v/E))*1e6,6) for v in [lim-base,lim-base-cor,I2-base,I4-lim,lim-base-cor-ac]])
for t in ('sel','rnd'):
 for h in ('.0625','.03125'):
    if not Path(t+'_1_'+h+'.txt').exists():continue
    c=np.array(list(score(f'{t}_1_{h}.txt')))
    b=np.array(list(score(f'{t}_1_{float(h)*2:.8g}.txt'.replace('_0.','_.'))))
    if len(c)==len(b)==12:
        print(t,h,'Richardson raw/corrected',np.max(abs((4*c[:,8:10]-b[:,8:10])/3),0))
