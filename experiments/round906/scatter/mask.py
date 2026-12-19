from pathlib import Path
src=Path('charged.cpp').read_text().replace('double D;', 'double D,cut,cut2;')
src=src.replace('Row&Y,V&B,int n)', 'Row&Y,V&B,int n,double radius)').replace('graph(B,mb);','''if(radius>0)for(int i=0;i<L;i++){
  double w=fmin(1.,fmax(0.,.5+(radius-i*h*.712768189823743)/16));
  w=w*w*w*(10+w*(-15+6*w));
  for(int k=0;k<N;k++)B[k*L+i]*=w;
 }
 graph(B,mb);''').replace('int code=atoi(argv[6]);','int code=atoi(argv[6]);cut=atof(argv[7]);cut2=atof(argv[8]);').replace('Y,B,n);','Y,B,n,cut);').replace('Z,C,n);','Z,C,n,cut2);')
Path('local.cpp').write_text(src)
s=Path('charged.py').read_text().replace("'./charged'","'./local'").replace('str(D),str(code)]','str(D),str(code),*sys.argv[5:7]]').replace("f'charged{code}_","f'local{code}r{sys.argv[5]}b{sys.argv[6]}_")
Path('local.py').write_text(s)
