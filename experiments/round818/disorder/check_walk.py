from init import *
sys.path.insert(0,'../../round718/mixing')
import cell
for j in range(4):
 ids,d=data('walk'+str(j))
 a,_=cell.seq(np.random.default_rng(7310+j).choice(list(cell.steps),80000))
 assert np.array_equal(d,cell.b[cell.indices(cell.G)][[cell.I[g] for g in a]])
 assert np.array_equal((4*np.eye(125)-np.eye(125)[ids[:,1:]].sum(1))/8,cell.M)
 for h in [.04,.02]:
  n=int(np.ceil((1.45*240+.5*c*240+56)/h))+4
  shifted=np.roll(d,-40000,axis=0)
  J=np.arange(2*n+1)
  assert np.array_equal(shifted[(J+len(d)-n%len(d))%len(d)],d[40000-n:40001+n])
  print(j,h,n,'walk verified')
