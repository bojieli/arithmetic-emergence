from score import *
summary(['cost9.txt','cost6.txt','sixth.txt'])
q=np.genfromtxt('events.txt')
for m in (1,2):
 h=q[q[:,1]==m]
 t=h[:,2]/4;d=abs((h[:,3]+3-62+62)%125-62)
 print('mode',m,'t,dist,lead,energy quantiles')
 for r in (t,d,d-c*t,-h[:,4]):
  print(np.quantile(r,[0,.25,.5,.75,1]))
 print('counts t<40,100, lead>10 and total',sum(t<40),sum(t<100),sum(d-c*t>10),len(t))
 for t in (125,1250):
  def load(f):
   w=np.genfromtxt(f,names=True,dtype=None,encoding=None)
   return w[(w['it']==t)&(w['mode']==m)]
  r=load('sixth.txt')
  for dt in ([8,16,64] if t==125 else [8,16]):
   z=load('t%d.txt'%dt)
   print('time',t,'vs',dt,'matches',sum(r['path']==z['path']),'med dW',np.median(abs(r['work']-z['work'])))
q=np.genfromtxt('events.txt')
records=np.genfromtxt('sixth.txt',names=True,dtype=None,encoding=None)
for r in records:
 t=q[(q[:,0]==r['seed'])&(q[:,1]==r['mode'])&(q[:,2]<=r['it'])]
 assert len(t)==r['accepted'] and abs(t[:,4].sum()-r['work'])<1.e-12
print('all accepted-switch counts and total work match separate event logs')
