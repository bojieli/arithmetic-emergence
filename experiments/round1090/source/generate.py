from pathlib import Path
p=Path('../../round1087/angular')
s=(p/'angular.cpp').read_text()
s=s.replace('N=lround(800/h)','N=lround((atof(argv[7])+400)/h)').replace('i<=N;i++)p[c*n+i]=buf','i*h<=800;i++)p[c*n+i]=buf').replace('sig[i]=.25*dt*pow(max(0.,(r-400)/400)','sig[i]=atof(argv[8])*dt*pow(max(0.,(r-atof(argv[7]))/400)').replace('fopen("pol.bin","rb")','fopen(argv[9],"rb")')
s=s.replace('    bool read=it%lround(50/dt)==0;','''    bool read=it%lround(50/dt)==0;
    if(tangent&&it%lround(2/dt)==0&&l==3){
        double wave[8]={};
        for(int i=0;i<4;i++)for(int c=0;c<C;c++){
            int j=c*n+int((40+i*40)/h);
            wave[i]+=pol[c]*x[j];
            wave[i+4]+=pol[c]*u[j];
        }
        fwrite(wave,8,8,stderr);
    }''')
s=s.replace('    for(int c=0;c<C;c++){\n        int j=c*n;auto a=', '    for(int c=0;c<C;c++){\n        int j=c*n;auto a=')
Path('source.cpp').write_text(s)
Path('polar.py').write_text((p/'polar.py').read_text().replace('1087','1090').replace("'pol.bin'","'p1090.bin'"))
