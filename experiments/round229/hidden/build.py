from pathlib import Path
s=Path('acquire.cpp').read_text().split('int main')[0].replace('int twist;', 'int twist=2;').replace('1728*M','1440*M').replace(')*12+(w+12)%12',')*10+(w+10)%10').replace('144*M','120*M').replace('/(12*M)%12','/(10*M)%12').replace('/M%12','/M%10').replace('if(w<0||w>=12)x+=10*flip;', 'if((w<0||w>=10)&&z%2)z+=flip*2*(a/3);')
Path('field.cpp').write_text(s+Path('probe.inc').read_text())
