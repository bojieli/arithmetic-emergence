from phase import *
n=int(sys.argv[1])
ofs=np.array([0.,-.01,.01,-.08,.08,-.2,.2,-.8,.8,-1.6,1.6,-3.2,3.2])
for tag in ['pure','mixed','weak']:
 a=scan(n,tag,ofs)
 y=np.load(f'../../round1001/gauge/{n}_{tag}_2.npz')['x']
 assert abs(a[0]-y[[8,3],:4]).max()<1e-6
 np.savez(f'init_{n}_{tag}.npz',o=ofs,a=a)
