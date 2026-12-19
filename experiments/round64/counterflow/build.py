"""Derive the self-contained CUDA implementation from R63."""
from pathlib import Path
s=Path('../../round63/localgate/wave.cu').read_text()
s=s[:s.index('__global__ void makemap')]+Path('reflect.cu').read_text()+s[s.index('__global__ void meter'):]
s=s.replace('m.K=.25','m.K=.25').replace('q2<=m.r2&&','m.mix==1&&q2<=m.r2&&').replace('m.mix=1','m.mix=abs(rate)>=100?2:1')
s=s.replace('double *u,*v,*w,*q,*Q;', 'double *u,*v,*w,*q,*Q,*U,*V;').replace('&w,&q}', '&w,&q,&U,&V}').replace('u,v,w,q,Q}', 'u,v,w,q,Q,U,V}')
s=s.replace('auto H=[&](){','auto readH=[&](double*u,double*v){')
s=s.replace('    double h0=H()', '''    if(!pilot&&rate>0){
        CK(cudaMemcpy(U,u,8LL*N,cudaMemcpyDeviceToDevice));
        CK(cudaMemcpy(V,v,8LL*N,cudaMemcpyDeviceToDevice));
    }else if(!pilot){
        CK(cudaMemset(U,0,8LL*N));CK(cudaMemset(V,0,8LL*N));
    }
    double E=0,A=0;
    auto H=[&](){ E=readH(u,v); A=pilot?0:readH(U,V); return E+A; };
    double h0=H()''')
s=s.replace('    int frame=0;', '''    double e0=E,a0=A,es=0,eg=0,esa=0,ega=0;
    int frame=0;''')
s=s.replace('%d %d %d %d\\n",h0','%d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\\n",h0').replace('stat[2],stat[3]);','stat[2],stat[3],e0,a0,E,A,es,eg,esa,ega);')
s=s.replace('int R=abs(rate)*5;', 'int R=(abs(rate)%100)*5;')
s=s.replace('double before=current;', 'double before=current,prev=E;').replace('sw+=current-before;', 'es+=E-prev;esa+=abs(E-prev);sw+=current-before;')
s=s[:s.index('              makemap<<<')]+'''              double prev=E;
              exchange<<<blocks,256>>>(u,v,U,V,m,j,n,offset,stats);
              onsite<<<blocks,256>>>(u,v,U,V,m);
'''+s[s.index('              double change=H()'):]
s=s.replace('gw+=change;','eg+=E-prev;ega+=abs(E-prev);gw+=change;')
s=s.replace('       kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);','''       kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
       if(!pilot){
          kick<<<blocks,256>>>(U,V,q,m,dz,m.dt);swap(U,q);
          kick<<<blocks,256>>>(U,V,nullptr,m,dz,m.dt);
       }''')
Path('wave.cu').write_text(s)
