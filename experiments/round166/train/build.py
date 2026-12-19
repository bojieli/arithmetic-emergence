from pathlib import Path
s=Path('../../round160/reference/send.cpp').read_text()
s=s.replace(' int nt=200*d',' int nt=200*d').replace(' if(argc>16)nt=atoi(argv[10]);',' int mask=atoi(argv[16]);double stride=atof(argv[17]),drift=atof(argv[18]);')
s=s[:s.index('   double A=3.0*')]+'''   double fs=0,ps=0;
   for(int slot=0;slot<3;slot++){
    if(!((mask>>(2*slot))&3))continue;
    double dist=30+slot*stride;
    auto ll=shape(X+dist,2.5),rr=shape(X-dist,2.5);
    int addr=slot%2?mod(-a):a;
    double left=3.*((mask>>(2*slot))&1)*(x==addr&&y==0)*cos(delta*z+atof(argv[14]));
    double right=3.*((mask>>(2*slot+1))&1)*(y==b)*cos(delta*mod(z+w-B)+atof(argv[15])+slot*drift);
    fs+=left*ll.first+right*rr.first;
    ps+=c*(-left*ll.second+right*rr.second);
   }
'''+s[s.index('   double chirp='):]
s=s.replace('A*l.first+D*m.first+probe.real()', 'fs+probe.real()').replace('c*(-A*l.second+D*m.second)+','ps+')
s=s[:s.index(' // The only receiver')]+Path('read.inc').read_text()+s[s.index(' for(int n=0;n<=nt;n++){'):]
s=s[:s.index('  if(argc>16 &&')]+'''  if(n>=26*40&&n%4==0)read(n);
'''+s[s.index('  if(n==nt)break;'):]
s=s.replace('  auto audit=advance(n,gn);','').replace('  audit();','')
Path('send.cpp').write_text(s)
