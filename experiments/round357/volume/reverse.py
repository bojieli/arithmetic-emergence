from pathlib import Path
s=Path('volume.cpp').read_text()
s=s[:s.index(' for(double g:')]+''' V a=ref;
 auto read=[&](int t,V &v){cout<<l<<" "<<seed<<" "<<filter<<" 0.5 "<<t;measure(v);};
 read(0,a);for(int j=0;j<40;j++)m.step(a,.5,1);read(40,a);
 V b=a;
 m.dft(b,l,5,-1);m.dft(b,l,l*5,-1);m.dft(b,h,l*l*5,-1);
 uniform_real_distribution<double> phase(0.,tau);
 for(int i=0;i<n;i++)if(i%5)b[i]*=polar(1.,phase(rng));
 m.dft(b,h,l*l*5,1);m.dft(b,l,l*5,1);m.dft(b,l,5,1);
 read(41,b);
 for(int j=0;j<40;j++){m.step(a,.5,-1);m.step(b,.5,-1);}
 read(80,a);read(81,b);
 double err=0;for(int i=0;i<n;i++)err+=norm(a[i]-ref[i]);
 cerr<<seed<<" "<<filter<<" "<<sqrt(err/n)<<"\\n";
 }
''' +s[s.index(' mt19937_64 rng(357)'):].replace('rng(357)','rng(358)').replace('seed<2000','seed<8000')
Path('reverse.cpp').write_text(s)
