from pathlib import Path
s=Path('extra.cpp').read_text().replace('round(10/dt)','round(1/dt)').replace('   cout<<endl;', '''   double re=0,im=0;
   for(int z=0;z<5;z++){
    double x=V.x[z][1];
    re+=x*cos(4*M_PI*z/5);im+=x*sin(4*M_PI*z/5);}
   cout<<" "<<re<<" "<<im<<endl;''')
Path('verify.cpp').write_text(s)
