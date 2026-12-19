from balance import *
import sys
tag=sys.argv[1]
h=.25 if tag=='dipfine' else .5
N=5 if tag=='dip5' else 4
ws=[round(.387+i*.0002,7) for i in range(13)]
start(h,500,ws,N,tag)
for w in ws:
    try:
        d=np.load(f'{tag}_{w}_{N}.npz')
        r,X=d['r'],d['X']
        A=X[-1]@coeff(N).T
        P=[]
        for j in range(2,N+1):
            mu,W=np.linalg.eigh(M(2*j))
            z=np.exp(2j*np.arcsin(h*np.sqrt((j*w)**2-mu*X[-1,:,0].mean()**2+0j)/2))
            P.extend(8*np.pi/5*j*w*z.imag/h*abs((A[:,j]@W)*r[-1])**2)
        print(tag,w,sum(P),P[0],P[2],sum(P[5:10]),sum(P[10:]),flush=True)
    except FileNotFoundError:continue
