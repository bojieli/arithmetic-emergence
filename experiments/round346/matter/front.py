from pathlib import Path
import subprocess as sp,tempfile,math,json
source=Path('shell.cpp').read_text()
i=source.index('  if(m%stride')
l=source.index('  if(m==steps)break;')
source=source[:i]+'''  if(m==steps){
   double sup=0,vnorm=0,area=0,ws=0;
   for(int j=1;j<n;j++){
    double r=j*h,t=m*dt;
    double vel=(next[j]-old[j])/(2*dt);
    if(r>=300&&r<=2000){
     sup=max(sup,abs(v[j]));
     vnorm+=(r==300||r==2000?.5:1)*h*abs(vel);
    }
    if(abs(r-t)<=340){
     double w=vel-(v[j+1]-v[j-1])/(2*h);
     area+=.25*h*(abs(r-t)==340?.5:1)*pow(max(0.,w-1e-6),2);
     ws=max(ws,w);
    }
   }
   cout<<sup<<" "<<vnorm<<" "<<area<<" "<<ws<<" "<<E0<<"\\n";
  }
'''+source[l:]
with tempfile.TemporaryDirectory()as tmp:
 fn=Path(tmp)/'front.cpp';fn.write_text(source)
 exe=tmp+'/front'
 sp.run(['c++','-O3','-std=c++17',str(fn),'-o',exe],check=True)
 out=[]
 for mode in ('sync','lag','still','rev'):
  for h in [.5,.25,.125]:
   R=2400
   v,d,S,w,e=map(float,sp.check_output([exe,mode,'1',str(R),str(h),'640','.8','0','0'],text=True).split())
   print(mode,h,v,d,S,w,e,flush=True)
   out.append(dict(mode=mode,h=h,sup=v,L1=d,front=S,peak=w,E0=e))
 Path('front.json').write_text(json.dumps(out,indent=2))
