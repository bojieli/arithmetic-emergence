from screen import *
for mode in ['mass','cw']:
    for R,h in [(400.,.25),(800.,.25),(400.,.125)]:
        G=b.Grid(3,R,h)
        configure(G,MU*.5,mode)
        p=np.load(f'{mode}-0.5-{R}-{h}.npz')
        for J in (38.395782,44.477068):
            t=b.newton(G,p['Y'],p['u'],J=J,tol=1e-12)
            assert t
            print(mode,b.fmt(b.summary(G,t)),inertia(G,t),flush=True)
