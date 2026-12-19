from pathlib import Path
src=Path('metric.cu').read_text()
src=src.replace('__global__ void evolve',r'''
__device__ double coeff(double y,double r,bool conf){
 double c=(.8-.1*log(y*y))/r;
 return conf?c:sqrt(c);
}
__global__ void evolve''')
src=src.replace('double2* z,double r){','double2* z,double r,double nextR,double *old,unsigned long long* extremes){')
src=src.replace('    double2 g=z[i];',r'''
    double N=sqrt(s/r);
    if(a.variant==0){
        atomicMin(extremes,(unsigned long long)__double_as_longlong(N));
        atomicMax(extremes+1,(unsigned long long)__double_as_longlong(N));
    }
    if(a.variant>=3){
        bool conf=a.variant==4;
        double chi=conf?s/r:1/N;
        double nextChi=coeff(p[i],nextR,conf);if(!conf)nextChi=1/nextChi;
        double tp=.5*(chi+nextChi),tm=.5*(chi+old[i]);old[i]=chi;
        double flux=conf?s/r:N;
        int nb[6]={xm,xp,ym,yp,wm,wp};
        double re=0.,im=0.;
        for(int e=0;e<6;e++){
            int jn=nb[e];
            double weight=.5*(flux+coeff(u[jn],r,conf))*(e>=4?H:1.);
            double2 a1=v[jn];
            double sign=(e==2?-1.:1.);
            if(e==2||e==3)a1=make_double2(co[ph]*a1.x-sign*si[ph]*a1.y,co[ph]*a1.y+sign*si[ph]*a1.x);
            re+=weight*(a1.x-f.x);im+=weight*(a1.y-f.y);
        }
        double2 g=z[i];double pot=conf?s*s/r:N*r;
        z[i]=make_double2(f.x+(tm*(f.x-g.x)+D*(re-pot*f.x))/tp,
                          f.y+(tm*(f.y-g.y)+D*(im-pot*f.y))/tp);
        return;
    }
    double2 g=z[i];''')
src=src.replace('int offset,int num){','int offset,int num,double amp){')
src=src.replace('    vector<double4>',r'''    double *old;unsigned long long *extremes;
    CK(cudaMalloc(&old,8ULL*M));CK(cudaMalloc(&extremes,16ULL*T));
    vector<double4>''')
src=src.replace('type<=2','type<=4')
src=src.replace('        int q=probe>2;', '        int q=probe>2;')
src=src.replace('type<0?0.:lo','type<0?0.:amp')
src=src.replace('        init<<<B,256>>>',r'''        vector<double> ini(M,1.);CK(cudaMemcpy(old,ini.data(),8ULL*M,cudaMemcpyHostToDevice));
        vector<double> ext(2*T,0.);for(int i=0;i<T;i++)ext[2*i]=1.e12;
        CK(cudaMemcpy(extremes,ext.data(),16ULL*T,cudaMemcpyHostToDevice));
        init<<<B,256>>>''')
src=src.replace('            evolve<<<B,256>>>(spec,u,p,v,z,r);','')
src=src.replace('            swap(u,p);', '            evolve<<<B,256>>>(spec,u,p,v,z,r,.8-.1*log(rn*rn),old,extremes+2*t);\n            swap(u,p);')
src=src.replace('        for(int t=0;t<T;t++){\n            double4 val={};','''        CK(cudaMemcpy(ext.data(),extremes,16ULL*T,cudaMemcpyDeviceToHost));
        for(int t=0;t<T;t++){
            double4 val={};''')
src=src.replace('%.17g %.17g\\n",L,extent','%.17g %.17g %.17g %.17g\\n",L,extent').replace('t+1,lo,target,val.x,val.y,val.z,val.w','t+1,amp,excess(amp,h,dt),val.x,val.y,val.z,val.w,ext[2*t],ext[2*t+1]')
src=src.replace('    CK(cudaFree(u));','    CK(cudaFree(old));CK(cudaFree(extremes));CK(cudaFree(u));')
src=src.split('    if(argc==8)')[0]+'''    for(double a:{0.,.06,.006,-.006,.0006,-.0006,.00006,-.00006,.000006,-.000006})suite(60,60,.2,1.,2,0,5,a);
}
'''
print(src)
