from pathlib import Path
s=Path('rotate.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for p,dt in [('ab',.1),('cb',.1),('ab',.05)]:
    for j in (0,1,2,-2,-1):
        yield(p,220,j,'only',2,dt,1100)
    yield(p,220,0,'none',2,dt,1100)
'''+s[s.index('def run(job)'):]
s=s.replace("l=int(kind[6:]);f+=taper[...,None,None,None]*(np.roll(part,l-j,axis=-1)-part)","f=taper[...,None,None,None]*part if kind=='only' else np.zeros_like(f)")
s=s.replace("if kind=='uniform':X[0]+=scale-1","X[0]-=profiles['b'][1]/D")
Path('only.py').write_text(s)
