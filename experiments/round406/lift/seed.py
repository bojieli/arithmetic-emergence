s=open('eigen.py').read().replace('for h in [1.,.5]:','for h in [.5]:').replace("  print(label", "  print(label")
exec(s+'''
  i=np.argmax(l.real) if float(label)>1.5 else np.argmin(abs(l))
  vec=b[:n*25,i].reshape(n,25)
  vec=vec/np.max(abs(vec/r[:,None]))
  pert=vec/r[:,None]
  vel=pert*l[i]+w*pert@J.T
  rr=np.arange(602)*.5
  XX=1+np.zeros((602,25))
  XX[:-1]=d['Y'][x,::10].T+np.sqrt(2)*np.cos(4*np.pi*z/5)*d['u'][x,::10].T
  XX[-1]=1-d['E']/(4*np.pi*rr[-1])
  PP=w*(XX@J.T)
  phase=np.exp(2j*np.pi*np.arange(5)/5)[None,:,None]
  for eps in [1e-6,1e-5]:
   q=np.tile((XX-1)[:,None,:],(1,5,1));p=np.tile(PP[:,None,:],(1,5,1))
   q[1:n+1]+=eps*(phase*pert[:,None,:]).real
   p[1:n+1]+=eps*(phase*vel[:,None,:]).real
   np.r_[w,d['E'],q.ravel(),p.ravel()].tofile('seed%s_%s.bin'%(label,eps))
''')
