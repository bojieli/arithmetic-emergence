from pathlib import Path
s=Path('../../round998/arithreturn/init.py').read_text()
pos=s.index('    def blocks():')
s=s[:pos]+'''    # Keep the matter transform exactly as before. The pulse is independent of radius.
    pulse=np.zeros((2,len(z)))
    if law!='rest':
        from screen import solve
        cache=Path(f'screened_{h}_{T}.npy')
        if cache.exists():
            screened=np.load(cache)
        else:
            screened=solve(table,h,T,67500,True)
            import os
            temp=Path(f'cache_{os.getpid()}.npy')
            np.save(temp,screened)
            temp.replace(cache)
        assert screened.shape==chi.shape
        for direction in [-1,1]:
            for tau,weight in [(240,1),(450,-2),(660,1)]:
                u=np.clip(.5+(direction*(z+D/2)/c-tau)/120,0,1)
                amp=-.5*direction*weight*dict(plus=.008,minus=-.008)[law]
                pulse[0]+=amp*u**3*(10+u*(-15+6*u))
                pulse[1]+=amp*(30/120)*u**2*(1-u)**2
''' +s[pos:]
i=s.index('                for direction')
s=s[:i]+s[s.index('                # Each label',i):]
s=s.replace('                yield fields','''                if law!='rest':
                    fields+=pulse[:,None,None,:]
                    delta=.5*screened[:,5*m:5*m+5].T[:,None,1:-1]
                    fields[:,:,:,1:-1]+=delta*(pulse[:,None,None,2:]-pulse[:,None,None,:-2])
                yield fields''')
Path('init.py').write_text(s)
s=Path('../../round996/neutral/setup.py').read_text().replace('chi-=chi.mean(0)','chi=np.load("chi.npy") if r=="998" else chi-chi.mean(0)')
Path('setup.py').write_text(s)
