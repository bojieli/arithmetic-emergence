from pathlib import Path
s=Path('../../round70/localized/localized.cu').read_text()
def sub(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
sub('__global__ void addpulse(','''__device__ double shape(int x,int y,int a,int offset){
 double q=TAU*a*(x%5)/5+offset*TAU/8;
 return cos(q)*sin(TAU*(y%25)/25)+sin(q)*sin(2*TAU*(y%25)/25);
}
__global__ void addpulse(''')
sub('q[idx]+=.01*exp(-.05*r)*cos(tick==0?TAU*angle/5:TAU*a*(x%5)/5+TAU*phase*(y%25)/25);','q[idx]+=.01*exp(-.05*r)*(tick==0?cos(TAU*angle/5):shape(x,y,a,phase));')
sub(' double angle=TAU*a*(x%5)/5+TAU*k*(y%25)/25;\n double q=.04*cos(angle);',' double q=.04*shape(x,y,a,k);')
sub('  for(int j=-5;j<50;j++){\n   int a=j<0?-1:j/10,b=j<0?j+5:j/2%5,phase=j<0?0:1+j%2;','''  for(int j=-6;j<90;j++){
   int a=j<0?-1:j/18,b=j<0?j+5:j/3%6-1,phase=j<0?0:j%3-1;''')
Path('odd.cu').write_text(s)
