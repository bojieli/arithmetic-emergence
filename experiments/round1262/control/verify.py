from score import *
for L in [4,100,259]:
 d=np.array(delays(L))
 f=abs(np.exp(2j*np.pi*d[:,None]/np.array([532,1020])).mean(axis=0))
 print(L,'factors at 532,1020',f)
a=list(csv.DictReader(open('scores.csv')))
r=list(csv.DictReader(open(source/'scores.csv')))
for key in ['peak','age','final']:
 x=[float(z[key]) for z in a if z['L']=='4']
 y=[float(z[key]) for z in r if z['L']=='4']
 assert len(x)==len(y)==168
 print(key,max(abs(np.subtract(x,y))))
 assert np.allclose(x,y,atol=1e-10,rtol=1e-10)
for L in [4,100,259]:
 subset=[z for z in a if z['L']==str(L) and z['h']=='0.5' and z['start']=='0']
 for k in ['peak','age']:
  z=max(subset,key=lambda a:abs(float(a[k])))
  es,t,T,_=measure(.5,L,int(z['b']))
  y=es[z['y']]-es.get(z['x'],0.)
  if k=='age':print(L,k,z['x'],z['y'],z['b'],t[abs(y).argmax()],max(abs(y)));continue
  n=0;peak=0.
  for i in range(len(t)):
   j=np.searchsorted(T,T[i]-32+1e-10,side='right')
   if not j:continue
   peak=max(peak,max(abs((y[i]-y[:j])/(T[i]-T[:j])))*1e6)
   n+=j
  assert abs(peak-abs(float(z['peak'])))<1e-7
  print(L,k,z['x'],z['y'],z['b'],z['l'],z['r'],peak,n)
