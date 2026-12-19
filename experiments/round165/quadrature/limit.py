from acquire import *
def instrument():
    s=Path('branch.cpp').read_text()
    s=s.replace('long double norm0=0','long double jbar=0,jwin1=0,jwin2=0,nbar=0,sup=0;long double norm0=0')
    s=s.replace('while(cin>>n','double period;while(cin>>period>>n')
    s=s.replace('norm0+=weight;', '''double mean=0;
      Z z0=1.,z1=z;
      for(int i=0;i<4;i++){
        mean+=norm(z0)*.25;
        Z t=(2.+.04*(F[i]-lambda))*z0-z1;
        z1=z0;z0=t;
      }
      nbar+=weight*(pos+neg)*mean;
      jbar+=lambda*weight*(pos+neg)*mean;
      if(weight>1.e-7) sup=max(sup,(long double)abs(n*n*lambda*mean*4*dx*dx/(theta*z.imag())-1.));
      Z u0=v,u1=Z(ar,ai);
      double first=0,second=0;
      double T=period/dx;
      if(weight>1.e-14){
        for(int i=0;i<2*T;i++){
          double val=norm(u0);
          first+=max(0.,min(i+1.,T)-i)*val/T;
          second+=max(0.,min(i+1.,2*T)-max(double(i),T))*val/T;
          Z t=(2.+.04*(F[i%4]-lambda))*u0-u1;
          u1=u0;u0=t;
        }
      }
      jwin1+=lambda*weight*first;
      jwin2+=lambda*weight*second;
      norm0+=weight;''')
    s=s.replace('cout<<norm0', 'cout<<jbar<<" "<<nbar<<" "<<sup<<" "<<jwin1<<" "<<jwin2<<" "<<norm0')
    return s
def run(td):
    path=Path(td);src=path/'limit.cpp';src.write_text(instrument())
    exe=str(path/'limit')
    subprocess.run(['c++','-std=c++17','-O3',str(src),'-o',exe],check=True)
    proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    print(K,*f,file=proc.stdin,flush=True)
    out=[]
    for c in schedule():
        if c['group']=='blank':continue
        n=c['n'];z=c['modes'][1]
        print(c['period'],n,2,c['M'],c['W'],c['sx'],c['sw'],c['q'],*z['prev'],*c['disp'],*z['cell'],file=proc.stdin,flush=True)
        J,N,m,J1,J2,_,L,E,A,neg=map(float,proc.stdout.readline().split())
        amp=c['source']
        assert abs(E*amp**2/c['initial']['energy']-1)<1.e-10
        out.append(dict(index=c['index'],group=c['group'],q=c['q'],n=n,chi=c['chi'],phase=c['phase'],
            long_ratio=n*n*J/E,window_ratio=[n*n*J1/E,n*n*J2/E],bond=[v*amp**2 for v in (J1,J2)],weighted_mode_cap=m,norm=N*amp**2))
    proc.stdin.close();assert proc.wait()==0
    return out
def summarize(data):
    for n in [2,4,8]:
        z=[t for t in data if t['n']==n and not t['chi']]
        print(n,len(z),max(x['weighted_mode_cap'] for x in z))
        for g in [lambda x:x['long_ratio'],lambda x:x['window_ratio'][0],lambda x:x['window_ratio'][1]]:
            v=list(map(g,z));print('range',min(v),max(v))
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:data=run(td)
    summarize(data)
    Path('limit.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
