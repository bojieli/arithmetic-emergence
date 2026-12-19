from pathlib import Path
s=Path('motion.cu').read_text()
s=s.replace('free_mode?T(1):V(t)','free_mode?t:t+T(.5)*t*t')
s=s.replace('T a=q[i],g=v[i],sum=0,grad=0;', 'T a=q[i],g=1,sum=0,grad=0;')
s=s.replace('vp=v[s],vm=v[t]','vp=1,vm=1')
i=s.index(' T lambda=lap');j=s.index(' T t=bc==1?',i)
s=s[:i]+''' T lambda=lap(v,x,y,z,w,N,i);
 Rows G=rows(q,v,i,x,y,w,N);
 T f=(linear?T(1):1+a)*lambda+G.f;
 T shift=1;
'''+s[j:]
s=s.replace('pavg*pavg+a*lambda+g*G.b','pavg*pavg+g*lambda+G.b')
i=s.index(' T b=dt*pu;');j=s.index('constexpr int NS=',i)
s=s[:i]+''' T out=a+dt*pu;
 qq[i]=out;pp[i]=pu;vv[i]=linear?out:out+T(.5)*out*out;
}
'''+s[j:]
s=s.replace('double Q=free_mode?h:Fpt(h*5)*.2;', 'double Q=h; if(q[i]<=-1)a.u[26]+=1;if(q[i]>.65)a.u[27]+=1;')
s=s.replace('double t=tanh(av),om=free_mode?m:m*exp(t+.5*t*t);','double om=free_mode?m:m*fmax(1.e-6,abs(1+av));')
s=s.replace("a.u[26]=r>=3*R?A:0;a.u[27]=A*A;","")
assert 'vp=1,vm=1' in s and s.count('a.u[26]')==1
Path('vary.cu').write_text(s)
# Relabel diagnostics and launch only. The graph step is unchanged.
for field in ['cs','sn']:
 s=s.replace(field+'[(2*z)%5]',field+'[(4*z)%5]').replace(field+'[z]',field+'[(2*z)%5]')
assert 'k*(x%5)' in s and 'cs[(4*z)%5]' in s
Path('vary.cu').write_text(s)
