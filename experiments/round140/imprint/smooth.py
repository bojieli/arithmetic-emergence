from pathlib import Path
s=Path('acquire.py').read_text()
insert="""
s=s.replace('  for(int i=0;i<125;i++){\\n   int x=i/25,y=i/5%5,z=i%5;\\n   double A=', '''  for(int i=0;i<125;i++){
   int x=i/25,y=i/5%5,z=i%5;
   double A=''')
s=s.replace(' array<array<int,4>,125> links;', ''' if(d!=8||abs(c*wave/hypot(omega,c*wave)*30)+18+48*dt+2.5>=30)abort();
 // Within distance 20 from launch center, only the clock has support.
 int center=B-lround(c*wave/hypot(omega,c*wave)*30/dt);
 int span=20*5*d;
 for(auto ptr:{&u,&p}){
  auto &y=*ptr;
  vector<Row> tmp(2*span+1);
  for(int pass=0;pass<24;pass++){
   for(int j=-span;j<=span;j++)for(int i=0;i<125;i++){
    double v=0;for(int h=-2;h<=2;h++)v+=y[center+j+h][i];
    tmp[j+span][i]=v*.2;
   }
   for(int j=-span;j<=span;j++)y[center+j]=tmp[j+span];
  }
 }
 array<array<int,4>,125> links;''')
"""
s=s.replace('def job(j):',insert+'\ndef job(j):').replace("out/'data.json'","out/'smooth.json'")
exec(s)
