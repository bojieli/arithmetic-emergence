from pathlib import Path
s=Path('acquire.cpp').read_text().split('int main')[0].replace('int twist; constexpr int M=MOD;', 'int twist,M,W,S;').replace('constexpr int S=1728*M;', '').replace('using Field=array<double,S>;', 'struct Field: vector<double>{Field():vector<double>(S){}};')
s=s.replace('(x+12)%12*12+(y+12)%12)*12+(w+12)%12)*M+(z+120)%M','(x+24)%24*12+(y+12)%12)*W+(w+W)%W)*M+(z+27720)%M').replace('144*M','12*W*M').replace('/(12*M)%12','/(W*M)%12').replace('/M%12','/M%W').replace('w>=12)x+=10','w>=W)x+=12').replace('(twist==3?(x*x)%5:twist*x)','(twist*x)').replace('int to[S][6][3];','vector<array<array<int,3>,6>> to;').replace('Graph(int flip){','Graph(int flip):to(S){')
Path('field.cpp').write_text(s+Path('launch.inc').read_text())
