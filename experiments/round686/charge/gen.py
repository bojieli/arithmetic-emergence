from pathlib import Path
s=Path('../../round680/charge/test.cpp').read_text()
s=s[:s.index('       if(argc>4)')]+s[s.index('    }\n }\n int every'):]
s=s.replace('fopen("../../round675/open/init.bin"','fopen(argv[4]').replace('lround(.5/dt)','lround(2/dt)').replace('bool read=(it%every==0);','bool read=(it%every==0 && it*dt>=30000);')
s=s.replace('if(read&&R<=200)','if(read&&R<=220)').replace('double r=60+60*l;', 'double r=80+40*l;')
s=s[:s.index('                double w=clamp')]+'''                double a0=clamp((r+40-R)/80,0.,1.),b0=1-a0;
                double a2=a0*a0,b2=b0*b0,a4=a2*a2,b4=b2*b2;
                double W=4*pi*h/C;
                double chi=W*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
                double d=W*(630./80.)*a4*b4;
'''+s[s.index('                double *s='):]
s=s.replace('s[9]+=d*R*R*en;', 's[9]+=chi*acc*acc;')
Path('radial.cpp').write_text(s)
