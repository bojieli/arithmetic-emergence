from score import *
def residual(q):
 a=get('isolated',q)[:,1,6];b=get('pulse',q)[:,1,6]
 z=age(q)[1]
 print(q,'cut phase inverse at artificial endpoints')
 for k in [720,810,900,990,1072,1076,1079]:
  h=CubicSpline(a[:k+1],t[:k+1],extrapolate=False)(b[:k+1])
  print(k,'last four errors',(1e6*(h-t[:k+1])-z[:k+1])[-4:])
 return z
w=residual('l')
for q in ['m','p']:
 try:
  z=residual(q)-w;f=forecast(q)-forecast('l')
  for j in [1080,1079,1076,1072]:
   print(q,j,'slope vs forecast',rate(z,900,j),rate(f,900,j),'RMS',np.mean((z[720:j+1]-f[720:j+1])**2)**.5)
  print('crossings',720+np.where(np.diff(np.sign(z[720:])))[0])
 except FileNotFoundError:pass
