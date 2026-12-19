from pathlib import Path
s=Path('centroid.cpp').read_text().replace('int main(){','int main(int argc,char**argv){')
s=s.replace(' M=24;L=120;N=49;',' M=atoi(argv[1]);L=atoi(argv[2]);N=2*M+1;int num=atoi(argv[5]);')
s=s.replace('const double s=.40,mu=.75,alpha=.90;', 'const double s=atof(argv[3]),mu=atof(argv[4]),alpha=.90;')
s=s.replace('array<Z,49>','array<Z,145>').replace('array<array<Band,5>,49>','array<array<Band,5>,145>')
s=s.replace('a<5','a<num').replace('wave=a*.05','wave=a?(a+1)*.05:0')
s=s.replace(' for(int a=0;a<num;a++)for(int n=0;n<T;n++){',''' for(int a=0;a<num;a++){
  double wave=a?(a+1)*.05:0,initial=predict(wave,s,mu,alpha);
  for(int n=0;n<T;n++){''')
s=s.replace('double pos=arg(mom)*L/(2*pi),j=', '''for(int mode=0;mode<2;mode++){
  sig=0;
  double pos=mode?initial+c2*wave*.1*n/alpha:arg(mom)*L/(2*pi),j=''')
s=s.replace('<<a<<" "<<n','<<mode<<" "<<a<<" "<<n')
Path('trace.cpp').write_text(s+'}}\n')
s=Path('trace.cpp').read_text().replace('X[i]=polar(exp(-.25*sq(z/s)),phase);','X[i]=polar(exp(-.25*sq(z/atof(argv[6]))),30*hypot(atof(argv[7]),c*z));')
Path('trace.cpp').write_text(s)
s=Path('strict.cpp').read_text().replace('while(cin>>wave>>s>>mu>>alpha){','double sx,mx;while(cin>>wave>>s>>mu>>alpha>>sx>>mx){').replace('X[i]=polar(exp(-.25*sq(p/s)),phase);','X[i]=polar(exp(-.25*sq(p/sx)),30*hypot(mx,c*p));')
Path('ball.cpp').write_text(s)
Path('trace.cpp').write_text(Path('trace.cpp').read_text().replace('array<Row,5>', 'array<Row,6>'))
