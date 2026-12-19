exec(open('run.py').read().split('q=subprocess')[0])
exec('def mode'+open('run.py').read().split('def mode')[1].split('R=np.array')[0])
import tempfile
data=np.load('pilot1.0_0.125.npz')
t=np.arange(721)
source='probe' if sys.argv[3]=='1' else 'model'
if source=='probe':
 x=np.loadtxt('../../round791/uniform/uniform_w200_.04_720_2.txt')
 b=x[(x[:,1]==0)&(x[:,2]==36),7]
else:b=data['B'][:,1,0]
a=CubicSpline(t,b)
A=a.antiderivative()
def dr(z):
 tm=np.maximum(z-r,0);tp=np.minimum(z+r,720)
 B=(A(tp)-A(tm))/(2*np.where(r==0,1,r));B[0]=a(z)
 q=a(tp)+a(tm)-2*B
 return np.stack([B,q,2*r*r/3*a(z,2),q*(abs(z-200/c)<90),q*(r<80),q*(r<32)])
n=6
with tempfile.TemporaryFile() as f:
 f.write(b''.join(pre))
 for z in np.arange(round(T/dt)+1)*dt:dr(z).tofile(f)
 f.seek(0)
 q=subprocess.check_output(['./curvature',str(L),str(h),str(dt),str(T),str(n)],stdin=f)
Z=np.frombuffer(q,'d').reshape(T+1,2+2*n,N if False else 125)
R=np.array([[age(Z[:,k],Z[:,2+n*k+j]) for j in range(n)] for k in range(2)])
np.savez('curves'+source+str(h)+'.npz',R=R,b=b)
for i,z in enumerate(R[1]-R[0]):
 g=CubicSpline(t,z*1e6)(np.arange(381)+200/c)
 print(source,h,i,[round(float(np.polyfit(np.arange(j,k+1),g[j:k+1],1)[0]),3) for j,k in [(0,100),(100,200),(200,280),(280,380)]],np.round(g[::40]-g[0]))
