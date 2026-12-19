from pathlib import Path
s=Path('../../round1288/twins/twins.cu').read_text()
s=s.replace('constexpr double B=.95;', 'constexpr double B=.95;\n__device__ __constant__ double speed2[250];')
s=s.replace('double acc=B*','double acc=speed2[125*blockIdx.y+j]*')
s=s[:s.index(' int xp=')]+' int js[]={j,nx[j],px[j],ny[j],py[j]};\n'+s[s.index(' for(int t=0;t<5;t++){'):]
s=s.replace('ceil((sqrt(B)*T','ceil((sqrt(1.12)*T').replace('int BATCH=atoi(argv[6])==9?4:2;', '''int BATCH=2;
 double stiffness[250];
 for(int j=0;j<125;j++){
  stiffness[j]=.72+.1*(atoi(argv[6])%5);stiffness[j+125]=.72+.1*(j%5);
 }
 mt19937_64 gen(129000+atoi(argv[6]));
 shuffle(stiffness+125,stiffness+250,gen);
 CK(cudaMemcpyToSymbol(speed2,stiffness,sizeof(stiffness)));
 if(fwrite(stiffness,sizeof(double),250,stdout)!=250)return 3;
 ''')
s=s.replace('double row[375];int count=0;', '''double row[379]={};int count=4;
    for(int j=0;j<125;j++){
     double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
     for(int m=0;m<4;m++)row[m]+=x[offset+125+j]*w[m]/(125*h);
    }''').replace('375,stdout)!=375','379,stdout)!=379')
Path('multiple.cu').write_text(s)
