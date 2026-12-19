from pathlib import Path
import tempfile,subprocess
def source():
 s=Path('origin.cpp').read_text()
 s=s.replace('if(argc>10)nt=atoi(argv[10]);','''double ab=atof(argv[10]),pilot=atof(argv[11]);
 int pshift=atoi(argv[12]),bshift=atoi(argv[13]),origin=atoi(argv[14]),mode=atoi(argv[15]);
 nt=32*d;''').replace('double X=(w-B)*dt;', 'int rel=((w-B-origin+L*2+L/2)%L)-L/2; double X=rel*dt;')
 s=s.replace('double A=.25*','double A=ab*').replace(',D=.25*',',D=ab*').replace('mod(z+w-B)','mod(z+rel+bshift)').replace('mod(w-B))]*polar','mod(rel))]*polar')
 s=s.replace('+probe.real();','+probe.real()+pilot*s.first*cos(delta*mod(2*rel+pshift));')
 start=s.index(' auto read=');end=s.index(' for(int n=0;n<=nt;',start)
 s=s[:start]+''' auto read=[&](int tick){
  fwrite(&peak,sizeof(double),1,stdout);
  for(int w=range;w<L+range;w++){
   int t=mod(w-B);Z amp{};double neutral=0;
   for(int i=0;i<125;i++){double x=u[w][i];neutral+=x/125.;amp+=x*conj(psi[ii(i,t)])*(10/norm2);}
   double vals[2]={neutral,norm(amp)};
   fwrite(vals,8,2,stdout);
  }
 };
'''+s[end:]
 s=s.replace('if(argc>10 && n<2)','if(mode && n<2)').replace('if(argc==10&&','if(!mode&&')
 return s
def build(t):
 exe=t+'/sim'
 subprocess.run(['c++','-O3','-std=c++17','-I.','-x','c++','-','-o',exe],input=source(),text=True,check=True)
 return exe
