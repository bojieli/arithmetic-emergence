from pathlib import Path
s=Path('collision.py').read_text()
s=s.replace("pure,alt,N,L=0,1,4,300","pure,alt,N,L=0,1,3,300").replace("for sign in [1,-1]:","for sign in [1,-1]:").replace("z0=sign*.00010+1j*(.00905-.4*delta)","z0=.000075+1j*(.00905+(-.4 if sign==1 else 1.2)*delta)")
s=s.replace("save=True;fun(z);save=False","save=True;fun(z);save=False\n   if z.real>2e-5:break")
s=s[:s.index(' jobs=[')]+'''
 jobs=[(i*2.5e-5,.5) for i in range(-8,10)]
 with ProcessPoolExecutor(3) as pool:list(pool.map(run,jobs))
'''
exec(s)
