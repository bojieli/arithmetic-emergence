from pathlib import Path
s=Path('../../round157/movingsource/model.cu').read_text()
Path('model.cu').write_text(s)
s=Path('../../round152/equalenergy/sums.cpp').read_text()
s=s.replace('int high;','int high,ref;').replace('while(cin>>width>>high>>re>>im>>fp){','while(cin>>width>>ref>>re>>im>>fp){\n high=0;k=.20890894205034952/(ref*ref);double h=1+.20890894205034952-k;')
s=s.replace('long double J=0,E=0,W=0;', 'long double J=0,E=0,W=0,O[3]={};')
s=s.replace('W+=m*q*q;', '''W+=m*q*q;
    int j0=0;
    for(int d:{1,4,5}){
      auto avg=[&](int r){return .5*(env[u+d*d+2*r*d]+env[u+d*d-2*r*d]);};
      O[j0++]+=.5*m*q*c[i]*(avg(y)+avg(w));
    }''')
s=s.replace('(k*S[0]+S[2])','(k*S[0]+h*S[2])')
s=s.replace('<<.008*W*im/.2<<"\\n";','<<.008*W*im/.2<<" "<<O[0]/W<<" "<<O[1]/W<<" "<<O[2]/W<<"\\n";')
assert 'O[2]/W' in s
Path('sums.cpp').write_text(s)
