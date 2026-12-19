from pathlib import Path
exec(Path('blind.py').read_text().split('cases=[]')[0].replace('rng.integers(3,9)','120').replace('390)','391)'))
def estimate(a):
 if np.ptp(a)<1e-10:return None
 n=2**int(np.ceil(np.log2(32*len(a))))
 f=abs(np.fft.rfft((a-a.mean())*np.hanning(len(a)),n=n))
 j=1+np.argmax(f[1:])
 if j==len(f)-1:return None
 l,c,r=np.log(f[j-1:j+2]+1e-30)
 delta=.5*(l-r)/(l+r-2*c)
 return Fraction(float((j+delta)/n)).limit_denominator(64)
counts=np.zeros((3,3),int)
total=0
for n in range(5,65):
 for r in range(1,n):
    truth=Fraction(min(r,n-r),n)
    if truth.denominator<4:continue
    y=generate(n,r,False)[:509]
    noise=rng.normal(size=len(y))*np.std(y)
    total+=1
    for i,L in enumerate([127,251,509]):
        for j,v in enumerate([0,.25,1]):
            counts[i,j]+=estimate(y[:L]+v*noise[:L])==truth
print(total,counts)
