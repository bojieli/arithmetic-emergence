from pathlib import Path
src=Path('../../round1321/flux/flux.cpp').read_text().replace('../../round1316/interference/carriers.txt','carriers.txt')
src=src.replace(' auto drift=', ''' double cs[2][5],sn[2][5];
 for(int m=0;m<2;m++)for(int j=0;j<5;j++){
  double phase=2*M_PI*(m+1)*j/5;cs[m][j]=cos(phase)/5;sn[m][j]=-sin(phase)/5;
 }
 auto drift=''')
src=src.replace('   double row[]={', '''   double charge=0;
   for(int r=1;r<n;r++)for(int k=0;k<125;k+=5)for(int m=0;m<2;m++){
    double u=0,w=0,v=0,z=0;
    for(int j=0;j<5;j++){
     double x=a[r].u[k+j],y=p[r].u[k+j];
     u+=cs[m][j]*x;w+=sn[m][j]*x;v+=cs[m][j]*y;z+=sn[m][j]*y;
    }
    charge+=(m+1)*(w*v-u*z);
   }
   double row[]={''')
src=src.replace('   for(auto i:{&a[1],&p[1],&a[100]})fwrite(i,sizeof(Field),1,stdout);','''   double proj[9]={charge/25};
   for(int j=0;j<125;j++)for(int l=0;l<4;l++){
    proj[1+l]+=a[1].u[j]*c[mode][l].u[j]/125;
    proj[5+l]+=p[1].u[j]*c[mode][l].u[j]/125;
   }
   fwrite(proj,sizeof(double),9,stdout);''')
Path('parity.cpp').write_text(src)
src=Path('../../round1321/flux/run.py').read_text().replace('./flux','./parity').replace('9601*383','9601*17').replace('[0,3,5,6]','[4,3,1,2,0,5]')
Path('run.py').write_text(src)
