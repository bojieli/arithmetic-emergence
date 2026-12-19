from acquire import *
def windgroups():
 for q in [1,-1,0]:
  jobs=[]
  for a in range(-1,5):
   for b in range(-1,5):
    jobs.append((a,b,0,.001,.05,32))
    if q==1 and min(a,b)>=0:
     jobs.extend([(a,b,0,0,.05,32),(a,b,1,.001,.05,32)])
  yield (20,q),jobs
 for L in [40,80]:
  yield (L,1),[(2,b,0,.001,.05,32) for b in range(5)]
def generate():
 s=Path('field.cpp').read_text()
 s=s.replace('double env=L==1?1.:1+.25*cos(dx*j);','double env=1;').replace('cos(delta*mod(w+shift))','cos(delta*mod(w+shift)+dx*j)')
 s=s.replace('void sample(){\n  weight(u);','void sample(){\n  acc(u,v2);')
 s=s.replace('double K=0,G=0,F=0,M=0;','double K=0,G=0,F=0,M=0,rate=0,left=0,right=0;')
 s=s.replace('K+=y*y/2;', '''K+=y*y/2;
    left-=.5*c2*(p[ax[i][0]]+y)*(x-l)/dx;
    right-=.5*c2*(p[ax[i][1]]+y)*(r-x)/dx;
    rate+=y*v2[i]+.5*sc*((x-l)*(y-p[ax[i][0]])+(x-r)*(y-p[ax[i][1]]));
    double m=0,dp=0;
    for(int j=i-i%5;j<i-i%5+5;j++)dp+=p[j]/5;
    for(int j:adj[i]){
     double diff=x-u[j];
     m+=(.5-g*B[i])*diff*(y-p[j])-.5*g*db[i]*dp*diff*diff;
    }
    rate+=kappa*m;''')
 s=s.replace('double v[4]={K/N,G/N,M/N,F/N};','double v[5]={K/N,G/N,M/N,F/N,(rate+(right-left)/dx)/N};').replace('fwrite(v,8,4,stdout);','fwrite(v,8,5,stdout);')
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/run'
  Path(t+'/wind.cpp').write_text(s)
  subprocess.run(['c++','-std=c++17','-O3',t+'/wind.cpp','-o',exe],check=True)
  for group,jobs in windgroups():
   inputs=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j))+'\n' for j in jobs)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(jobs)*20*group[0]
   raw.extend(v);print(group,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('winding.bin').write_bytes(raw.tobytes())
if __name__=='__main__':generate()
