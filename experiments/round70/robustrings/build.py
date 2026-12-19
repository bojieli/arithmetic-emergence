from pathlib import Path
s=Path('../../round68/compact/wave.cu').read_text()
s=s.replace('P=125, D=29','P=125, D=37').replace('dual,core,r2','dual,core,global_route,r2')
s=s.replace('int digit=ring(x,m,axis,power,stage,stats);','int digit=m.global_route?route(power,stage,x[(axis+1)%3],x[(axis+2)%3],M):ring(x,m,axis,power,stage,stats);')
s=s.replace('__global__ void observe',Path('clock.cu').read_text()+'\n__global__ void observe')
s=s.replace('       data[8]+=a*c;', '''       for(int j=0;j<4;j++){
           int w=l*P+message[r+P*j];
           data[29+j]+=a*(Q[w]-Mv)-b*(U[w]-Mu);
           if(j<2){
              data[33+j]+=a*(u[w]-mu)+b*(p[w]-mv);
              data[35+j]+=a*(p[w]-mv)-b*(u[w]-mu);
           }
       }
       data[8]+=a*c;''')
s=s.replace('struct Cache{','struct Cache{double clock[302];')
s=s.replace('m.core=rate/100;m.h=.2;m.dual=1;m.K=.25;', '''m.global_route=rate/10000==2;bool tuned=rate/10000==1;
 double K=(rate%10000)/4096.;
 m.core=36;m.h=.2;m.dual=1;m.K=tuned?K:.25;''')
s=s.replace('m.c2=1.01;','m.c2=tuned?1+.04*K:1.01;')
s=s.replace('double *u,*v,*w,*q,*Q;', 'double *u,*v,*w,*q,*Q,*clockbuf;CK(cudaMalloc(&clockbuf,302*8));')
s=s.replace('    m.r2=-1;','    m.K=K;m.r2=-1;')
s=s.replace('       if(tick%50==0||tick==215){','''       if(tick%2==0)neutral<<<1,256>>>(u,v,m,tick*m.dt,clockbuf+tick);
       if(pilot&&tick==300)CK(cudaMemcpy(cache.clock,clockbuf,302*8,cudaMemcpyDeviceToHost));
       if(tick%50==0||tick==215){''')
# preserve R68 positions then append extra moments, then clock on last row
s=s.replace('for(double y:sum){if(!isfinite(y))exit(5);printf(" %.17g",y);}', 'for(int i=0;i<29;i++){if(!isfinite(sum[i]))exit(5);printf(" %.17g",sum[i]);}')
s=s.replace('%.17g\\n",h0','%.17g",h0').replace('xs,xg,xsa,xga,csa,cga);','''xs,xg,xsa,xga,csa,cga);
           for(int i=29;i<D;i++)printf(" %.17g",sum[i]);
           if(tick==300){
               double series[302];CK(cudaMemcpy(series,clockbuf,302*8,cudaMemcpyDeviceToHost));
               for(double x:cache.clock)printf(" %.17g",x);
               for(double x:series)printf(" %.17g",x);
           }
           printf("\\n");''')
s=s.replace('int R=(rate%100)*5;', 'int R=0;').replace('int r2=(pulse&&rate!=0)?R*R:-1;','int r2=pulse?0:-1;')
s=s.replace(' CK(cudaFree(map));',' CK(cudaFree(clockbuf)); CK(cudaFree(map));')
Path('wave.cu').write_text(s)
p=Path('gpu.py');s=p.read_text()
s=s[:s.index('    for axis,mode')]+'''    regular=[(1,b) for b in range(-2,3)]+[(-2,-2),(-2,0)]
    for mode in (0,16,64,4,256,1,512,1024):
        for a,b in regular:yield 0,a,b,mode,*cell()
    for k in (0,4,64,1024):
        for a,b in [(1,-2),(1,2),(-2,-2),(-2,0)]:yield 0,a,b,20000+k,*cell()
    for k in (4,16,64):
        for a,b in regular[:5]:yield 3,a,b,k,*cell()
        for a,b in regular:yield 0,a,b,10000+k,*cell()
'''+s[s.index('def launch('):]
p.write_text(s.replace('compact68','fixed70'))
