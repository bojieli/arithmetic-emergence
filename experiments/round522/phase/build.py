from pathlib import Path
s=Path('../../round510/tail/run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for p in ('ab','cb'):
    for l in (0,1,2,-2,-1):
        for j in (0,1,2,-2,-1):
            if l!=j or j==0:yield(p,220,j,'rotate'+str(l),2,.1,1100)
'''+s[s.index('def run(job)'):]
s=s.replace("f-=taper[...,None,None,None]*part","l=int(kind[6:]);f+=taper[...,None,None,None]*(np.roll(part,l-j,axis=-1)-part)")
Path('rotate.py').write_text(s)
