from score import *
rows=[]
for m in tags:
    signals={}
    for key,g in [('0','0'),(m,'0'),(m,sgn[0]),(m,sgn[1])]:
        base=current(key,g)
        a=np.loadtxt(str(base)+'.txt')
        bank=open_bank(str(base)+'.npy')
        for tr in ('axis','K40','K55','K65'):
            x=a[:,vol.columns[tr]]
            signals[key,g,tr]=series(x,vol.sample(bank,x))
    for tr in ['axis','K40','K55','K65']:
        for lo in [38,39,40,41,42,58,59,60,61,62]:
            z=[regress(signals[k,g,tr],lo)for k,g in [('0','0'),(m,'0'),(m,sgn[0]),(m,sgn[1])]]
            r=metrics(*z)
            rows.append(dict(k=m,tr=tr,lo=lo,**r))
            if tr=='K55':print(m,lo,*(round(r[k]*100,5)for k in ['accErr','phaseErr','cCausalErr']),r['passed'])
vol.write('windows.csv',rows)
