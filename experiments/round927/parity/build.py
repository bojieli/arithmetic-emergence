from pathlib import Path
base=Path('../../round906/scatter')
s=(base/'local.cpp').read_text().replace('double D,cut,cut2;', 'double D,cut,cut2; V mask;')
s=s.replace('int n,double radius)', 'int n,double radius,bool source)').replace('Y,B,n,cut);','Y,B,n,cut,true);').replace('Z,C,n,cut2);','Z,C,n,cut2,false);')
s=s.replace('F.step(u,n);','''if(source){
   graph(Y.f,w);
   for(int k=0;k<N;k++) for(int i=0;i<L;i++){
     int j=k*L+i;
     v[j]+=mask[i]*(w[j]-v[j]);
   }
 }
 F.step(u,n);''').replace('Row S,R,Y,Z;', '''mask.resize(L);
 for(int i=0;i<L;i++){
  double q=min(1.,max(0.,(atof(argv[9])+8-i*h*.712768189823743)/16));
  mask[i]=q*q*q*(10+q*(-15+6*q));
 }
 Row S,R,Y,Z;''')
Path('mask.cpp').write_text(s)
s=(base/'local.py').read_text().replace("'./local'","'./mask'").replace('*sys.argv[5:7]','*sys.argv[5:8]').replace("f'local{code}r{sys.argv[5]}b{sys.argv[6]}_", "f'mask{sys.argv[7]}_{code}_{sys.argv[5]}_")
Path('run.py').write_text(s)
