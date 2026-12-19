from pathlib import Path
s=Path('original.cu').read_text()
s=s.replace('M*M*n','M*n*n').replace('k/M%M','k/M%n').replace('k/M/M','k/M/n').replace('k+M*M*','k+M*n*').replace('M*(fold(y+h)-y)','M*(wrap(y+h)-y)')
g=s[s.index('__device__ Z grad('):s.index('__global__ void init')].replace('Z grad(','Z gy(').replace('k+M*n*','k+M*')
s=s.replace('__global__ void init',g+'__global__ void init')
s=s.replace('double amp,double phase){','double amp,double phase,double side){').replace('y=k/M%n,w=cent','y=cent(k/M%n),w=cent').replace('phase*w/DENS','(phase*w+side*y)/DENS')
s=s.replace('carrier,gauge,nu','carrier,gauge,gaugeY,nu')
s=s.replace(' Z F=P.alpha*(P.W*l-P.m2*A);',''' Z Y=gy(g,k,y);double t=P.gaugeY;
 l=l+(2*t)*Z{-Y.y,Y.x}-(t*t)*A;
 Z F=P.alpha*(P.W*l-P.m2*A);''')
s=s.replace(' double f=2*P.beta*dt*mult;',''' double t=P.gaugeY;
 a+=2*t*t*cross(g[k],h[k])+2*t*(inner(gy(g,k,y),h[k])-inner(g[k],gy(h,k,y)));
 double f=2*P.beta*dt*mult;''')
s=s.replace('int center,int offset){','int center,int offset,int side){').replace('M*(y+M*wrap(w-offset))','M*(wrap(y-side)+n*wrap(w-offset))').replace('*(y&&y<H?2.:1.)','')
s=s.replace(' double amp,width,probe,mode;',''' double sidecarrier;int sideoffset;
 if(scanf("%lf%lf%d",&pars.gaugeY,&sidecarrier,&sideoffset)!=3)return 1;
 double amp,width,probe,mode;''')
s=s.replace('q,width,amp,phase);','q,width,amp,phase,0.);').replace('g,probe,.01,mode);','g,probe,.01,mode,sidecarrier);').replace('locations[z]*DENS,offset);','locations[z]*DENS,offset,sideoffset);')
assert 'k/M/M' not in s and 'M*M' not in s and s.count('s[k]=f*P.W*a')==1
Path('model.cu').write_text(s)
s=Path('initial.py').read_text().replace("c['k0'],c['b0']","c['k0'],c['by0'],(c['by']-c['by0'])*c['L'],c['offsety'],c['b0']").replace('cost=30+1.5*46','cost=30+3*46')
Path('launch.py').write_text(s)
s=Path('original.cpp').read_text().replace('array<double,2>','array<double,3>').replace('cin>>j[0]>>j[1];','cin>>j[0]>>j[1]>>j[2];')
s=s[:s.index('   vector<double> radial(')]+'''   for(int m=0;m<np;m++){
    long double total=0.;
    for(int z=0;z<=cutoff;z++)for(int y=-cutoff;y<=cutoff;y++){
     double kw=2*M_PI*z/side,ky=2*M_PI*y/side,a=kw*speeds[m][0],j=kw*speeds[m][1]+ky*speeds[m][2];
     for(int x=1;x<=cutoff;x++){
      int u=x*x+y*y+z*z;
      double kx=2*M_PI*x/side,b=c*2*M_PI*sqrt(double(u))/side;
      double kernel=8*(sinc(4*(j-a))+.5*(a/b-1)*cos(60*(a+b))*sinc(4*(j+b))
            -.5*(1+a/b)*cos(60*(a-b))*sinc(4*(j-b)))/(b*b-a*a);
      total-=(z?4:2)*kx*sin(kx*d)*coeff[u]*kernel;
     }
    }
'''+s[s.index('    cout<<family'):]
Path('forecast.cpp').write_text(s)
s=Path('base.py').read_text()
s=s[:s.index('families=')]+'''families=[[(1.0625,-.9375,.5),(1.0625,-.9375,-.5),(1.0625,.9375,.5),(1.0625,.9375,-.5),(1.0625,-1.0625,0.),(0.,0.,0.)]]*2
'''+s[s.index('def cell'):]
s=s.replace('a,b=[v/speed','a,b,y=[v/speed').replace('(1-b*b)','(1-b*b-y*y)')
s=s.replace('[(16,4,32),(32,4,32),(32,4,64)]','[(16,2,32),(8,2,32),(16,2,16),(16,2,64),(32,2,32),(16,4,32)]')
s=s.replace('for j,(v,u) in','for j,(v,u,y) in').replace('if j==4:continue','if j==5 or ((L,D,sub)!=(16,2,32) and y<=0):continue')
s=s.replace('a,b,b0=kinematic(u,m2,L)','''a,_,_=kinematic(math.hypot(u,y),m2,L)
    b=u*a/speed**2;by=y*a/speed**2
    def periodic(value):return 2*math.pi*round(value*L*150/(2*math.pi))/(L*150)
    b0=periodic(b);by0=periodic(by)''')
s=s.replace('static={d:goals[family,4,d]', 'by=by,by0=by0,uy=y,offsety=round(-4*y*D),static={d:goals[family,5,d]')
s=s.replace(",x['j'],x['family']",",(-1 if x['j']==4 else x['j']),x['family']")
s=s.replace(" return dict(params=p,cases=cases,quadrature=delta)",''' check=json.loads(Path('collinear.json').read_text())
 check=max(abs(goals[x['family'],4,int(d)]['value']/value['value']-1) for x in check['cases'] if x['j']==0 for d,value in x['goals'].items())
 assert check<1e-8 and delta[-1]<1e-5
 return dict(params=p,cases=cases,quadrature=delta,axial=check)''')
Path('design.py').write_text(s)
