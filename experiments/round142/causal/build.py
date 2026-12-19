from pathlib import Path
s=Path('base.cpp').read_text().replace('A=1.5*','A=3.0*').replace('D=1.5*','D=3.0*').replace('nt=170*d','nt=200*d')
s=s.replace(' auto advance=', ''' const double launch=c*c*wave/hypot(omega,c*wave);
 vector<double> prev(nt+1),site(nt+1);
 int known=-1;
 double minimum=1e10;
 auto advance=''').replace('    xpos+=dt*last;', '''    prev[n]=last; site[n]=(loc-B)*dt;
    // Each stored current is only evaluated by the receiver once the data can arrive.
    auto slack=[&](int i){return c*dt*(n-i)-4-4*dt-abs(xpos-site[i]);};
    while(known<n&&slack(known+1)>=0)known++;
    if(known>=0)minimum=min(minimum,slack(known));
    double vel=known<0?launch:prev[known];
    if(abs(vel)>=c||minimum<0)abort();
    xpos+=dt*vel;''')
s=s.replace(' auto read=', ''' vector<double> fir[3];
 for(int l=0;l<3;l++){
    vector<double> row={1};
    for(int j=0;j<8+2*l;j++){
       vector<double> z(row.size()+4);
       for(int i=0;i<(int)row.size();i++)for(int r=0;r<5;r++)z[i+r]+=.2*row[i];
       row.swap(z);
    }
    double total=0; int m=5*d*(1<<l);
    for(int j=-m;j<m;j++)total+=pow(cos(tau*j/(4*m)),16);
    for(auto &x:row)x*=total;
    fir[l]=row;
 }
 auto read=''')
s=s.replace('auto obs=[&](int loc,int rad){','auto obs=[&](int loc,int rad,int mode){').replace('int m=5*d*rad;','int m=mode==2?int(fir[rad].size()/2):5*d*(1<<rad);').replace('j=-m;j<m;j++){','j=-m;j<m+(mode==2);j++){').replace('double h=pow(cos(tau*j/(4*m)),16);Z hk=', 'double h=mode==2?fir[rad][j+m]:pow(cos(tau*j/(4*m)),16);Z hk=')
s=s.replace('for(int r:{1,2,4}){int k=obs(loc,r);cout<<" "<<k;}','''for(int mode=0;mode<3;mode++){
   int origin=mode==1?lround(center+4*launch/(c*dt)):loc;
   cout<<" "<<(origin-L/2)*dt;
   for(int r=0;r<3;r++){int k=obs(origin,r,mode);cout<<" "<<k;}
  }''')
s=s.replace('<<qmin<<endl;', '<<qmin<<" "<<known<<" "<<minimum<<endl;')
Path('wave.cpp').write_text(s)
