from pathlib import Path
s=Path('../../round1206/local/local.cpp').read_text()
s=s[:s.index(' for(int j=0;')]+''' for(int i=0;i<n;i++)for(int j=0;j<5;j++){
  double point[2];
  if(fread(point,8,2,stdin)!=2)exit(3);
  x[j*n+i]=point[0];u[j*n+i]=point[1];
 }
'''+s[s.index(' auto calc='):]
Path('site.cpp').write_text(s)
