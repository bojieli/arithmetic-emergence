s=open('original.cpp').read().replace('C=125,L=1605','C=625,L=808').replace('nn[C][4]','nn[C][6]').replace('pre[4][C]','pre[4][125]').replace('return (4*y[c][i]', 'return (6*y[c][i]-y[z[4]][i]-y[z[5]][i]')
s=s.replace('double H=atof(argv[5]);bool tangent=H==0;', '''double eps=atof(argv[5]);double H=atof(argv[7]);bool tangent=H==0;
 int l=atoi(argv[6]);assert(N+2<L);double k=2*M_PI/5;
 auto seed=[&](int c,int a,int t){
 int base=c%125;double D=0;
 for(int j=0;j<5;j++)D+=.4*cos(2*k*(base%5-j))*pre[a][base-base%5+j][t];
 return pre[a][base][t]+eps*cos(k*l*(c/125))*D;
 };
 for(int w=0;w<5;w++)''').replace('int c=id(x,y,z)','int c=id(x,y,z)+125*w').replace('=id(x+k,y,z);nn[c][j++]=id(x,y+k,z+k*x);','=125*w+id(x+k,y,z);nn[c][j++]=125*w+id(x,y+k,z+k*x);nn[c][j++]=(c+625+125*k)%625;')
for a in range(4):s=s.replace('pre[%d][c][t]'%a,'seed(c,%d,t)'%a)
s=s.replace('(tangent?360:300)','300')
open('clock.cpp','w').write(s)
