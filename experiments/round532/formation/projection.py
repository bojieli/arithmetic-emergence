code='<<x[0][k]-avg;\ndouble Uc=0,Us=0,Fc=0,Fs=0;\ndouble sig[3]={};\nfor(int kk=1;kk<=round(100/h);kk++){\n  double w=r[kk]*exp(-r[kk]*r[kk]/1800);\n  double phi=0;\n  for(int c=0;c<M;c++){\n    phi+=x[c][kk];\n    double z=2*p*(c%5);\n    double f=(c<25?1.9021130325903068:.5877852522924738);\n    double ac=cos(z)*w*f,as=sin(z)*w*f;\n    Uc+=x[c][kk]*ac;Us+=x[c][kk]*as;\n    Fc+=a[c][kk]*ac;Fs+=a[c][kk]*as;\n  }\n  for(int j=0;j<3;j++)if(kk==round((10+j*20)/h))sig[j]=phi/M/r[kk];\n}\ncout<<" "<<Uc/M<<" "<<Fc/M<<" "<<Us/M<<" "<<Fs/M;\nfor(double z:sig)cout<<" "<<z;\ncout<<endl;'
from pathlib import Path
import sys
s=Path('run.py').read_text().replace("Path('data')","Path(folder)").replace('range(201,213)','seeds').replace('seed<=208','seed%20<=8')
s=s.replace('exec(src)',"""src=src.replace("Path('cloud.cpp').write_text(s)",'''s=s.replace('D100 one','D100 one Uc Fc Us Fs sigma10 sigma30 sigma50')
s=s.replace('<<x[0][k]-avg<<endl;',code)
Path('cloud.cpp').write_text(s)''').replace("path='data/'","path=folder+'/'").replace('seed in [205,206]','seed%20 in [5,6]').replace('seed in [207,208]','seed%20 in [7,8]')
exec(src)
""").replace('(9001,10)','(9001,17)')
folder=sys.argv[1]
seeds=range(int(sys.argv[2]),int(sys.argv[3])+1)
exec(s)
