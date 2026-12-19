from floquet import *
with open(root/'profiles.txt','w') as f:
 for s,d,P in [(2,10,54),(4,20,110),(4,40,218)]:
    for L in (32,64):
        x=profile(20)
        z=profile(s*L,s)
        K=1+2*x['lam']+z['lam']
        for kind in range(3 if L==32 else 1):
            A=turning(d,K,P)[0] if kind==2 else 1
            qprev=trajectory(A,d,K,1)[1]
            print(s,d,L,kind,A,qprev,*map(m.exp,x['logprofile']),*map(m.exp,z['logprofile']),file=f)
