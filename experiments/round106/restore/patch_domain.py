from pathlib import Path
p=Path('refined.cu')
s=p.read_text()
s=s.replace('int center,int tick){','int center,int tick,int elapsed){')
s=s.replace('int R=5*tick;', 'int R=elapsed<=4?max(5*tick,126-5*elapsed):5*tick;')
s=s.replace('if(tick<25&&max(0,max(-5-x,x-4))+max(0,max(-25-y,y-20))+max(0,abs(w)-1)>R)return;', '''bool old=max(0,max(-5-x,x-4))+max(0,max(-25-y,y-20))+max(0,abs(w)-1)<=5*tick;
 bool broad=elapsed<=4&&(max(0,abs(x)-110)+max(0,abs(y)-125)+abs(w)<=5*(4-elapsed));
 if(!old&&!broad)return;''')
s=s.replace('int left=t<=4?25:25-phase-t,R=5*left,','int left=25-phase-t,R=t<=4?max(5*left,126-5*t):5*left,')
s=s.replace('src,bad,center,left);','src,bad,center,left,t);')
p.write_text(s)
