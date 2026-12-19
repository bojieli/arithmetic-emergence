from pathlib import Path
s=Path('../../round452/core/core.py').read_text()
s=s.replace("    if kind in ('gas', 'cold'):\n        wk", """    if kind=='native':
        d=np.load(a.ic.split(':')[1])
        grid=(cp.arange(N)-N//2)*dx
        r=cp.sqrt(grid[:,None,None]**2+grid[None,:,None]**2+grid[None,None,:]**2)
        w=cp.clip((L/2-r)/(L/2-0.31*L),0,1)
        w=w*w*(3-2*w)
        for q in range(5):
            for z in range(5):
                for key,v in [('X',Xv),('P',Pv)]:
                    dat=d[key][:,q,z]-(key=='X')
                    v[:,q,z]+=w*cp.interp(r.ravel(),cp.asarray(d['r']),cp.asarray(dat)).reshape(r.shape)
        del r,w
    elif kind in ('gas', 'cold'):
        wk""").replace("    relax_neutral(X, 4","    if kind!='native': relax_neutral(X, 4").replace('(15, 25, 40)','(15, 25, 40, 50)').replace('(15,40,25)','(15,40,50,25)')
assert 'del r,w' in s
Path('native.py').write_text(s)
