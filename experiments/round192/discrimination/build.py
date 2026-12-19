from pathlib import Path
src=Path('../../round188/medium/corrected.cpp').read_text().replace('struct Grid{','double width_s=3.,kappa=1.;\nstruct Grid{')
src=src.replace('envelope(i,n-d,3)','envelope(i,n-d,width_s)')
src=src.replace('b[i]=S[i]/sqrt(1+S[i]*S[i]);','b[i]=kappa<0?tanh(S[i]):S[i]/sqrt(1+kappa*S[i]*S[i]);')
src=src.replace('double db=1-b[i]*b[i],s=S[i];','double db=kappa<0?1-b[i]*b[i]:pow(1-kappa*b[i]*b[i],1.5),s=S[i];').replace('db*sqrt(db)*M','db*M')
src=src.replace('if(argc!=5)return 1;', 'if(argc!=7)return 1;\n width_s=atof(argv[5]);kappa=atof(argv[6]);')
Path('solver.cpp').write_text(src)
