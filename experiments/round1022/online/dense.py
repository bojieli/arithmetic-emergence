from pathlib import Path
s=Path('fractional.py').read_text().replace('for sign in [1,-1]:','for sign in [0,1,-1]:').replace('    standard=ref(a)','''    if sign==0:
        standard=ref(x[:,cl])
        standard[1][:,0]/=16
        continue''')
s=s.replace('    vals=[]','    vals={n:[]for n in [0.,1.e-6,1.e-5,1.e-4]}')
s=s.replace('        v=online(q,y,standard)','')
s=s[:s.index('        err=abs')]+'''        for n in vals:
            v=online(q,y+rng.normal(size=y.shape)*n,standard)
            err=abs(v[:,0]-target)/E*100
            vals[n].append([np.mean(err**2)**.5,np.percentile(err,99),max(err),np.mean(err[(t>10)&(t<2174)]**2)**.5])
    for n,u in vals.items():print(q,hold,sign,n,'mean and worst RMS p99 max interior RMS',np.mean(u,0),np.max(u,0),flush=True)
'''
Path('accurate.py').write_text(s)
