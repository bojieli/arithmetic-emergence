import sys,numpy as np
sys.path.insert(0,'../../round1003/screen')
from screen import solve
for r,j,h in [(1014,224500,.02),(985,65000,.02),(969,32500,.04),(990,65000,.04)]:
    a=np.load('../../round1014/location/walk.npz')
    # select fast FFT lengths 3^2*5^5=28125 and 3^2*5^6=140625; choose 3^4*5^4=50625 and 3^3*5^4=16875? use 3^3*5^5=84375 and 3^2*5^5=28125
    n=50625 if h==.02 else 28125
    T=(((n-1)//2-4.5)*h-178)/1.45
    x=solve(a,h,T,origin=j,verbose=True)
    assert len(x)==n
    chi=np.mean(x,axis=1)
    np.save(str(r)+'chi.npy',chi)
    print(r,n,chi.min()*h,chi.max()*h)
    del x
