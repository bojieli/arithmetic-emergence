from check import *
def sample():
 print('q r n min_direct min_window nonpositive_windows max_comm')
 for q in [5,25]:
  for r in range(1,q//2+1):
   if gcd(q,r)>1:continue
   for n in (1,8,128):
    k=.20890894205034952/n**2;h=1+.20890894205034952-k
    rows=[eig(q,r,j*pi/8/q,l*pi/8/q,k,h)for j in range(9)for l in range(j+1)]
    direct=min(b-a for row in rows for a,b in zip(row,row[1:]))
    windows=[min(row[i+1]for row in rows)-max(row[i]for row in rows)for i in range(q-1)]
    # [X,Y^5] norm / |phase|
    print(q,r,n,'%.6g %.6g'%(direct,min(windows)),sum(t<=0 for t in windows),'%.6g'%(2*abs(sin(pi*5*r/q))))
if __name__=='__main__':sample()
