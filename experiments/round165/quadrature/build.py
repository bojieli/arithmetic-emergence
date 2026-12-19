from pathlib import Path
R=Path('../../round163/flux')
def sub(a,x,y):
    assert x in a,x
    return a.replace(x,y)
a=(R/'branch.cpp').read_text()
a=sub(a,'sx,s,q,ar,ai','sx,s,q,ar,ai,dr,di')
a=sub(a,'>>ar>>ai){','>>ar>>ai>>dr>>di){')
a=sub(a,'Z up=(Z(ar,ai)-conj(z))/(z-conj(z));','Z v=Z(dr,di), up=(Z(ar,ai)-v*conj(z))/(z-conj(z));')
a=sub(a,'neg=norm(1.-up)','neg=norm(v-up)')
Path('branch.cpp').write_text(a)
s=(R/'acquire.py').read_text().replace('r163flux','r165quad').replace("c['sw'],*","c['sw'],*c['disp'],*")
Path('acquire.py').write_text(s)
a=(R/'free.cu').read_text()
a=sub(a,'double mix,sw,','double dr,di,mix,sw,')
a=sub(a,'>>c.mix>>c.sw){','>>c.mix>>c.sw>>c.dr>>c.di){')
a=sub(a,'u=g0*(left*co+right*si);v=g0*(left*si+right*co);','u=g0*(c.dr*co-c.di*si);v=g0*(c.dr*si+c.di*co);')
a=sub(a,'y=u*q.a-v*q.b;g=u*q.b+v*q.a;','y=g0*(co*q.a-si*q.b);g=g0*(co*q.b+si*q.a);')
a=sub(a,'__global__ void templatefield(Config c,History source,History ref){','''__global__ void charge(Config c,History source,Short*tmp){
 int i=blockIdx.x*256+threadIdx.x;
 Short o={};
 if(i<c.M*c.W){
   int x=i%c.M,w=i/c.M,r=1-c.probe;
   V src=select(source.u[i],r);
   o.a[0]=dot2(src,src);
   double dd[3]={};
   #pragma unroll
   for(int j=0;j<3;j++){
     int d=j==0?1:j==1?4:5;
     dd[j]=2*(1-cos(2*pi*(r+1)*(x%5)*d/5))*o.a[0];
     #pragma unroll
     for(int h=0;h<4;h++){
       V z=minus2(src,select(source.u[neighbor(i,x,w,d,h,c.M,c.W)],r));
       dd[j]+=.5*dot2(z,z);
     }
   }
   o.a[1]=c.K*(.8*dd[0]+.2*dd[1]);
   o.a[2]=c.K*dd[0]+c.H*dd[2];
   o.a[3]=cross2(src,select(source.p[i],r))/c.h;
 }
 for(int j=0;j<4;j++){
   double v=sumblock(o.a[j]);if(!threadIdx.x)tmp[blockIdx.x].a[j]=v;
 }
}
__global__ void templatefield(Config c,History source,History ref){''')
a=sub(a,'Short *tmp,*records,*extra;', 'Short *tmp,*records,*extra,*densities;')
a=sub(a,'OK(cudaMalloc(&extra,','OK(cudaMalloc(&densities,(steps+1)*sizeof(Short)));OK(cudaMalloc(&extra,')
a=sub(a,'templatefield<<<nb,256>>>','charge<<<nb,256>>>(c,a[1],tmp);collapse<4><<<1,256>>>(nb,tmp,densities+t);templatefield<<<nb,256>>>')
a=sub(a,'vector<Short> y(steps+1),','vector<Short> rates(steps+1);OK(cudaMemcpy(rates.data(),densities,(steps+1)*sizeof(Short),cudaMemcpyDeviceToHost));vector<Short> y(steps+1),')
a=sub(a,'for(double t:a2[i].a)cout<<" "<<t;', 'for(double t:a2[i].a)cout<<" "<<t;for(double t:rates[i].a)cout<<" "<<t;')
a=sub(a,'OK(cudaFree(extra));','OK(cudaFree(densities));OK(cudaFree(extra));')
Path('free.cu').write_text(a)
