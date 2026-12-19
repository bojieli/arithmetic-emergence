from pathlib import Path
s=Path('cover.cpp').read_text().split('Z measure')[0]
s=s.replace('S=10000','S=25000*W/10').replace('constexpr int S','constexpr int W=WIDTH; constexpr int S')
s=s.replace('(x+20)%20','(x+50)%50').replace('*10+(w+10)%10','*W+(w+W)%W').replace('i/500,y=i/50%10,w=i/5%10','i/(50*W),y=i/(5*W)%10,w=i/5%W')
s=s.replace('if(w<0||w>=10)x+=10*flip;', 'if(w<0||w>=W){x+=a/3*10*(flip/5);z+=a/3*(flip%5);}')
s=s.replace('l/500+l/50%10+l/5%10','l/(50*W)+l/(5*W)%10+l/5%W')
Path('field.cpp').write_text(s+Path('probe.inc').read_text())
