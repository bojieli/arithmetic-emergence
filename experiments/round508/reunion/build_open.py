from pathlib import Path
s=Path('reunite.cu').read_text().replace('const double*ctr','double ctr').replace('(ctr?ctr[1]/ctr[0]:0.)','ctr')
i=s.index('    double*ctr=nullptr;')
j=s.index('    if(i%stride==0)energy',i)
s=s[:i]+'''    double ctr=0.;
    if(local&&imp!=0){
      for(int j=0;j<3;j++){
         double t=i*dt-j*spacing,b=2*M_PI/D;
         if(t>0)ctr+=atof(argv[10])*(j==1?-2:1)*(t>=D?t-D/2:(.5*t*t+(cos(b*t)-1)/(b*b))/D);
      }
    }
'''+s[j:]
Path('open.cu').write_text(s)
s=Path('run.py').read_text().replace("'./reunite'","'./open'").replace('int(style=="local"),300','int(style=="open"),S,v')
s=s.split(' for h,dt,L')[0]+''' for S,h,dt in [(300,1,.05),(450,1,.05),(450,.75,.025)]:
    T=2*S+240;L=T+60
    for v,D,style in [(0,0,'rest'),(.02,120,'open')]+([(.02,120,'lab')] if S==450 and dt==.05 else []):
        start=time.time();run(w,D,v,h,dt,L,T,style=style)
        print(style,w,h,dt,L,v,D,time.time()-start,flush=True)
'''
s=s.replace("    T=2*S+240;", "    if dt<.05 and len(sys.argv)==2:continue\n    T=2*S+240;")
Path('open.py').write_text(s)
