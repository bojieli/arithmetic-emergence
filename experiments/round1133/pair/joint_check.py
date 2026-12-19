from space import *
dirs.update({1155:'joint',1150:'wide',1152:'axial'})
a=traces(1155,1)
b=np.array([phase(1150,'rest',2),phase(1152,'axial',2)])
d=compare(a,b)
def worst(z):
 L=1049
 assert L==int(np.ceil(1000/np.sqrt(.91)))
 return max(np.max(abs(z[i+L:]-z[i])*1e6/(np.arange(L,8001-i)*np.sqrt(.91))) for i in range(2000,8001-L))
with np.load('forecast_joint.npz') as f:
 for key in ['P','Q']:
  print(key,'interval errors');score(d-f[key])
  print(key,'peak difference',worst(d)-worst(f[key]))
 print('phase forecast passes',abs(worst(d)-worst(f['P']))<=20,'all within 500',worst(d)<500)
