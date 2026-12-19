from run import *
for w in np.linspace(.395,.27,51):
 for j in range(3):
  b,c=blocks(w,j,False,2)
  print('inertia',w,j,False,2,inertia(b),inertia(blocks(w,j,False,2,1)[0]),flush=True)
