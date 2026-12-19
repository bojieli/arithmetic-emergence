import motion as m,numpy as np
from scipy.signal import savgol_filter
for n in [969,990]:
    for window in [33,65,97]:
        m.demod=lambda x,p:(savgol_filter(x,window,4),)
        m.record.cache_clear()
        a,b=m.parity(n)
        g,k,u,v=m.train(n)
        x=m.F(m.record(947,'high'),947,120,m.c/m.C)
        tr=m.predict(x,g,k)
        y,e=m.parity(1006)
        print(n,window,'g,k',g,k,'pred miss',m.vals(tr),'obs 1006',m.vals(y))
        if n==990:
            adj=m.predict(.026*m.qstep(450)-.009*m.qstep(660),g,k)
            print('R1041 compensated predicted',m.vals(y+e+adj),m.vals(-y+e-adj))
