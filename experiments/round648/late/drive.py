exec(open('extract.py').read().split('for i in range(0,len(d)')[0])
# Estimate carrier using norm-weighted average local phase increment, not endpoint.
out=[]
for i in range(0,len(d),10000):
 a=d[i:i+10000]
 b=extract(a)
 J=b[:,1]+b[:,2]
 for j in range(0,len(a),200):
  t=np.arange(200)*2
  y=b[j:j+200,3]
  w,c=np.polyfit(t,y,1)
  v=J[j:j+200]; v=v-v.mean()
  # extract by direct least squares, discarding other well-separated harmonics
  X=np.stack([np.ones_like(t),t-t.mean()]+[f(o*t) for o in (w,2*w,3*w) for f in (np.cos,np.sin)],1)
  u=np.linalg.lstsq(X,v,rcond=None)[0]
  out.append([(i+j)*2+200,w,*u[4:6],np.mean(b[j:j+200,1]),np.mean(b[j:j+200,2]),np.std(y-w*t)])
out=np.array(out)
for l in out:print(*['%.10g'%v for v in l])
