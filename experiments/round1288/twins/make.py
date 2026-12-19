from pathlib import Path
s=Path('../../round1287/passive/passive.cu').read_text().replace(' int js[]={j,nx[j],px[j],ny[j],py[j]};',''' int xp=nx[j],xm=px[j];
 if(blockIdx.y%2){
  if(j/5%5==4)xp=(xp+25)%125;
  if(j/5%5==0)xm=(xm+100)%125;
 }
 int js[]={j,xp,xm,ny[j],py[j]};''')
s=s.replace('vector<double>x(2*L),p(2*L);','int BATCH=atoi(argv[6])==9?4:2;vector<double>x(BATCH*L),p(BATCH*L);')
s=s[:s.index('   for(int c=0;c<1;c++){')]+'''   for(int c=BATCH-1;c>=0;c--){
    double eps=c<2?.01:0.;
    x[z+c*L]=x[z]+eps*G*dis[0][j];
    p[z+c*L]=p[z]+eps*G*vel[0][j];
   }
''' +s[s.index('  }\n }\n double *a,*v;'):]
s=s.replace('dim3 grid((L+127)/128,2)','dim3 grid((L+127)/128,BATCH)').replace('for(int b=0;b<2;b++)','for(int b=0;b<BATCH;b++)')
s=s[:s.index('    printf("%.1f')]+'''    double row[375];int count=0;
    for(int i=radius-1;i<=radius+1;i++)for(int j=0;j<125;j++)
     row[count++]=1+x[offset+125*i+j]/(i*h);
    if(fwrite(row,sizeof(double),375,stdout)!=375)return 2;
''' +s[s.index('   }\n  }\n  if(t==lround'):]
Path('twins.cu').write_text(s)
