from pathlib import Path
s=Path('original.cu').read_text().replace('constexpr int NS=30;','''constexpr int NS=57;
__device__ double Fpt(double a){
 // 5-point Gauss quadrature of exp(-tanh(q)-.5tanh(q)^2) on [0,a]
 const double x[5]={.046910077030668,.230765344947158,.5,.769234655052842,.953089922969332};
 const double y[5]={.118463442528095,.239314335249683,.284444444444444,.239314335249683,.118463442528095};
 double f=0;
 #pragma unroll
 for(int i=0;i<5;i++){
  double t=tanh(a*x[i]);f+=y[i]*exp(-t-.5*t*t);
 }
 return a*f;
}''')
s=s.replace('int N,int R,int first){','int N,int R,int first,int free_mode){').replace('  double re=0,','  double cr=0,ci=0,cs2=0,ct=0,cv=0;\n  double re=0,')
s=s.replace('   av+=h;ap+=v;', '''   av+=h;ap+=v;
   double Q=free_mode?h:Fpt(h*5)*.2;
   cr+=Q*cs[z];ci-=Q*sn[z];cs2+=Q*cs[(2*z)%5];ct-=Q*sn[(2*z)%5];cv+=Q;''')
s=s.replace('  a.u[26]=', '''  double t=tanh(av),om=free_mode?m:m*exp(t+.5*t*t);
  double ac=om*(cr*cr+ci*ci)+(pe*pe+pm*pm)/om;
  double bc=2*om*(cs2*cs2+ct*ct)+(ur*ur+ui*ui)/(2*om);
  double u1=2*(ci*pe-cr*pm),u2=2*(ct*ur-cs2*ui);
  double wt=ac+2*bc,rot=u1+2*u2;
  a.u[30]=ac;a.u[31]=bc;a.u[32]=u1;a.u[33]=u2;
  a.u[34]=r<=R?ac:0;a.u[35]=r<=2*R?ac:0;
  a.u[36]=r<=R?wt:0;a.u[37]=r<=2*R?wt:0;
  a.u[38]=r<=R?rot:0;a.u[39]=r<=2*R?rot:0;
  a.u[40]=r2*wt;a.u[41]=r2*ac;a.u[42]=r>3*R?bc:0;
  a.u[43]=cv;a.u[44]=r==0?cv:0;a.u[45]=r==0?re:0;
  a.u[46]=r==0?im:0;a.u[47]=r==0?br:0;a.u[48]=r==0?bi:0;
  a.u[49]=r==0?pe:0;a.u[50]=r==0?pm:0;
  a.u[51]=r<=2*R?av:0;a.u[52]=r<=2*R?cv:0;
  a.u[53]=r==0?cr:0;a.u[54]=r==0?ci:0;
  a.u[55]=r==0?cs2:0;a.u[56]=r==0?ct:0;
  a.u[26]=''')
s=s.replace('if(threadIdx.x<NS){int l=threadIdx.x;', 'if(threadIdx.x<NS){int l=threadIdx.x;').replace('buf,N,R,k==0);reduce<<<2048,32>>>','buf,N,R,k==0,lin);reduce<<<2048,64>>>').replace('reduce<<<1,32>>>','reduce<<<1,64>>>')
Path('canon.cu').write_text(s)
