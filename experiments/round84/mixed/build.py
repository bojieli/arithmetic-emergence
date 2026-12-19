from pathlib import Path
s=Path('paired_source.cu').read_text()
s=s.replace(' int q=atoi(argv[1]),wide=atoi(argv[4]);',' int q=atoi(argv[1]),wide=atoi(argv[4]);')
s=s.replace('for(int a=-1;a<=2;a++)for(int b=-1;b<=2;b++){','for(int a=-1;a<=-1;a++)for(int b=-1;b<=2;b++){')
s=s.replace('if(!wide&&(!a||!b))continue;','if(!wide&&b!=0)continue;')
s=s.replace('drive,2*(t>=32','drive,Acoef*(t>=32')
s=s.replace('measure(const double*u,const double*d,Read*out)', 'measure(const double*u,const double*d,Read*out,double drive_amplitude)').replace('={a/5,b/10}', '={a/5,b/(5*drive_amplitude)}').replace('u,d,out+t*61);','u,d,out+t*61,Acoef);')
Path('small.cu').write_text(s)
