from pathlib import Path
p=Path('../../round508/reunion')
s=(p/'open.cu').read_text().replace('double force=impulse*','double damp=exp(-dt*.25*pow(fmax(0.,(r-(h*(R-1)-200))/200),3));\n double force=impulse*').replace('v[n]=vel;out[n]=*a+dt*vel;', 'v[n]=damp*vel;out[n]=*a+dt*v[n];')
i=s.index('    double imp=0;');j=s.index('    if(i%stride==0)energy',i)
drive='''    double F=0.,G=0.;
    for(int a=11;a<argc;a++){
      double u=n*dt-atof(argv[a]);
      if(u<0||u>2*spacing+D)continue;
      for(int j=0;j<3;j++){
         double t=u-j*spacing,b=2*M_PI/D,c=j==1?-2:1;
         if(t>0&&t<D)F+=c*2*pow(sin(M_PI*t/D),2.)/D;
         if(t>0)G+=c*(t>=D?t-D/2:(.5*t*t+(cos(b*t)-1)/(b*b))/D);
      }
    }
'''
s=s[:i]+drive.replace('n*dt','i*dt')+'''    double imp=lam*dt*F,ctr=atof(argv[10])*G;
'''+s[j:]
Path('quiet.cu').write_text(s)
t=Path('rest.cpp').read_text();t=t[:t.index('    double F=0')] + drive.replace('spacing','atof(argv[6])') + t[t.index('    for(int i=0;i<N-1;i++'):]
Path('offset.cpp').write_text(t.replace('D=120.','D=atof(argv[7])'))
s=(p/'extendedopen.py').read_text().replace("name=f'tail_", "name=f'").replace("'./open'","'./quiet'").replace("int(style==\"open\"),S,v","0,S,v,*delays").replace('def run(w,','def run(delays,S,w,')
s=s[:s.index("if __name__")] + '''from design import quiet,control
def panel(w,h,dt,L,v=.04,D=80,S=120,tests=None):
    T=1255+2*S+D+2100
    for style,delays in ([('rest',[]),('quiet',quiet),('control',control)] if tests is None else tests):
        a=time.time();run(delays,S,w,D,v if delays else 0,h,dt,L,T,style=style)
        print(style,w,h,dt,L,v,D,time.time()-a,flush=True)
if __name__=='__main__':
    w=float(sys.argv[1]);panel(w,1,.05,500)
    if len(sys.argv)>2:panel(w,1,.025,700)
'''
Path('run.py').write_text(s)
