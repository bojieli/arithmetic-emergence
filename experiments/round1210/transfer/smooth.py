from run import *
p=Path('transfer.cpp').read_text()
a=p.index('  for(int k=0;k<N;k++)a[k]+=')
b=p.index(' };',a)
p=p[:a]+'''  const double co[]={0,8./5,-1./5,8./315,-1./560};
  for(int j=0;j<5;j++)for(int l=0;l<n;l++){
   int k=j*n+l;
   double lap=0;
   for(int d=1;d<=4;d++)
     lap+=co[d]*(x[k+(l+d<n?d:d-n)]+x[k+(l>=d?-d:n-d)]-2*x[k]);
   a[k]+=B*lap/(h*h);
  }
'''+p[b:]
Path('smooth.cpp').write_text(p)
subprocess.run(['clang++','-O3','-std=c++17','-ffast-math','-mcpu=native','smooth.cpp','-o','smooth'],check=True)
def task(a):
 j,k,s,c=a
 fn=name(j,0,k,s,c)
 if fn.exists():return
 cmd=['./smooth',str(2.**-j),'1',str(int(s>=0)),'0','8',str(k),str(c),'12',str(speeds[s])]
 q=np.frombuffer(subprocess.check_output(cmd),dtype=float).reshape(1441,12)
 assert np.isfinite(q).all() and np.array_equal(q[:,0],np.arange(1441)/8)
 np.savez_compressed(fn,q=q)
 print(a,flush=True)
with ThreadPoolExecutor(2) as pool:list(pool.map(task,[(j,k,s,c) for j in (2,3) for k in (1,2) for s in (-1,3,2,1,0) for c in range(2+(s>=0))]))
