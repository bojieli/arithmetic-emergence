from pathlib import Path
s=Path('centroid.cpp').read_text().replace('int main(){','int main(int argc,char**argv){')
s=s.replace(' M=24;L=120;N=49;',' M=atoi(argv[1]);L=atoi(argv[2]);N=2*M+1;int mode=atoi(argv[5]);')
s=s.replace('const double s=.40,mu=.75,alpha=.90;', 'const double s=atof(argv[3]),mu=.75,alpha=atof(argv[4]);')
s=s.replace('array<Z,49>','array<Z,145>').replace('array<Row,5>','array<Row,9>').replace('a<5','a<9').replace('wave=a*.05','wave=(a<=4?a:4-a)*.05')
s=s.replace('array<array<Band,5>,49> bands;','vector<vector<Band>> bands(N,vector<Band>(mode>=2?1:5));')
s=s.replace('if(!(cin>>t>>re>>im>>wt))abort();','if(!(cin>>t>>re>>im>>wt))abort(); if(mode>=2&&bt>0)continue;')
s=s.replace('    bands[z][bt]={U,-I*alpha*U,a+m*b,b,h+m*(d-a)-m*m*b,d-m*b};','''    if(mode>=2){
      double p2=sq(q(i))+sq(q(j))+sq(q(z)),omega=mode==2?sqrt(mass*mass+c2*p2):mass+.5*c2*p2/mass;
      U=X[i]*X[j];
      double angle=.1*omega,co=cos(angle),si=sin(angle);
      // mode 2: KG with constant canonical launch. mode 3: one sign quadratic and p = -i omega/H u.
      double v=mode==2?alpha:omega/H;
      bands[z][bt]={U,-I*v*U,co,H*si/omega,-si*omega/H,co};
    }else {
      Z initial=mode==1?map4(L).initial_p:-I*alpha;
      bands[z][bt]={U,initial*U,a+m*b,b,h+m*(d-a)-m*m*b,d-m*b};
    }''')
Path('tracker.cpp').write_text(s)
