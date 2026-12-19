from pathlib import Path
s=Path('../../round945/impulse/init.py').read_text()
a=s.index('def data(');b=s.index('def prepare(')
s=s[:a]+s[b:]
s=s.replace('    ids,d,chi=data(law)','    table=np.load("walk.npz");ids=table["ids"]')
s=s.replace("((1.45 if law=='tour' else c)*T+178)","(1.45*T+178)")
s=s[:s.index('    ids_z=')]+'''    L=len(z)
    seq=table['v'][35000-half:35001+half]
    assert len(seq)==L
    bonds=table['T'][seq]
    d=np.roll(bonds,-half,axis=0)
    chi=np.zeros_like(bonds)
    chi[1:]=np.cumsum(c*c/bonds[:-1]-1,axis=0)
    chi-=chi.mean(0)
    assert np.max(abs(np.diff(chi,axis=0)-(c*c/bonds[:-1]-1)))<1e-9
    print('extent',L,'max corrector',np.max(abs(chi))*h,file=sys.stderr)
'''+s[s.index('    def blocks():'):]
s=s.replace('dict(low=.004,high=.008)','dict(rest=0.,plus=.008,minus=-.008)')
s=s.replace('                yield fields','''                # Each label gets the leading harmonic spatial corrector on displacement and velocity.
                delta=.5*chi[:,5*m:5*m+5].T[:,None,1:-1]
                fields[:,:,:,1:-1]+=delta*(fields[:,:,:,2:]-fields[:,:,:,:-2])
                yield fields''')
Path('init.py').write_text(s)
