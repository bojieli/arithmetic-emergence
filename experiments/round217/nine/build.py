from pathlib import Path
s=Path('fresh18.cpp').read_text().split('#include <algorithm>')[0]
s=s.replace('z+=(twist*x)*(a/2);','if(flip&1)z=3*((z/3+(a/2)*x+18)%3)+z%3;else z+=3*x*(a/2);')
s=s.replace('if(w<0||w>=10)x+=10*flip;', 'if((w<0||w>=10)&&(flip&2)){if(flip&1)z=3*(z/3)+(z%3+3+a/3)%3;else z+=a/3;}')
Path('field.cpp').write_text(s+Path('test.inc').read_text())
