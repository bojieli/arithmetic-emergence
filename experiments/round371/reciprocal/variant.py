from pathlib import Path
s=Path('motion.cu').read_text().replace('__constant__ double dprof','__constant__ double quadH;\n__constant__ double dprof')
s=s.replace('t+T(.5)*t*t','t+T(quadH)*t*t').replace('exp(-t-.5*t*t)','exp(-t-quadH*t*t)').replace('exp(t+.5*t*t)','exp(t+quadH*t*t)')
s=s.replace('return Hexp(T(.5)*HT(4*HT(x)));','T a=C(x);return 1/(a*a);').replace('l=HT(4*t)','l=1+2*T(quadH)*t').replace('f+=g*(1-l*l)','f-=g*l')
s=s.replace(' CK(cudaMemcpyToSymbol(dprof',' double hcoef=atof(argv[15]); CK(cudaMemcpyToSymbol(quadH,&hcoef,sizeof(double)));\n CK(cudaMemcpyToSymbol(dprof')
assert s.count('quadH')==7
Path('vary.cu').write_text(s)
