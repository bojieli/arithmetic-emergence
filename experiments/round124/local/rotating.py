from pathlib import Path
src=Path('../../round122/infrared/rotating.py').read_text().split("with open('rotating.txt'")[0]
src=src.replace("c=float(Path('c.txt').read_text().split()[-1])","").replace('mu*S[j]','mu*S[j]**power')
exec(src)
g=[2/(1+eta),2*eta/(1+eta),2*eta/(1+eta),2/(1+eta)]
_,free,_=parts(init())
def make(p,N,a,beta):
 global power
 power=p
 A=a/N**1.5
 J=gam*A*A*lam*sum(g[i]*sum(abs(t)**2 for t in u) for i,u in enumerate(free))/10
 pred=(J/(beta*sum(r**(p+1) for r in g)))**(1/p)
 m2=p*beta*pred**(p-1)*sum(r**(p+1) for r in g)/sum(r*r for r in g)
 X=init()
 X[:20]=[pred*r for r in g for j in range(5)]
 X=solve(X,beta,A)
 m,q,z=parts(X)
 r=max(map(abs,residual(X,beta,A,True)));peak=max(abs(m[i][j])+A*abs(q[i][j]) for i in range(4) for j in range(5))
 mean=sum(map(sum,m))/20
 row=(p,N,a,beta,A,X[-1],X[-1]-init()[-1],r,peak,mean,pred,mean/pred,m2,N*sqrt(m2/D))
 return row,X
if __name__=='__main__':
 with open('rotating.txt','w') as out:
  print('p N a beta amplitude theta phase_change max_residual tube_bound mean pred ratio pred_mu2 c_eff',file=out)
  for p in [3,5]:
   for N in [10,20,40,80,160]:
    for a in [7.5,15,22.5]:
     for beta in [.25,1,4]:
      row,_=make(p,N,a,beta)
      print(*row,file=out)
