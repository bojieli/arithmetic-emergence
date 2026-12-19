from pathlib import Path
import subprocess
src=Path('neutral.cpp').read_text().replace('if(t%int(round(10/dt))==0){','''if(t%int(round(2/dt))==0){
 cout<<setprecision(13)<<t*dt;
 for(double rad:{10.,30.,50.}){
  int k=round(rad/h); double first=0,second=0,third=0;
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
   double factor=(i==0?1.9021130325903068:.5877852522924738);
   int c=id(i,j,z);
   first+=x[c][k]*factor*cos(2*p*z);
   second+=x[c][k]*cos(p*j);
   third+=x[c][k]*factor*sin(2*p*z);
  }
  cout<<" "<<first/M<<" "<<second/M<<" "<<third/M;
 }
 cout<<endl;
 }
 if(false){''')
Path('time.cpp').write_text(src)
subprocess.run('g++ -O3 -march=native -ffast-math time.cpp -o time_run',check=True,shell=True)
with open('timing.txt','w') as f:
    subprocess.run('./time_run data/neutralLong.bin y orig 1e-6 .2 2 100000 600 4 600 .08'.split(),stdout=f,check=True)
