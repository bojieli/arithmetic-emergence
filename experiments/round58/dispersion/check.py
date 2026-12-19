from forecast import *
def reference():
 data=load('rest300.txt')
 out=[]
 for line in Path('overlap.txt').read_text().splitlines():
  vals=list(map(float,line.split()))
  R,d,v,j,t=vals[:5]
  ref=data[int(R)][int(j)][round(t*5)+(300 if j<2 else 0)]
  out.append(max(abs(x-y) for x,y in zip(vals[5:],ref)))
 print('rest R57 max discrepancy',max(out))
 assert max(out)<1e-10
if __name__=='__main__':reference()
