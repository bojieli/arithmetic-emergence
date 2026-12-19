from response import *
def design(r,q):
 u=[1.]*5
 for _ in range(400):
  z=[u[(j+1)%5]+u[(j-1)%5]+(4+2*cos(tau*r*j/5))*u[j] for j in range(5)]
  u=[a/z[0] for a in z]
 base=K*(8-z[0])
 def frequency(x):return angle(base+lam(x))/.8
 step=1e-5
 v=h*(frequency(q+step)-frequency(q-step))/(2*step)
 w=frequency(q)
 p=previous(base+lam(q)).conjugate()
 return dict(r=r,q=q,cell=u,base=base,frequency=w,speed=v,moving=w-q*v/h,previous=[p.real,p.imag])
def cases():
 tasks=[]
 for r,q,eps in [(1,.2,.2),(2,.2,.2),(1,0,.2),(2,0,.2),(1,-.2,.2),(0,.2,.2),(1,.2,.02),(2,.2,.02),(1,.2,2),(2,.2,2),(1,.2,0)]:
  tasks.append(dict(**design(r,q),amp=eps,m=360,n=800,steps=400,width=8))
 return tasks
if __name__=='__main__':
 Path('cases.json').write_text(json.dumps(cases(),indent=2)+'\n')
 for t in cases()[:6]:print(t['r'],t['q'],t['speed'],t['moving'],t['base'],t['previous'])
