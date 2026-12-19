from pathlib import Path
s=Path('../../round689/curvature/pulse.cpp').read_text()
p=s.index('for(int r:{0,1,-1');q=s.index('for(int l=0;l<2;l++){',p)
s=s[:p]+'''fwrite(x+A*C,sizeof(double),5,stdout);
 fwrite(x+B*C,sizeof(double),5,stdout);
 '''+s[q:]
s=s.replace('bool other=(b==B&&mixed);','if(b==B&&atoi(argv[11])==2)continue;bool other=(b==B&&mixed);')
s=s.replace('if(b==B&&atoi(argv[11])==2)continue;','').replace(' x[j]+=e*cos(t);',' if(b==B&&atoi(argv[11])==2)e=0.;\n x[j]+=e*cos(t);')
# Keep B clock present at a larger width but switch it to k1 mixed, no strictly isolated B needed.
Path('pulse.cpp').write_text(s)
