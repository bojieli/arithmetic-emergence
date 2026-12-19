from pathlib import Path
s=Path('finish.py').read_text()
s=s[:s.index('    if sign<0 and np.linalg.det')] + '''
    z=np.linalg.eigh((eff+eff.T)/2)[1][:,0]
    v=(X@eff@z).reshape(L,2*n+1,k)@C.T/r[:,None,None]
    v[:,1:]/=np.sqrt(2)
    v/=np.linalg.norm(v[:,1:3]*r[:,None,None])
    np.savez_compressed('oddseed'+str(h)+'.npz',r=r,v=v)
setup(sys.argv[1],-1)
'''
Path('seed.py').write_text(s)
