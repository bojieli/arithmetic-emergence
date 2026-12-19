from pathlib import Path
s=Path('../../round504/gradient/run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for p,h,dt in [('ab',2,.1),('cb',2,.1),('ab',2,.05),('ab',1.5,.1)]:
    for kind in (['rad','carrier','both','far'] if h==2 and dt==.1 else ['rad']):
        for j in (0,1,2,-2,-1):yield(p,220,j,kind,h,dt,1100)
'''+s[s.index('def run(job)'):]
s=s.replace("if kind in ('pair','uniform','grad','wide','reverse') else 1.","if D else 1.")
s=s[:s.index("        if kind in ('grad'")]+'''        if center>0 and tag=='b':
            u=np.clip((rr-(140 if kind=='far' else 100))/60,0,1)
            taper=np.sin(.5*np.pi*u)**2
            if kind=='both':part=f-f.mean(-1,keepdims=True)
            else:
                k=2 if kind=='carrier' else 1
                basis=np.exp(2j*np.pi*k*np.arange(5)/5)
                part=.4*((f@basis)[...,None]*basis.conj()).real
            f-=taper[...,None,None,None]*part
'''+s[s.index('        f[:,:,0]*=scale'):]
s=s.replace('jobs(int(sys.argv[1]))','jobs()')
Path('run.py').write_text(s)
r=Path('../../round504/gradient/retard.py').read_text()
Path('rate.py').write_text(r[r.index('from score'):r.index("if __name__")])
