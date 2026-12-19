from pathlib import Path
s=Path('../../round60/slowgate/wave.cu').read_text()
s=s.replace('int M,N,axis,mix,dual;', 'int M,N,axis,mix,dual,r2,ctr[3];')
s=s.replace('__device__ inline double rhs',Path('local.cu').read_text()+'\n__device__ inline double rhs')
s=s.replace('int pos[3]={x,y,w},step=P;', 'int pos[3]={x,y,w},step=P;int q2=radius2(pos,m);')
s=s.replace('lap+=m.K*(a+b);en+=.5*m.K*(a*a+b*b);','''int d=delta(k-m.ctr[j],M);
    double cp=(q2<=m.r2&&q2+1+2*d<=m.r2)?0:m.K;
    double cm=(q2<=m.r2&&q2+1-2*d<=m.r2)?0:m.K;
    lap+=cp*a+cm*b;en+=.5*(cp*a*a+cm*b*b);''')
s=s[:s.index('__global__ void gate')]+Path('layer.cu').read_text()+s[s.index('__global__ void observe'):]
s=s.replace('Model m;','Model m{};m.r2=-1;')
s=s.replace(' for(int pilot=', ''' int *map,*stats;double* scratch;
 CK(cudaMalloc(&map,4*(N/P)));CK(cudaMalloc(&stats,5*4));CK(cudaMemset(stats,0,5*4));
 CK(cudaMalloc(&scratch,2048*8));
 auto H=[&](){
    meter<<<2048,256>>>(u,v,m,dz,scratch);
    double work[2048];CK(cudaMemcpy(work,scratch,sizeof(work),cudaMemcpyDeviceToHost));
    double sum=0;for(double x:work)sum+=x;return sum;
 };
 for(int pilot=''')
s=s.replace('    int frame=0;', '''    m.r2=-1;
    double h0=H(),sw=0,swabs=0,gw=0,gwabs=0;
    int frame=0;''')
s=s.replace('           printf("\\n");','''           double ht=H();
           int stat[5];CK(cudaMemcpy(stat,stats,sizeof(stat),cudaMemcpyDeviceToHost));
           if(stat[4])exit(12);
           printf(" %.17g %.17g %.17g %.17g %.17g %.17g %d %d %d %d\\n",h0,ht,sw,swabs,gw,gwabs,stat[0],stat[1],stat[2],stat[3]);''')
s=s[:s.index('       int frames=1;')]+'''       bool pulse=active&&offset<10;
       int R=abs(rate)*5;
       int r2=(pulse&&rate!=0)?R*R:-1;
       double current=0;bool measured=false;
       if(m.r2!=r2){
          if(!pilot)current=H();
          if(pulse)for(int j=0;j<3;j++)m.ctr[j]=(int)round(m.v*tick*m.dt*(axis==3?1./sqrt(3.):double(j==axis))/m.h);
          m.r2=r2;
          if(!pilot){
              double before=current;
              current=H();sw+=current-before;swabs+=abs(current-before);measured=true;
          }
       }
       if(!pilot&&pulse){
          int k=op%4,j=(op/4+1+k%2)%3,n=k==0?a:k==1?b:k==2?-a:-b;
          if(n&&(offset<9||abs(n)==2)){
              if(!measured)current=H();
              makemap<<<(N/P+255)/256,256>>>(map,m,j,n,offset,rate<0,stats);
              apply<<<blocks,256>>>(u,v,w,q,map,N);swap(u,w);swap(v,q);
              double change=H()-current;gw+=change;gwabs+=abs(change);
          }
       }
       kick<<<blocks,256>>>(u,v,w,m,dz,m.dt);swap(u,w);
       kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
    }
 }
 CK(cudaFree(map));CK(cudaFree(stats));CK(cudaFree(scratch));
'''+s[s.index(' for(auto ptr:{u,v,w,q,Q})'):]
Path('wave.cu').write_text(s)
