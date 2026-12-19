from pathlib import Path
import numpy as np
import itertools
probes={}
for row in Path('rigid.txt').read_text().splitlines():
 w=row.split()
 if w[0]=='launch':probes[int(w[1]),int(w[2]),w[3]]=list(map(float,w[4:]))
err=0.
for root in [789,790]:
 for path in sorted(Path(f'../../round{root}/volume').glob('*_pair*_.04_*_*.txt')):
    law,job,h,t,dr=path.stem.split('_')
    v=np.loadtxt(path,max_rows=6).reshape(2,3,10)
    for j,R in enumerate([32,40,44]):
        for k,label in [(3,'position'),(6,'both')]:
            err=max(err,abs(v[:,j,k:k+3]-probes[int(dr),R,label]).max())
    print('checked',path.name)
assert err<1e-11
print('max absolute launch error',err)
for sig in [5,6,7]:
 d={}
 for row in Path('moments'+str(sig)+'.txt').read_text().splitlines():
    w=row.split()
    d.setdefault((w[0],int(w[2])),[]).append([float(x)for x in w[-3:]])
 for key,z in d.items():
    print(sig,*key,'n',len(z),'max percentage mean center, mean moment/power, combined moment/power',*abs(np.array(z)).max(0))
rows=[line.split()for line in Path('full.txt').read_text().splitlines()[1:]]
for d in [2,1]:
 def choose(law,mode):
    return {(int(w[1]),int(w[3]),w[5],int(w[6])):np.array(w[7:],float)for w in rows if w[0]==law and int(w[2])==d and w[4]==mode}
 for law in ['tour','xy','rotor','uniform']:
    m=choose(law,'phase' if d==2 else 'fixed')
    if not m:continue
    print('dr',d,law)
    for D,start in sorted(set(x[:2]for x in m)):
        a=lambda tag,radius:m[D,start,tag,radius]
        p=a('pos',40)
        b=a('both',40)
        per=100*(b[0]/p[0]-1)
        spread=[100*np.ptp([a(tag,R)[0]for R in [32,40,44]])/a(tag,40)[0] for tag in ['pos','both']]
        diff=100*(p[0]/a('axis',36)[0]-1) if d==2 else None
        print(D,start,'P K, B K',p[1],b[1],'diff P/axis, B/P',diff,per,'R32–44 spread P, B',*spread,'suppression',p[3]/b[3])
    print('RMS K-1 R40 P B',*[np.mean([(v[1]-1)**2 for (D,lo,tag,R),v in m.items() if tag==name and R==40])**.5 for name in ['pos','both']])
