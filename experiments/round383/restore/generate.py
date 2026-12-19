from pathlib import Path
s=Path('intervene.cu').read_text()
s=s.replace('void project(T*q,T*v,int N,T c)','void project(T*q,T*v,int N,T c,T*D)')
s=s.replace(' T S=0,V=0;', ''' T S=0,V=0;
 T re[2]={},im[2]={};
 #pragma unroll
 for(int k=0;k<2;k++){
   for(int z=0;z<5;z++){T a=q[i+z*N]*T(.2);int t=(k+1)*z%5;re[k]+=a*T(cs[t]);im[k]-=a*T(sn[t]);}
 }
 for(int z=0;z<5;z++){
    T d=0;
    for(int k=0;k<2;k++){int t=2*(k+1)*z%5;d+=2*((re[k]*re[k]-im[k]*im[k])*T(cs[t])-2*re[k]*im[k]*T(sn[t]));}
    D[i+z*N]=d;
 }''')
s=s.replace('int first,int bc,T c){','int first,int bc,T c,T*D,T*MD,T gain){')
s=s.replace(' T S=0,L=0,C=0;', ''' T S=0,L=0,C=0;
 T extra[5]={};
 #pragma unroll
 for(int k=1;k<=2;k++){
    T a=0,b=0,e=0,f=0;
    for(int z=0;z<5;z++){
        T u=q[i+z*N]*T(.2),v2=MD[i+z*N]*T(.2);
        int t=k*z%5,h=2*t%5;
        a+=u*T(cs[t]); b-=u*T(sn[t]); e+=v2*T(cs[h]); f-=v2*T(sn[h]);
    }
    for(int z=0;z<5;z++){int t=k*z%5;extra[z]+=(a*e+b*f)*T(cs[t])-(a*f-b*e)*T(sn[t]);}
 }''')
s=s.replace('*(lambda-L)-C);','*(lambda-L)-C)+gain*extra[j];').replace('g*lambda+G.b);','g*lambda+G.b)+gain*T(.125)*D[i]*MD[i];')
s=s.replace(' auto buf=alloc',' T *D=alloc<T>(n),*MD=alloc<T>(n);T gain=atof(argv[16]);\n auto buf=alloc')
s=s.replace('(q,v,N,coeff);','(q,v,N,coeff,D);\n  applyM<<<grid,block>>>(D,MD,N);').replace('bc,coeff)','bc,coeff,D,MD,gain)')
assert s.count('gain')==5
Path('restore.cu').write_text(s)
