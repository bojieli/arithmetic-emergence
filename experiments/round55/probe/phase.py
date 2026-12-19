from pathlib import Path
src=Path('probe.cu').read_text().split('int main(int argc,char**argv){')[0]
src=src.replace('double drive,double bg){','double drive,double bg,int delay){')
src=src.replace('for(int t=0;t<=1200;t++){','for(int t=-delay;t<=1200;t++){')
src=src.replace('t<50?pow(sin(M_PI*t/100.)','(t+delay)<50?pow(sin(M_PI*(t+delay)/100.)').replace('M_PI*freq*t/400),nullptr','M_PI*freq*(t+delay)/400),nullptr')
src=src.replace('(i<20?120:160)+2*i','(i<20?600:800)+10*i+delay')
src+='''int main(){
 int count;CK(cudaGetDeviceCount(&count));if(count!=1)return 2;
 profile();Model m(200,.8);
 for(int delay=1;delay<=9;delay++){
   observe(m,28,.00345445556640625,0.,delay);
   observe(m,40,.03439736328125001,0.,delay);
   observe(m,22,.00334688720703125,0.,delay);
 }
}
'''
src=src.replace("double ramp=(t+delay)<50?pow(sin(M_PI*(t+delay)/100.)","double ramp=t<50?pow(sin(M_PI*t/100.)",1)
print(src)
