from pathlib import Path
s=Path('mask.cpp').read_text()
s=s.replace('V mask;', 'V mask; int model;').replace('mask.resize(L);','model=atoi(argv[10]);mask.resize(L);')
s=s.replace('graph(Y.f,w);','''graph(Y.f,w);
   static V a(N*L),b(N*L);
   for(int j=0;j<N*L;j++)a[j]=(1+F.f[j])*B[j];
   graph(a,b);
   for(int j=0;j<N*L;j++)a[j]=.5*m[j]*B[j]+(1+F.f[j])*b[j]-mb[j];''')
s=s.replace('v[j]+=mask[i]*(w[j]-v[j]);','v[j]+=mask[i]*(model==1?-a[j]:(w[j]-v[j]+a[j]));')
Path('control.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./mask'","'./control'").replace('argv[5:8]','argv[5:9]').replace("f'mask{sys.argv[7]}_", "f'mask{sys.argv[8]}{sys.argv[7]}_")
Path('control.py').write_text(s)
