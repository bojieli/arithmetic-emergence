from increments import *
for e in [.008,.004]:
 w=Wave(947,e)
 for q in 'lmp':
    a=read(947,e,q)[:,1]
    for T in [450,720,958]:
        t=w.times[:T]
        x,B=w.best(t)
        l,r=roots(w,t,a[:T],x,B)
        Y=np.linspace(l,r,31)
        xp,f=w.best(T,t,Y)
        slack=(a[:T]+f.max(0)-a[T])*1e6
        print(e,q,T,'slack',[(j,round(slack[j],2))for j in [np.argmin(slack[:-5]),*range(210,T,60)]])
