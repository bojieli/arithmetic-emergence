"""Construct R56 once from the R55 baseline for provenance."""
from pathlib import Path
src=Path('../../round55/vectorread/wave.cu').read_text()
src=src.replace('D=27','D=29').replace('message[P*2]','message[P*4]').replace('routes[P*2]','routes[P*4]').replace('for(int j=1;j<=2;j++)routes','for(int j=1;j<=4;j++)routes')
src=src.replace('int axis,int amount){','int axis,int amount,int mode,double time){')
src=src.replace('int a=(axis+1)%3,b=(axis+2)%3;','''int a=(axis+1)%3,b=(axis+2)%3;
 if(mode>0){
   int co[3],r=mode*5;
   for(int j=0;j<3;j++){
      int ctr=(int)round(time*m.v*direction(m.axis,j)/m.h);
      co[j]=center((x[j]-ctr+M)%M,M);
   }
   int r2=r*r-co[a]*co[a]-co[b]*co[b];
   if(r2<co[axis]*co[axis])amount=0;
   else{
      int h=(int)sqrt((double)r2),period=2*h+1;
      amount=(co[axis]+h+amount+2*period)%period-h-co[axis];
   }
 }
 int twist=3*(mode<0?1:-1)*(amount%5);''')
src=src.replace('3*amount*x','twist*x')
src=src.replace('data[8]+=a*c;', '''for(int j=1;j<=2;j++){
           int w=l*P+message[r+P*j];
           data[25+j]+=a*(U[w]-Mu)+b*((F[w]-Q[w])/(2*m.dt)-Mv);
       }
       data[8]+=a*c;''')
src=src.replace('void test(int axis,int a,int b,int gap,double lambda,const int*dz){','''struct Cache{int axis=-1;double* snapshot[8][3]{};};
void test(int axis,int a,int b,int mode,double lambda,const int*dz,Cache& cache){''')
src=src.replace('for(int frame=0;frame<2;frame++){','''if(cache.axis!=axis){
   for(int frame=0;frame<2;frame++){''')
src=src.replace('    CK(cudaMemcpy(frame?R:U,frame?p:u,8LL*N,cudaMemcpyDeviceToDevice));','')
src=src.replace(' for(int t=0;t<=300;t++){',''' int snapshot=0;
 for(int t=0;t<=300;t++){
    advance<<<(N+255)/256,256>>>(u,p,f,m,dz);
    if(t%50==0||t==215){
       double*src[3]={u,p,f};
       for(int j=0;j<3;j++){
          auto &dst=cache.snapshot[snapshot][j];
          if(!dst)CK(cudaMalloc(&dst,8LL*N));
          CK(cudaMemcpy(dst,src[j],8LL*N,cudaMemcpyDeviceToDevice));
       }
       snapshot++;
    }
    swap(p,u);swap(u,f);
 }
 cache.axis=axis;
 }
 CK(cudaFree(u));CK(cudaFree(p));CK(cudaFree(f));
 CK(cudaMemcpy(U,cache.snapshot[0][0],8LL*N,cudaMemcpyDeviceToDevice));
 CK(cudaMemcpy(R,cache.snapshot[0][1],8LL*N,cudaMemcpyDeviceToDevice));
 int frame=0;
 for(int t=0;t<=300;t++){''')
src=src.replace('50+5*gap*i','50+15*i').replace('(U,R,F,scratch,m,dir,n)','(U,R,F,scratch,m,dir,n,mode,t*m.dt)')
src=src.replace('    advance<<<(N+255)/256,256>>>(u,p,f,m,dz);\n    advance','    advance')
src=src.replace('if(t%50==0||t==105){','''if(t%50==0||t==215){
       u=cache.snapshot[frame][0];p=cache.snapshot[frame][1];f=cache.snapshot[frame][2];frame++;''')
src=src.replace('axis,a,b,gap,t/5','axis,a,b,mode,t/5').replace('swap(p,u);swap(u,f);swap(R,U);','swap(R,U);')
src=src.replace('for(auto ptr:{u,p,f,U,R,F,scratch,Q})','for(auto ptr:{U,R,F,scratch,Q})')
src=src.replace('gap=%d','mode=%d').replace('axis,a,b,gap);','axis,a,b,mode);')
src=src.replace(' int axis,a,b,gap;',' Cache cache; int axis,a,b,gap;').replace('test(axis,a,b,gap,lambda,dz);','test(axis,a,b,gap,lambda,dz,cache);')
src=src.replace(' CK(cudaFree(dz));',' for(auto& row:cache.snapshot)for(auto p:row)if(p)CK(cudaFree(p));\n CK(cudaFree(dz));')
src=src.replace('+10*M','+20*M')
Path('wave.cu').write_text(src)
