from order import *
for n in (3,5):
    a.s=np.sqrt(1-(n/10)**2);a.tau=a.s*a.t
    paths=[base(0,n),(Path('compact/rest'),Path('compact/'+('wide' if n==5 else 'axial'))),base(1,n)]
    phases=[np.stack([phase(j) for j in pair]) for pair in paths]
    ages=[a.inverse(*p) for p in phases]
    c,i,f=ages
    w=((2/3)**4-.5**4)/(1-.5**4)
    predicted=a.inverse(*(w*phases[0]+(1-w)*phases[2]))
    d=predicted-i
    print('speed',n/10)
    for start,end in [(2000,4000),(4000,6000),(6000,8000),(2000,6000)]:
        k=np.arange(start,end+1)
        j=int(np.ceil(1000/a.s))
        def score(z):
            delta=np.concatenate([(z[i+j:end+1]-z[i])/(a.tau[i+j:end+1]-a.tau[i]) for i in range(start,end+1-j)])
            return delta*1e6
        x=score(c-i);y=score(i-f)
        v=np.linalg.norm(x)/np.linalg.norm(y)
        print(start,end,'phase interp age max',abs(d[k]).max(),'worst interval error',abs(score(d)).max(),'cos',x@y/np.linalg.norm(x)/np.linalg.norm(y),'norm order',brentq(lambda s:ratio(s)-v,-20,20))
