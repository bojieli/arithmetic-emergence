from pathlib import Path
s=Path('cover.cpp').read_text().split('Z measure')[0].replace('constexpr int S=10000','constexpr int S=4000*M')
s=s.replace('*10+(y+10)%10','*20+(y+20)%20').replace('*5+(z+50)%5','*M+(z+100)%M')
s=s.replace('x=i/500,y=i/50%10,w=i/5%10,z=i%5','x=i/(200*M),y=i/(10*M)%20,w=i/M%10,z=i%M')
s=s.replace('z+=x*(a/2)','z+=(twist==3?(x*x)%5:twist*x)*(a/2)').replace('l/500+l/50%10+l/5%10','l/(200*M)+l/(10*M)%20+l/M%10')
s=s.replace('i+=5','i+=M').replace('l<i+5','l<i+M').replace('u/5','u/M').replace('t/5','t/M').replace('avg/5','avg/M')
Path('acquire.cpp').write_text('int twist; constexpr int M=MOD;\n'+s+Path('launch.inc').read_text())
s=Path('acquire.cpp').read_text().replace('4000*M','1728*M').replace('(x+20)%20*20+(y+20)%20)*10+(w+10)%10','(x+12)%12*12+(y+12)%12)*12+(w+12)%12').replace('200*M','144*M').replace('10*M)%20','12*M)%12').replace('/M%10','/M%12').replace('w>=10','w>=12').replace('(z+100)%M','(z+120)%M')
Path('acquire.cpp').write_text(s)
