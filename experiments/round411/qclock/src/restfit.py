import numpy as np,glob,re
# h-exponent of the rest-frequency error at fixed integrator/dt
rows={}
for fn in sorted(glob.glob('rest/r_b*_y1.txt')):
    mm=re.match(r'r_b([\d.]+)_h([\d.]+)_dt([\d.]+)_y1',fn.split('/')[-1][:-4])
    b,h,dt=mm.group(1),float(mm.group(2)),float(mm.group(3))
    hd=open(fn).readline(); d=np.loadtxt(fn)
    if d.ndim<2 or len(d)<20: continue
    w=float(hd.split(' w=')[1].split()[0]); t=d[:,0]; m=t>=0.2*t[-1]
    ph=np.unwrap(np.angle(d[:,14]+1j*d[:,15]))
    om=-np.polyfit(t[m]-t[m].mean(),ph[m],1)[0]
    rows.setdefault((b,dt),[]).append((h,abs(om/w-1)))
print('Yoshida-4 rest-frequency error |w_meas/w_prof-1| vs spacing')
for k in sorted(rows):
    p=sorted(rows[k]);  hh=np.array([a for a,_ in p]); e=np.array([max(b,1e-12) for _,b in p])
    if len(p)<3: 
        print('b=%s dt=%g :'%k,'  '.join('h=%g %.4e'%(a,b) for a,b in p)); continue
    ex=np.polyfit(np.log(hh),np.log(e),1)[0]
    rat=' '.join('%.1f'%(e[i+1]/e[i]) for i in range(len(p)-1))[::1]
    print('b=%s dt=%-6g'%k,'  '.join('h=%-5g %.4e'%(a,b) for a,b in p),'  ratios(coarse/fine) %s  exponent %.2f'%(
        ' '.join('%.1f'%(e[i]/e[i+1]) for i in range(len(p)-1)[::-1]) if False else ' '.join('%.1f'%(e[::-1][i]/e[::-1][i+1]) for i in range(len(p)-1)), ex))
