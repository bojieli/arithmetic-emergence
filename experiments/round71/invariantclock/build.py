from pathlib import Path
s=Path('../../round70/robustrings/wave.cu').read_text()
s=s.replace('__global__ void neutral',Path('integrated.cu').read_text()+'\n__global__ void neutral')
s=s.replace('double clock[302];','double clock[302],intrec[1812];')
s=s.replace('CK(cudaMalloc(&clockbuf,302*8));','''CK(cudaMalloc(&clockbuf,302*8));double *intrec,*blocksum;
 CK(cudaMalloc(&intrec,1812*8));CK(cudaMalloc(&blocksum,2048*12*8));''')
s=s.replace('       if(pilot&&tick==300)CK(cudaMemcpy(cache.clock','''       if(tick%2==0){
          integrate<<<2048,256>>>(u,v,m,tick*m.dt,blocksum);
          total<<<1,32>>>(blocksum,intrec+6*tick);
       }
       if(pilot&&tick==300)CK(cudaMemcpy(cache.intrec,intrec,1812*8,cudaMemcpyDeviceToHost));
       if(pilot&&tick==300)CK(cudaMemcpy(cache.clock''')
s=s.replace('               for(double x:series)printf(" %.17g",x);','''               for(double x:series)printf(" %.17g",x);
               double integrated[1812];CK(cudaMemcpy(integrated,intrec,1812*8,cudaMemcpyDeviceToHost));
               for(double x:cache.intrec)printf(" %.17g",x);
               for(double x:integrated)printf(" %.17g",x);''')
s=s.replace('CK(cudaFree(clockbuf));','CK(cudaFree(intrec));CK(cudaFree(blocksum));CK(cudaFree(clockbuf));')
Path('wave.cu').write_text(s)
p=Path('gpu.py');s=p.read_text()
s=s[:s.index('    for mode in')]+'''    for mode in (4,1,16,0,1024):
        for a,b in regular:yield 0,a,b,mode,*cell()
    for k in (4,16):
        for a,b in regular[:5]:yield 3,a,b,k,*cell()
    for a,b in [(1,-2),(1,2),(-2,-2),(-2,0)]:yield 0,a,b,20000,*cell()
'''+s[s.index('def launch('):]
p.write_text(s.replace('fixed70','invariant71'))
