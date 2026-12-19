from score import *
def score(w,Y,dt,R):
 wc,*om=w;out=[]
 for j,y in enumerate(Y):
  x=y[0]
  action=5*np.sin((2*wc-om[j])*dt)/dt*np.linalg.norm(x[4:52] if j==0 else x[100:])**2
  g=[]
  for k in [0,1]:
   p=y[1+k,R+4*k:R+(4 if not k else 24)].reshape(-1,4).T
   F=(16*np.vdot(p[1],p[2])-np.vdot(p[0],p[2])-np.vdot(p[1],p[3])).imag/12
   g.append(-F/(2*action))
  out.extend([*g,sum(g),abs(x[1+j])**2/np.linalg.norm(x[:3])**2])
 return np.r_[out,out[6]/out[2]]
def summarize():
 for dt in ['.025','.05']:
  table=[]
  for key in 'abcd':
   p=Path(f'{key}_{dt}.npz')
   if not p.exists():continue
   d=np.load(p);T=d['windows'][0,1]
   def point(i,j=0,R=52):return score(d[f'w{i}'],d[f'z{i}'][j],float(dt),R)
   wc,o1,o2=d['w0']
   v=point(0)
   print(key,dt,T,'wc',wc,'omega',o1,o2,'spacing',o1-o2)
   print('g01 g11 g1 purity1 g02 g12 g2 purity2 ratio',*['%.9g'%v0 for v0 in v])
   print('alternate ratios other_radius single +2e-6 -2e-6 uncorrected centered early late',point(0,R=76)[-1],*[point(0,j)[-1] for j in range(1,6)],*[point(i)[-1] for i in range(1,len(d['windows']))])
   table.append([targets[key][0],wc,v[-1],targets[key][-1]])
  if len(table)<4:continue
  w,wc,ratio,forecast=np.array(table).T
  print('switch',dt,'target',np.interp(0,np.log(forecast),w),'nominal',np.interp(0,np.log(ratio),w),'carrier',np.interp(0,np.log(ratio),wc),'ratios',ratio,'error',ratio/forecast-1)
if __name__=='__main__':summarize()
