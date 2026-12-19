exec(open('score.py').read().split('E=[]')[0])
def partial(q,d,n):
 k='mm' if q=='m' else 'wm'
 a=np.loadtxt(f'interim/{k}{d}').reshape(n,2,3,10)
 assert np.all(a[:,0,1,0]==np.arange(n)) and np.all(a[:,0,1,2]==36)
 b=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,1,6]
 return CubicSpline(b,np.arange(1081),extrapolate=False)(a[:,0,1,6])
for d in [240,300]:
 n=int(np.ceil(2*d/c+160))+2
 try:m=fit(1e6*(partial('m',d,n)-partial('l',d,n)),d)
 except FileNotFoundError:continue
 f=predict(d,1)
 print(d,n,'observed, one-way minus observed, dipole, residual',np.c_[m,f[:,1]-m,f[:,2],f[:,1]-m-f[:,2]])
