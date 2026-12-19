import numpy as np,sys,csv
from collections import defaultdict
data=defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'retarded.csv')):
 if r['start']!='900':continue
 p=r['p'][::1-2*int(r['side'])]
 if p=='aa' and int(r['side']):continue
 key=(p,r['h'],r['dt'],r['width'],r['kind'])
 data[key][int(r['j'])%5]=[float(r[k])*(1 if k in ('ratio','gradient') else 1e6) for k in ('corrected','kinetic','ratio','gradient','retarded','measured')]
def arr(key):
 return np.array([data[key][i] for i in range(5)])
print('code h dt width kind   mean   std   min   max    f1   f2   K  ratio grad  delta  delta_sd  max_abs_delta')
for key in sorted(list(data)):
 if len(data[key])<5 or len(data[key[:-1]+('pair',)])<5:continue
 a=arr(key)
 e=a[:,0]
 change=e-arr(key[:-1]+('pair',))[:,0]
 ampl=abs(np.fft.rfft(e))[1:]*2/5
 print(*key,*['%.5f'%x for x in [e.mean(),e.std(),e.min(),e.max(),*ampl,*a[:,1:4].mean(0),change.mean(),change.std(),np.max(abs(change))]])
print('matched AB vs BA and other shifts')
for p in ('ab','cb','db','ba','bc','bd','aa'):
 for kind in ('pair','grad','wide'):
    key=(p,'2','0.1','40',kind)
    if len(data[key])<5:continue
    ref=arr(key)[:,0]
    print(p,kind,'delta ppm j=0,1,2,-2,-1',np.round(ref,3))
    for label,other in (('h', (p,'1.5','0.1','40',kind)),('dt',(p,'2','0.05','40',kind)),('w30',(p,'2','0.1','30',kind)),('w50',(p,'2','0.1','50',kind))):
        if len(data[other])<5:continue
        delta=arr(other)[:,0]-ref
        print('  ',label,'mean_shift, max_abs %.5f %.5f'%(delta.mean(),max(abs(delta))))
