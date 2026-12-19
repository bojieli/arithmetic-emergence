from pathlib import Path
src=Path('../../round1321/flux/flux.cpp').read_text()
gpu=Path('../../round1307/partition/equilibrium.cu').read_text()
init=gpu[gpu.index(' double u0,u1,tail;'):gpu.index('  for(int j=0;j<125;j++){',gpu.index(' double u0,u1,tail;'))]
init=init.replace('params%d','../../round1307/partition/params%d').replace('profile%d','../../round1307/partition/profile%d').replace('name[32]','name[128]').replace('double r=i*h,G=r*A*exp(-.5*r*r/(W*W)),y=r/s;', 'double r=i,y=r/s;')
src=src[:src.index(' f=fopen("../../round1316/interference/params')] + ' double m0=.4156269377774534,m1=.3594356706798569,s=atof(argv[4]);int ell=atoi(argv[5]);alpha=beta=0;\n'+src[src.index(' vector<Field> a'):]
src=src[:src.index(' for(int k=0;k<=8*n')] + init+src[src.index('  for(int j=0;j<N;j++){',src.index(' for(int k=0;k<=8*n')):]
src=src.replace('[k/8]','[i]').replace('l?B:A','l?A1:A0').replace('l?m1:m0','l?f1:f0').replace(' fclose(f);\n auto drift',' auto drift')
Path('balance.cpp').write_text(src)
