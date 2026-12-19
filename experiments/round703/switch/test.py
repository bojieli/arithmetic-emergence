from score import *
files={'lo1':'../../round666/window/pole_0.412_1_500_4_2.835.npz','hi1':'../../round666/window/pole_0.414_1_500_4_2.9.npz','lo2':'../../round671/selection/third_0.412_1_500_4_2.75.npz','hi2':'../../round671/selection/third_0.414_1_500_4_2.79.npz'}
for key,file in files.items():
 w,branch,omega,*expected=targets[key]
 t=np.arange(0,300000,10)
 f=np.load(file)
 a=np.zeros((len(t),100),complex)
 a[:,3]=np.exp(-1j*w*t)
 a[:,int(branch)]=np.exp(-1j*(2*w-omega)*t)
 a[:,4:52]=a[:,int(branch),None]
 for i in (52,76):
  for j in (0,1):
   nu=-omega-w*j;k=-np.sqrt(nu**2-(.41562693778*j)**2)
   scale=np.sqrt(-expected[j]*2*(2*w-omega)*240/k)
   v=scale*np.exp(1j*k*np.arange(4))
   a[:,i+4*j:i+4*j+4]=v[None,:]*np.exp(-1j*nu*t[:,None])
   if j==0:a[:,i:i+4]=2*a[:,i:i+4].real
 y=measure(a,key,.05,100000,300000)
 print(key,y)
 assert np.max(abs(y[4:6]/expected[:2]-1))<.001
