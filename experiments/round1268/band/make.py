from pathlib import Path
s=Path('../../round1267/scale/scale.cu').read_text()
s=s.replace('double dt=atof(argv[3]);','double dt=atof(argv[3]);int exponent=atoi(argv[5]),energy=atoi(argv[6]);')
s=s[:s.index(' for(int h=0;h<B;h++)for(int j=1')] + '''
 int js[]={0,2,4,6,7,9,10,12};
 for(int h=0;h<B;h++){
  int mode=h/8;double A=.009208151015845567*exp2(-js[h%8]);
  double weight[52]={},den=0;
  for(int k=2;k<=K;k++){
   double w=mode==0?0.:mode==1?1.:mode==2?k<K:mode==3?k<=(N-1)/3:mode==4?k<=K/2:mode==5?k==2:mode==6?k==3:mode==7?k==K-1:mode==8?k==K:mode==9?k>K/2:mode==10?1./(k*k):exp(2.-k);
   weight[k]=w;
   den+=w*w*(noise[k].x*noise[k].x+noise[k].y*noise[k].y)*(energy?m[k]/m[1]:1.);
  }
  for(int j=1;j<=K;j++){
   double b=mode==0?0:pow(10.,-exponent)*weight[j]/sqrt(den);
   double re=j==1?1.:noise[j].x*b,im=j==1?0.:noise[j].y*b;
''' +s[s.index('  for(int r=1;'):]
s=s.replace(' Z *a,*b,*g;', ' }\n Z *a,*b,*g;').replace('h/16,h%16','h/8,js[h%8]')
s=s.replace('peak[h]=isfinite(t)?','peak[h]=isfinite(t)&&isfinite(peak[h])?')
Path('band.cu').write_text(s)
