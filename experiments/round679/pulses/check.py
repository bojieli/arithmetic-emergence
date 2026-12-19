import numpy as np
from pathlib import Path
exec(Path('../../round404/geometry/check.py').read_text().split('for amp in')[0])
N=80;h=.25
U=1+.13*np.random.default_rng(679).normal(size=(N,5,5))
n=np.arange(N)[:,None]
x,y,b,z=cell
# Axial blocks of length 5. Preserve all 625 residues on the lifted chain.
base=5*np.arange(N//5)[:,None]+b
q=U[base,x,z]
M=np.zeros_like(q)
G=np.zeros_like(q)
for a in range(3):
    def shiftby(i):return U[(base+i*(a==2))%N,cell[0,idx(a,i)],cell[3,idx(a,i)]]
    for sign in (1,-1):
        for j,c in zip(r,w):M+=c/625000*(q*q-shiftby(j*sign)**2)
        G+=(16*(q-shiftby(5*sign))-(q-shiftby(10*sign)))/(300*h*h)
S=U**2
V=.75*S
for sign in (1,-1):
    V-=(np.roll(S,sign,axis=1)+S[:,np.arange(5)[:,None],(np.arange(5)+sign*np.arange(5)[:,None])%5])/8
    for j,c in zip(r,w):V-=c/625000*np.roll(S,j*sign,axis=0)
W=sum((16*(U-np.roll(U,5*sign,axis=0))-(U-np.roll(U,10*sign,axis=0)))/(300*h*h) for sign in (1,-1))
for a,c in [(M,V),(G,W)]:
    err=np.max(abs(a-c[base,x,z]))
    print('lift max absolute error',err)
    assert err<1.e-13
for f in sorted(Path('data').glob('*.txt')):
    a=np.loadtxt(f)
    phases=np.unwrap(np.angle(a[:,2:7:3]+1j*a[:,3:7:3]),axis=0)
    d=np.diff(phases,axis=0)
    print(f.stem,'minimum, maximum phase step',d.min(),d.max())
    assert d.min()>0 and d.max()<np.pi
    if f.stem in ('none','below','noreply'):
        print('negative A minimum, positive B maximum',min(a[:,1]),max(a[:,4]))
        assert min(a[:,1])>-.0004
        if f.stem!='noreply':assert max(a[:,4])<.0004
    if f.stem in ('main','three','uniform3'):
        for j in (1,4):
            u=a[:,j]*(1 if j==4 else -1)
            peaks=1+np.where((u[1:-1]>u[:-2])&(u[1:-1]>=u[2:])&(u[1:-1]>.0004))[0]
            print('independent peaks',j,peaks)
            assert np.array_equal(peaks+1,np.where(a[:,-1]==(1 if j==4 else -1))[0])
for f in sorted(Path('data').glob('local_*.txt')):
    y=np.loadtxt(f)
    peaks=[]
    for i in [1,4]:
        u=y[:,i]*(-1 if i==1 else 1)
        peaks.append(1+np.where((u[1:-1]>u[:-2])&(u[1:-1]>=u[2:])&(u[1:-1]>.0004))[0])
    print(f.stem,'independent A and B peaks',*peaks)
    if f.stem.startswith('local_5'):
        assert len(peaks[0])==int(f.stem[-1]) and len(peaks[1])==1
