from pathlib import Path
s=Path('../../round1285/finite/finite.cu').read_text()
s=s.replace(' for(int i=1;i<=n;i++){',''' int mode=atoi(argv[7]);
 if(mode){
  double q[25][5]={},w[25][5]={},orig=0,target=0;
  for(int j=0;j<25;j++)for(int y=0;y<5;y++){
   int m=25*y+j;
   orig+=dis[0][m]*dis[0][m]+vel[0][m]*vel[0][m]/.16;
   for(int z=0;z<5;z++){
    double c=.4*cos(2*M_PI*mode*(y-z)/5);
    q[j][y]+=c*dis[0][25*z+j];w[j][y]+=c*vel[0][25*z+j];
   }
   target+=q[j][y]*q[j][y]+w[j][y]*w[j][y]/.16;
  }
  for(int j=0;j<25;j++)for(int y=0;y<5;y++){
   dis[0][25*y+j]=q[j][y]*sqrt(orig/target);
   vel[0][25*y+j]=w[j][y]*sqrt(orig/target);
  }
 }
 for(int i=1;i<=n;i++){''',1).replace('c<2?.01:.005','c<2?.04:.02')
Path('parity.cu').write_text(s)
