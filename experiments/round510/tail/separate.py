from pathlib import Path
s=Path('run.py').read_text()
s=s[:s.index('def jobs')]+'''def jobs():
 for D,h,dt in [(220,2,.1),(220,1.5,.1),(220,1,.1),(220,2,.05),(300,2,.1)]:
    for tag in ('a','b'):
        yield(tag*2,0,0,'solo',h,dt,1100)
    for kind in (['sep','flip'] if h==2 and dt==.1 else ['sep']):
        for j in (0,1,2,-2,-1):yield('ab',D,j,kind,h,dt,1100)
'''+s[s.index('def run(job)'):]
s=s[:s.index("        if center>0")]+'''        neutral=f.mean(-1,keepdims=True)
        taper=np.cos(.5*np.pi*np.clip((rr-70)/30,0,1))**2
        taper[rr>=100]=0.
        f=neutral+taper[...,None,None,None]*(f-neutral)
'''+s[s.index("        f[:,:,0]*=scale"):]
s=s.replace("kind=='reverse'","kind=='flip'").replace("if kind in ('rest','uniform','mirror')","if kind=='solo'").replace('else 155','else 195')
Path('sep.py').write_text(s)
