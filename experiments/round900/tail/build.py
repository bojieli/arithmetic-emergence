from pathlib import Path
base=Path('../../round885/slow')
src=(base/'slow.cpp').read_text().replace('double D=dt*dt;', '''double D=dt*dt;
 double radius=atof(argv[8]),width=atof(argv[9]);
 V mask(L);
 for(int i=0;i<L;i++){
   double z=step(60*((i*h-abs(radius))/width+.5));
   mask[i]=radius>0?z:1-z;
 }''').replace('gate?drive','gate?mask[i]*drive')
Path('tail.cpp').write_text(src)
src=(base/'run.py').read_text().replace('s=float', 'radius,width,gate,margin=[int(sys.argv.pop(1)) for _ in range(4)]\nsys.argv.extend([str(gate),str(margin)])\ns=float').replace('./slow','./tail').replace('T,gate,margin,s','T,gate,margin,s,radius,width').replace('{tag}_{s}','{radius}_{width}_{gate}_{margin}_{tag}_{s}')
Path('run.py').write_text(src)
