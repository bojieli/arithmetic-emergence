from alias import *
c=Fit()
for i,(x,t,D,L,R,g) in enumerate(obs()):
    for k,result in [('primary',next(predictions(c,x))[1]),('alias',robust(c,x))]:
        d,a,b,_,_,T,gg,ratio=result
        print(k,i,t+400,T-(t+400),d-D,gg/g-1,abs(a-L),abs(b-R),ratio)
