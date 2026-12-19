from pathlib import Path
s=Path('source.cpp').read_text().replace('N=1204','N=5504').replace('double pre[2][4002][25]','double pre[2][5504][25]').replace('ifstream in(argv[1],ios::binary);in.read((char*)pre,sizeof(pre));assert(in);','').replace('n=round((edge+200)/h);','''double width=atof(argv[10]),drag=atof(argv[11]);
 n=round((edge+width)/h);
 ifstream in(argv[1],ios::binary);for(auto& arr:pre)in.read((char*)arr,(n+1)*25*sizeof(double));assert(in);
 ''').replace('exp(-dt*.25*pow(max(0.,(r[i]-edge)/200),3))','exp(-dt*drag*.5*pow(max(0.,(r[i]-edge)/width),3))').replace('rr=round(4*r[k])','rr=k').replace('assert(!rev&&!wy);','assert(!rev);').replace('round(2/dt)','round(10/dt)').replace('roots[j]*','roots[((seed==2?2:1)*j)%5]*')
s=s.replace('if(k>round(100/h))continue;', 'if(k>round(100/h))continue;')
Path('test.cpp').write_text(s)
s=s.replace('seed==1?sin(p*z+.7*i):cos(2*p*z)','seed==1?sin(p*z+.7*i):seed==3?sin(2*p*z):cos(2*p*z)')
Path('test.cpp').write_text(s)
