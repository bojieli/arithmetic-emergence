from pathlib import Path
s=Path('motion.cu').read_text().replace('__constant__ double dprof','__constant__ T rho;\n__constant__ double dprof')
s=s.replace('HT(4*HT(x))','HT(4*rho*HT(x))').replace('l=HT(4*t)','l=HT(4*rho*t)').replace('f+=g*(1-l*l)','f+=rho*g*(1-l*l)')
s=s.replace(' CK(cudaMemcpyToSymbol(dprof',' T rcoef=atof(argv[15])-1; CK(cudaMemcpyToSymbol(rho,&rcoef,sizeof(T)));\n CK(cudaMemcpyToSymbol(dprof')
assert s.count('rho')==5
Path('vary.cu').write_text(s)
s=s.replace('__constant__ T rho;', '__constant__ T rho;\n__constant__ double quadH;').replace('t+T(.5)*t*t','t+T(quadH)*t*t').replace('exp(-t-.5*t*t)','exp(-t-quadH*t*t)').replace('exp(t+.5*t*t)','exp(t+quadH*t*t)')
s=s.replace(' T rcoef=', ' double hcoef=atof(argv[16]); CK(cudaMemcpyToSymbol(quadH,&hcoef,sizeof(double)));\n T rcoef=')
assert s.count('quadH')==6
Path('vary.cu').write_text(s)
