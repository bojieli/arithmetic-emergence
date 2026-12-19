from pathlib import Path
s=Path('parent.cpp').read_text()
s=s.replace('q[3]=p[3]=amp*(1-h);q[4]=p[4]=amp*h;', '''double spread[5]={.45,.12,.2,.17,.06},zero[5]={.5,-.25,0.,0.,-.25};
 for(int z=0;z<5;z++){
  double w=h==0?spread[z]:h==1?.2:h==4?zero[z]:(1+.8*cos(2*M_PI*(h-1)*z/5))/5;
  q[z]=p[z]=amp*w;
 }''')
s=s.replace('for(int d:{24,48})for(double amp:{.03,-.03,.1})for(double h:{0.,.05,.25,.5})','for(int d:{40})for(double amp:{.02,-.08})for(int h=0;h<5;h++)')
Path('model.cpp').write_text(s)
