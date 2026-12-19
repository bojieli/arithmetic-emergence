# prepend extract header
phase=0
for i in range(0,len(d),10000):
 a=d[i:i+10000]
 b=extract(a)
 if i:
  previous=extract(d[i-1:i+1])[1,3]
  phase+=previous
 b[:,3]+=phase
 phase=b[-1,3]
 for j in range(0,len(a),200):
  t=np.arange(200)*2
  y=b[j:j+200,3]
  w,c=np.polyfit(t,y,1)
  X=np.stack([np.ones_like(t),t-t.mean()]+[f(o*t) for o in (w,2*w,3*w) for f in (np.cos,np.sin)],1)
  u=np.linalg.lstsq(X,b[j:j+200,1:3],rcond=None)[0]
  amp=(u[4]-1j*u[5])/2*np.exp(-2j*c)
  print(*['%.12g'%v for v in [(i+j)*2+200,w,c+w*200,u[0,0],u[0,1],amp[0].real,amp[0].imag,amp[1].real,amp[1].imag]])
