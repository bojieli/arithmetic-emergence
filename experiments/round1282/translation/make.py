from pathlib import Path
s=Path('../../round1281/extended/extended.cu').read_text()
s=s.replace('   for(int b=1;b<=4;b++){','''   int R=lround(24*s/h);
   vector<double> tx((R+1)*25),tp(tx.size());
   for(int j=25;j<(R+1)*25;j++){
    double r=(j/25)*h;
    tx[j]=(x[j+25]-x[j-25])/(2*h)-x[j]/r;
    tp[j]=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
   }
   for(int b=1;b<=4;b++){''')
s=s.replace('double total=0,inner=0;','double total=0,inner=0,cross=0,norm=0;')
s=s.replace('if(r<=24*s)inner+=val;','''if(i<=R){
      inner+=val;
      int m=j-b*L;
      double gx=tx[25*i+5*((X+1)%5)+z]-tx[m],gy=tx[25*i+5*X+(z+X)%5]-tx[m],gu=(tx[m]-tx[m-25])/h;
      cross+=tp[m]*p[j]+B*(gu*du+2*tx[m]*x[j]/(r*r))+(gx*dx+gy*dy)/8;
      norm+=tp[m]*tp[m]+B*(gu*gu+2*tx[m]*tx[m]/(r*r))+(gx*gx+gy*gy)/8;
     }''')
s=s.replace('printf(" %.17g %.17g",total*h/25,inner*h/25);','printf(" %.17g %.17g %.17g %.17g",total*h/25,inner*h/25,cross*h/25,norm*h/25);')
Path('translation.cu').write_text(s)
