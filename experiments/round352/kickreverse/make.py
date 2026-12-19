from pathlib import Path
s=Path('evolve.cpp').read_text()
s=s.replace('ceil(1.25*D)','ceil(1.25*D)*atoi(argv[12])').replace('absorb(N),','').replace('double dist=h*min','/* double dist=h*min').replace('damping);','damping); */')
s=s.replace('double zc=0;', '''u.shrink_to_fit();
 vector<Phi>initial=u,initvel=old,turn,turnold;
 double zc=0,zturn=0;
 for(int run=-1;run<=6;run++){
   if(run>=0){u=turn; old=turnold;zc=zturn;}
   if(run==6)for(int k=0;k<N;k++){u[k].b*=-1;old[k].b*=-1;}''')
s=s.replace('for(int n=0;n<=T;n++){','''for(int n=(run<0?0:T/2);n<=(run<0?T/2:T);n++){
   bool reverse=n==T/2 && run>=0;
   if(n==T/2 && run<0){turn=u;turnold=old;}
   double ea=0,eb=0,sa=0,sb=0,flip=0,total=0;''')
s=s.replace('a+((a-old[k])*(2*absorb[k]-1)+rhs*(dt*dt*absorb[k]))','a+((a-old[k])+rhs*(dt*dt))')
s=s.replace('if(sample){\n          Phi vel=', '''if(reverse){
           double z=(j-Z0)*h;
           if(run!=2 && run!=3){swap(next.a,old[k].a);swap(next.b,old[k].b);}
           int radius=run==4?10:20;
           bool invert=run==0 || run==2 || run==6 || ((run==4 || run==5) && r*r+(z-zc)*(z-zc)<radius*radius);
           if(invert)swap(next.c,old[k].c);
           double e=wt*pow(next.c-old[k].c,2);total+=e;if(invert)flip+=e;
        }
        if(sample){
          Phi vel=''')
s=s.replace('double charge=wt*','''if(n==T){
             Phi X=initial[k],V=initvel[k];
             if(run==6){X.b*=-1;V.b*=-1;}
             Phi x=a-X,v=vel+V;
             ea+=wt*(x.a*x.a+x.b*x.b+v.a*v.a+v.b*v.b);
             eb+=wt*(x.c*x.c+v.c*v.c);
             sa+=wt*(X.a*X.a+X.b*X.b+V.a*V.a+V.b*V.b);
             sb+=wt*(X.c*X.c+V.c*V.c);
          }
          double charge=wt*''')
s=s.replace('cout<<n*dt','''if(run<0&&n==T/2)zturn=zc;
     cout<<run<<" "<<(n==T?sqrt(ea/sa):0)<<" "<<(n==T?sqrt(eb/sb):0)<<" "<<(reverse?flip/total:0)<<" "<<n*dt''')
s+='\n}\n'
s=s.replace('d.norm()+ar*b.norm()', 'd.norm()+ar*b.norm()+(j==1?l.norm():0.)')
s=s.replace('d.c*d.c+ar*b.c*b.c','d.c*d.c+ar*b.c*b.c+(j==1?l.c*l.c:0.)')
Path('reverse.cpp').write_text(s)
