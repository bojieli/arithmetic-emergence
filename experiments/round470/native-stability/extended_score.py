import numpy as np,glob
for f in sorted(glob.glob('ext*.dat')+glob.glob('ext*.txt')):
 d=np.loadtxt(f,skiprows=1)
 t=d[:,0];print(f,'through',int(t[-1]))
 def block(x,a,b):
  z=np.where((t>a)&(t<=b))[0]
  return [np.mean(x[z]),np.min(x[z]),np.max(x[z]),np.polyfit(t[z],x[z],1)[0]]
 if f.endswith('txt'):
  for i in range(0,int(t[-1]),15000):
   if i+15000<=t[-1]:
    k=block(np.log(d[:,1]/d[0,1]),i,i+15000)
    print(i+15000,'peak %.6g late slope %.7g'%(np.exp(k[2]),k[3]))
 else:
  for i in range(0,int(t[-1]),5000):
   if i+5000<=t[-1]:
    m=[block(d[:,j],i,i+5000) for j in (1,4,5,6)]
    print(i+5000,'peak %.6g E50mean %.7f E100mean %.7f E200mean %.7f'%(m[0][2],m[1][0],m[2][0],m[3][0]))
 np.savez_compressed('series/'+f+'.npz',sample=d[::25],data=d[:,:7])
