from pathlib import Path
import subprocess,concurrent.futures,tempfile
p=Path('local.inc').read_text()
p=p.replace('double x) {','double x,int width=8) {',1)
p=p.replace(' double w[8]', ''' if (width<8) {
   int center=(width==1?lround(x/h):int(floor(x/h))+1-width/2)+n/2;
   Read val{};
   for(int j=0;j<width;j++){
     double w=1;
     for(int l=0;l<width;l++)if(l!=j)w*=(x-pos(center+l))/(h*(j-l));
     for(int k=1;k<=2;k++)for(int m=0;m<5;m++)val[k-1]+=safescale*state[center+j][m].u*polar(1.,-2*PI*k*m/5);
   }
   return val;
 }
 double w[8]'''.replace('safescale','(w/5)'))
p=p.replace('for(int mode=0;mode<5;mode++)','for(int mode=2;mode<3;mode++)').replace('Read val=readq(state,x);','for(int width:{8,4,2,1}){Read val=readq(state,x,width);').replace('if(mode<=1)','} if(mode<=1)').replace('path.speed.push_back(raw);','printf(" %.16g",raw);path.speed.push_back(raw);')
src=Path('launch.py').read_text().replace("Path('local.inc').read_text()","p").replace("f'{h}_{k}.dat'","f'compact_{h}_{k}.dat'").replace("for(auto& path:paths) {","for(auto& path:paths) {").replace('for(auto& path:paths) {','{auto& path=paths[2];')
exec(src)
