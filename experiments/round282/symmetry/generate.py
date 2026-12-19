from pathlib import Path
params=Path('original.h').read_text().replace('by,phi;', 'by,phi;int shift,width;').replace('16==scanf','18==scanf').replace('lf",&i','lf%d%d",&i').replace('&phi);','&phi,&shift,&width);')
Path('params.h').write_text(params)
s=Path('original.cu').read_text()
s=s.replace('double v=r.bg*exp(-.5*(X*X+Y*Y)/14400.);',"""double dx=(X==-r.N/2?0:X),dy=(Y==-r.N/2?0:Y);
 double odd=dx*dy*(X*X-Y*Y)/sq(104.*104.);
 double v=r.bg*exp(-.5*(X*X+Y*Y)/(104.*104.))*(1+2*r.shift*odd);""")
s=s.replace('H,scale,a,b','H,scale,scale2,a,b').replace('scale=0.;for','scale2=0.;scale=0.;for').replace('scale+=exp(-.5*t*t);','scale+=exp(-.5*t*t);t=twopi*width*j/N;scale2+=exp(-.5*t*t);')
s=s.replace('sq(step*r.s)*(j*j+k*k))/sq(r.scale)','(sq(step*r.s*j)+sq(step*r.width*k)))/(r.scale*r.scale2)')
Path('direct.cu').write_text(s)
intro,body=s.split('__global__ void realstate')
state,rest=body.split('__device__ int nb')
state=state.replace('double*x,double*p','Jet*x,Jet*p,int part').replace('x[i]=y[i].x+v;p[i]=y[i+r.count].x+v;', '''if(part==0){x[i]=Jet(v,y[i].x);p[i]=Jet(v,y[i+r.count].x);}
 else{x[i].y=y[i].x;p[i].y=y[i+r.count].x;}''')
body,score=rest.split('struct Out')
body=body.replace('const double','const Jet').replace('double*','Jet*').replace('double *','Jet *')
for tag in ('L(Setup','l=0.','v=x[','v=s[','e=v-s','f=1/sqrt','X=x[','sat(','M=0.','v=S-s','H=0.','h=-r.gamma'):
    body=body.replace('double '+tag,'Jet '+tag)
body=body.replace('v/sqrt(1+v*v)','v*invroot(1+v*v)').replace('1/sqrt(1+v*v)','invroot(1+v*v)').replace('sat(double v)','sat(Jet v)')
body=body.replace(',a=r.a,b=r.b;',';double a=r.a,b=r.b;').replace(',n2=r.n*r.n;',';double n2=r.n*r.n;')
body=body.replace('double e=j?b:a,z=e*S,u=1/sqrt(1+z*z)','double e=j?b:a;Jet z=e*S,u=invroot(1+z*z)')
body=body.replace('y[i]={x[i],0.};y[i+r.count]={p[i],0.};','''Jet a=x[i],b=p[i];
 #pragma unroll
 for(int k=0;k<6;k++){y[i+2*k*r.count]={a.get(k),0.};y[i+(2*k+1)*r.count]={b.get(k),0.};}''')
score,main=score.split('void run(Setup r)')
score=score.replace('const double*','const Jet*')
score=score.replace('cd X=y[i],P=y[i+r.count];','''Jet X,Y,P,Q;
 #pragma unroll
 for(int k=0;k<6;k++){
  cd u=y[i+2*k*r.count],v=y[i+(2*k+1)*r.count];
  X.get(k)=u.x;Y.get(k)=u.y;P.get(k)=v.x;Q.get(k)=v.y;
 }
 ''').replace('double value=sq(P.x-slope*X.x)+sq(P.y-slope*X.y);','Jet value=sq(P-slope*X)+sq(Q-slope*Y);')
score=score.replace('sq(X.x)+sq(X.y)','sq(X)+sq(Y)').replace('value*=','value=value*').replace('r.n*r.n,l=n2*','r.n*r.n;Jet l=n2*')
for tag in ('a=l*','c=-n2','W=r.'):
    score=score.replace('double '+tag,'Jet '+tag)
score=score.replace('{value,pot[i]/r.count,.25*h*h*(W+hess[i])/r.count,i?0.:value}','{value.w,pot[i].w/r.count,.25*h*h*(W.w+hess[i].w)/r.count,value.a}')
main=main.replace('r.init();','r.init();r.eps=1.;').replace('double *x,*p','Jet *x,*p').replace('sizeof(double)','sizeof(Jet)').replace('&y,2*N','&y,12*N')
main=main.replace('std::vector<Out> vals(G);','''cufftHandle fft;CK(cufftPlanMany(&fft,2,sizes,nullptr,1,N,nullptr,1,N,CUFFT_Z2Z,12));
 std::vector<Out> vals(G);''')
main=main.replace('for(int a:{1,-1,0})for(int b:{1,-1}){','{\n   for(int part=0;part<2;part++){').replace('r,y,a,b);','r,y,1-part,part);').replace('r,y,x,p);','r,y,x,p,part);\n   }').replace('plan,y,y,CUFFT_FORWARD','fft,y,y,CUFFT_FORWARD')
main=main.replace('r.i,a,b,j/4','r.i,0,0,j/4').replace('CK(cufftDestroy(plan));','CK(cufftDestroy(fft));CK(cufftDestroy(plan));')
Path('jet.cu').write_text(intro+'\n#include "dual.cuh"\n__global__ void realstate'+state+'__device__ int nb'+body+'struct Out'+score+'void run(Setup r)'+main)
path=Path('jet.cu')
s=path.read_text()
s=s[:s.index('        printf(')]+'''        double center;
        CK(cudaMemcpy(&center,&x[(r.N/2)*r.N+r.N/2].a,sizeof(double),cudaMemcpyDeviceToHost));
        printf("%d %d %.20Lg %.20Lg %.20Lg %.20Lg %.17g\\n",r.i,j/4,Q,U,V,Z,center);
'''+s[s.index('      }\n      if(j==512)'):]
path.write_text(s)

p=Path('jet.cu')
s=p.read_text()
a=s.index('        double center;')
b=s.index('      }\n      if(j==512)',a)
s=s[:a]+r"""        printf("%d %d %.20Lg %.20Lg %.20Lg %.20Lg",r.i,j/4,Q,U,V,Z);
        auto record=[&](int dx,int dy){
           double value;
           CK(cudaMemcpy(&value,&x[(r.N/2+dy)*r.N+r.N/2+dx].a,sizeof(double),cudaMemcpyDeviceToHost));
           printf(" %.17g",value);
        };
        record(0,0);
        for(int d:{1,5,37,104,256,511})for(int sig:{-1,1}){
           record(sig*d,0);record(0,sig*d);record(sig*d,sig*d);record(sig*d,-sig*d);
        }
        record(45,99);printf("\n");
"""+s[b:]
p.write_text(s)
