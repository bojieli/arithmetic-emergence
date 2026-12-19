import numpy as np
def graph(carry):
 a=np.zeros((125,125),bool)
 for i in range(125):
  x,y,z=i//5%5,i//25,i%5
  xx=25*((y+carry*(x==4))%5)+5*((x+1)%5)+z
  yy=25*((y+1)%5)+5*x+(z+x)%5
  for j in [xx,yy]:a[i,j]=a[j,i]=True
 assert np.all(a.sum(0)==4)
 return a

def moment(g):
 return int(np.trace(np.linalg.matrix_power(g.astype(int),5)))

models=[graph(0),graph(1)]
moments=list(map(moment,models))
assert moments[0]!=moments[1]
print('traces of A^5',moments)
