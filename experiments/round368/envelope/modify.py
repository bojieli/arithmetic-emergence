from pathlib import Path
p=Path('wave.cpp').read_text()
p=p[:p.index(" ifstream fin")]+" for(int i=1;i<=n;i++)rad[i]=i*dx;\n"+p[p.index(" if(mode==0)w[n]=1;"):]
i=p.index(' if(mode==0)w[n]=1;')
p=p[:i]+''' double f=atof(argv[6]),S=4.63519;
 double j=.75*sqrt(f)/(S*S);
 for(int i=1;i<n;i++){
  double r=i*dx;
  q[i]=r*exp(Z(-.75/(S*S),j)*r*r); w[i]=0;
 }
''' +p[p.index(' double A=0;',i):]
i=p.index(' Z b(')
p=p[:i]+''' if(mode==0){
  double g=0,h=0;
  for(int i=1;i<n;i++)h+=norm(q[i])/rad[i];
  for(int i=1;i<n;i++){ g+=norm(q[i]);h-=norm(q[i])/rad[i];w[i]=g+h*rad[i]; }
  w[n]=1;
 }
''' +p[i:]
p=p.replace('cout<<R<<','cout<<f<<" "<<R<<')
Path('gauss.cpp').write_text(p)
