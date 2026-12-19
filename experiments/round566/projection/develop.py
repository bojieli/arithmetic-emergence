from run import *
for k in ['raw','variance','intensity']:
    c=train(k)
    for kw in [dict(t=400),dict(t=650),dict(t=400,n=4),dict(t=400,n=3),dict(t=400,n=2,r=None),dict(t=400,n=1,r=None,d=0),dict(t=400,n=4,fore=True),dict(t=650,n=4,fore=True),dict(t=400,n=8,fore=True),dict(t=650,n=8,fore=True)]:
        errors=[]
        for j in range(5):
            pred=solve(c,c[...,6+j:7+j],idx=np.arange(11)!=j+6,**kw)[0]
            errors.append(max(abs(pred[0]-L[j]),abs(pred[1]-R[j])))
        print(k,kw,max(errors))
