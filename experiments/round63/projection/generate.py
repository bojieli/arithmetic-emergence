from pathlib import Path
s=Path('../../round62/reset/reset.cu').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('const double*A,const double*B,','')
sub('int radius,int shift,int blank,Work*cost','int radius,int shift,Work*cost')
sub('double a=(blank?0:A[i]),b=(blank?0:B[i]);','double a=0,b=0;for(int j=i-i%5;j<i-i%5+5;j++){a+=u[j];b+=p[j];} a*=.2;b*=.2;')
sub('double *u,*p,*U,*P,*oscbuf,*plane,*A,*B,*temp1,*temp2;', 'double *u,*p,*U,*P,*oscbuf,*plane,*temp1,*temp2; unsigned long long*errs; CHECK(cudaMalloc(&errs,2*sizeof(unsigned long long)));CHECK(cudaMemset(errs,0,2*sizeof(unsigned long long)));')
sub('&U,&P,&A,&B,&temp1','&U,&P,&temp1')
sub('  if(t==212){CHECK(cudaMemcpy(A,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(B,p,N*8ULL,cudaMemcpyDeviceToDevice));}','')
sub('g,u,p,A,B,temp1,temp2,cen[1],rad,shift,blank,devCost+phase','g,u,p,temp1,temp2,cen[1],rad,shift,devCost+phase')
sub('int main(int argc,char**argv){',r'''
__global__ void audit(Graph g,const double*u,const double*U,Center center,int R,int shift,unsigned long long*errs){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 double X=remainder(double(i%g.m)-center.x,double(g.m)),Y=remainder(double(i/g.m%g.h),double(g.h)),W=remainder(i/g.m/g.h-(center.w-shift),double(g.n));
 double r=.2*sqrt(X*X+Y*Y+W*W);
 if(r>R+1.01)return;
 double retain=r<=R-1?0:r>=R+1?1:pow(sin(TAU*(r-R+1)/8),2);
 double x=0,y=0;
 for(int j=0;j<5;j++){x+=.2*u[5*i+j];y+=.2*U[5*i+j];}
 double err=0;
 for(int j=0;j<5;j++)err=fmax(err,fabs((U[5*i+j]-y)-retain*(u[5*i+j]-x)));
 atomicMax(&errs[0],(unsigned long long)__double_as_longlong(fabs(x-y)));
 atomicMax(&errs[1],(unsigned long long)__double_as_longlong(err));
}
int main(int argc,char**argv){''')
sub('     swap(u,temp1);swap(p,temp2);','''     if(rad){
      audit<<<nb,256>>>(g,u,temp1,cen[1],rad,shift,errs);
      audit<<<nb,256>>>(g,p,temp2,cen[1],rad,shift,errs);
     }
     swap(u,temp1);swap(p,temp2);''')
assert s.endswith(' }\n}\n')
s=s[:-2]+''' double diagnostics[2];CHECK(cudaMemcpy(diagnostics,errs,sizeof(diagnostics),cudaMemcpyDeviceToHost));
 fprintf(stderr,"max mean and centered residue error %.17g %.17g\\n",diagnostics[0],diagnostics[1]);
 if(!(diagnostics[0]<1e-10&&diagnostics[1]<1e-10))return 4;
}
'''
Path('reset.cu').write_text(s)
