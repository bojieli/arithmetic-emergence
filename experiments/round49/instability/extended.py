from seeds import *
for M in (20,40):
    c0,c1,T=prepare(M)
    with open(root/f'extended{M}.txt','w') as f:
        print(M,file=f)
        for x in range(M*M):print(c0[x],c1[x],*[q for v in T for q in [v[x].real,v[x].imag]],file=f)
        for ep in [3e-5,.01]:
            for c,j in [(1,3),(0,3),(0,0)]:
                for v in [0,.4]:print(241,4,1920,v,ep,40 if M==20 else 20,c,j,file=f)
