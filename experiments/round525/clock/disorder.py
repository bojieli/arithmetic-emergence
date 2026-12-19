from pathlib import Path
import numpy as np,subprocess,time
from scipy.optimize import brentq
s=Path('clock.cpp').read_text().replace('D100','D100 one').replace('ifstream in(argv[1]', 'ifstream in(argv[1]')
s=s[:s.index(' ifstream in')]+''' ifstream in(argv[1],ios::binary);
 for(int i=1;i<=n;i++){r[i]=h*i;ir[i]=1/r[i];damp[i]=exp(-dt*drag*.5*pow(max(0.,(r[i]-edge)/width),3));}
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
 int c=id(i,j,z),idx=0;
 for(int l:{-1,1}){nn[c][idx++]=id(i+l,j,z);nn[c][idx++]=id(i,j+l,z+i*l);nn[c][idx++]=id(i,j,z);}
 in.read((char*)(x[c]+1),n*sizeof(double));assert(in);}
'''+s[s.index(' cout<<"t local'):]
s=s.replace('cout<<" "<<sqrt(moment/energy)<<" "<<sqrt(core*h/M)<<endl;', '''double avg=0;for(int c=0;c<M;c++)avg+=x[c][k]/M;
 cout<<" "<<sqrt(moment/energy)<<" "<<sqrt(core*h/M)<<" "<<x[0][k]-avg<<endl;''')
Path('cloud.cpp').write_text(s)
subprocess.run(['g++','-march=native','-ffast-math','-O3','cloud.cpp','-o','cloud'],check=True)
i,j,z=np.unravel_index(np.arange(125),(5,5,5))
A=np.eye(125)
M=4*A
for l in [1,-1]:
    M-=A[25*((i+l)%5)+5*j+z]+A[25*i+5*((j+l)%5)+(z+i*l)%5]
mu,V=np.linalg.eigh(M/8)
V=V[:,np.abs(mu-.41562693777745**2)<1.e-9]
print('rank',V.shape,flush=True)
def launch(job):
    tag,seed=job
    E=18.242752486263; w=100.; h=2
    rng=np.random.default_rng(seed)
    q=rng.normal(size=(3,125));q-=q.mean(axis=1)[:,None]
    if tag=='low':q=q@V@V.T
    if tag=='ref':
        q[0]=np.where(i==0,1.9021130325903068,.5877852522924738)*np.cos(4*np.pi*z/5)*(1+1.e-6*np.cos(2*np.pi*j/5))
    if tag!='mix':q[1:]=0
    f=np.arange(3)[None,:];r=np.arange(601)[:,None]*h
    env=np.exp(-.5*(r/w)**2)
    X=env*(np.cos(r*f/w)@q)
    D=-X*r/w**2-env*((f/w*np.sin(r*f/w))@q)
    def energy(a):
        b=a*X*(2+a*X)
        e=4*np.pi*r[:,0]**2*(.5*(D*a)**2+b*(b@M)/64).mean(1)
        return h/3*(4*e[1::2].sum()+2*e[2:-1:2].sum())-E
    a=brentq(energy,.00001,.1)
    path='data/'+tag+str(seed)
    (r*X*a)[1:].T.tofile(path+'.bin')
    out=open(path+'.txt','w')
    p=subprocess.Popen(['./cloud',path+'.bin','y','orig','0','.2','2','50000','600','4','600','.08'],stdout=out)
    return path,p,out
if __name__=='__main__':
    Path('data').mkdir(exist_ok=True)
    jobs=[(tag,n) for tag in ('low','random','mix') for n in [101,102,103]]+[('ref',0)]
    active=[]
    while jobs or active:
        for path,p,out in active.copy():
            if p.poll() is None:continue
            assert p.returncode==0
            out.close()
            np.savez_compressed(path,y=np.loadtxt(path+'.txt',skiprows=1))
            active.remove((path,p,out))
            print(path,flush=True)
        if jobs and len(active)+int(subprocess.getoutput('ps -C clock --no-headers | wc -l'))<6:
            active.append(launch(jobs.pop(0)))
        time.sleep(1)
