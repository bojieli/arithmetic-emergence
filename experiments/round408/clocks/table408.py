import subprocess,re,math,sys
def parse(est):
    out=subprocess.run(['.venv/bin/python','final408.py','all_scores.csv',est],capture_output=True,text=True).stdout
    res={}
    for blk in out.strip().split('\n\n'):
        m=re.search(r'species (\d) amp ([\d.]+) v ([\d.]+)',blk)
        key=(int(m[1]),float(m[2]),float(m[3]))
        c2=float(re.search(r'h\^2: c=([+-][\d.]+)',blk)[1]);c4=float(re.search(r'h\^4: c=([+-][\d.]+)',blk)[1]);c0=float(re.search(r'constant\): ([+-][\d.]+)',blk)[1])
        b=re.search(r'Aitken[^:]*: ([+-][\d.]+) ; last step L540->630: ([+-][\d.]+)',blk)
        dL,dL2=float(b[1]),float(b[2])
        fine=re.search(r'L=540, dt->0: (.*)',blk)[1]
        res[key]=(c2,c4,c0,dL,dL2,fine)
    return res
for est in ('main','simple'):
    r=parse(est);print('\n#',est)
    print('sp amp  v   | h-limit at L=540: h^4 fit / h^2 fit / plateau | box dL (Aitken / last) | e_inf central +- unc')
    for k,(c2,c4,c0,dL,dL2,fine) in sorted(r.items()):
        h=[c4,c0];cen_h=np_mean=sum(h)/2;sp_h=abs(c4-c0)/2
        bx=(dL+dL2)/2;sp_b=abs(dL-dL2)/2
        cen=cen_h+bx;unc=math.sqrt(sp_h**2+sp_b**2+(0.5*abs(c2-c4))**2)
        print('%d  %.1f  %.2f | %+.3f / %+.3f / %+.3f | %+.3f / %+.3f | %+.3f +- %.3f'%(k[0],k[1],k[2],c4,c2,c0,dL,dL2,cen,unc))
