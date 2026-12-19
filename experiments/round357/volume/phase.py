from pathlib import Path
s=Path('reverse.cpp').read_text().replace('for(int seed=71;', 'int sub=atoi(argv[3]);Model op(l,argv[4]);for(int seed=71;').replace('j<40;j++)m.step(a,.5,1)','j<40*sub;j++)m.step(a,.5/sub,1)')
s=s[:s.index(' V b=a;')]+''' V A=a,B=a;
 for(int i=0;i<n;i++) if(i%5)A[i]=0.;else B[i]=0.;
 V T=B;op.apply(T,2);C z=0.;for(int i=0;i<n;i++)z+=conj(A[i])*T[i];
 C phase=polar(1.,-2*arg(z));V b=A,c=a;
 double change=0;
 for(int i=0;i<n;i++){b[i]+=phase*B[i];c[i]*=phase;change=max(change,abs(norm(a[i])-norm(b[i])));}
 auto energy=[&](V &u){V v=u;op.apply(v,2);double E=0;
 for(int i=0;i<n;i++)E+=real(conj(u[i])*v[i])-2*(norm(u[i])-4*log1p(norm(u[i])/4));
 return E/n;};
 double e=energy(a);read(41,b);
 cerr<<setprecision(14)<<seed<<" "<<filter<<" "<<arg(phase)<<" "<<change<<" "<<energy(b)-e<<" "<<e-energy(ref);
 for(int j=0;j<40*sub;j++)for(V *v:{&a,&b,&c})m.step(*v,.5/sub,-1);
 read(80,a);read(81,b);read(82,c);
 double err=0,ctrl=0;for(int i=0;i<n;i++){err+=norm(a[i]-ref[i]);ctrl+=norm(c[i]-phase*ref[i]);}
 cerr<<" "<<sqrt(err/n)<<" "<<sqrt(ctrl/n)<<" "<<energy(b)-e<<"\\n";
 }
}
'''
Path('phase.cpp').write_text(s)
