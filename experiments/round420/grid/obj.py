# Compare the object around the density peak (P lines: charge Jc, energy Ec, frequency wc, rms rmsc
# inside a sphere of radius Rc) with round412's stationary branch at the same charge.
import sys, re, numpy as np
sys.path.insert(0,'/public-tools/grid420')
from match import B
for fn in sys.argv[1:]:
    d=None; rows=[]
    for ln in open(fn):
        if ln.startswith('# grid.cu'):
            if rows: pass
            d=int(re.search(r' d=(\d+)',ln).group(1))
        if ln.startswith('P ') and 'ix=' in ln:
            q=dict(t.split('=') for t in ln.split()[1:] if '=' in t and not t.startswith('ix'))
            rows.append((float(ln.split()[1]),float(q['Jc']),float(q['Ec']),float(q['wc']),float(q['rmsc'])))
    if not rows: continue
    a=B[d]
    print('## %s  d=%d   (branch columns are round412 stationary values at J=Jc)'%(fn,d))
    print('#   %8s %9s %9s %9s %9s | %9s %9s %9s | %7s'%('t','Jc','Ec','wc','rmsc','E_br','w_br','rms_br','Ec/E_br'))
    for (t,J,E,w,r) in rows[-8:]:
        if J<a[0,0] or J>a[-1,0]:
            print('   %8.1f %9.4g %9.4g %9.5f %9.4g |  J outside branch'%(t,J,E,w,r)); continue
        Eb=np.interp(J,a[:,0],a[:,1]); wb=np.interp(J,a[:,0],a[:,2]); rb=np.interp(J,a[:,0],a[:,3])
        print('   %8.1f %9.4g %9.4g %9.5f %9.4g | %9.4g %9.5f %9.4g | %7.3f'%(t,J,E,w,r,Eb,wb,rb,E/Eb))
