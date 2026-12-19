from pathlib import Path
s=Path('motion.cu').read_text().replace('__constant__ double dprof','__constant__ T rho;\n__constant__ double dprof')
s=s.replace('HT(4*HT(x))','HT(4*rho*HT(x))').replace('l=HT(4*t)','l=HT(4*rho*t)').replace('f+=g*(1-l*l)','f+=rho*g*(1-l*l)')
s=s.replace(' CK(cudaMemcpyToSymbol(dprof',' T rcoef=atof(argv[15])-1; CK(cudaMemcpyToSymbol(rho,&rcoef,sizeof(T)));\n CK(cudaMemcpyToSymbol(dprof')
assert s.count('rho')==5
Path('vary.cu').write_text(s)
