from pathlib import Path
for src in ('broad','heavy'):
 s=Path('two_'+src+'.cpp').read_text()
 s=s.replace('assert(argc==11);','assert(argc==12);double rho=atof(argv[11]);')
 def q(a,b):return f'(norm({a})+norm({b})+2*rho*real(conj({a})*({b})))'
 s=s.replace('(norm(a[j])+norm(b[j]))',q('a[j]','b[j]')).replace('(norm(a[j]-pa)+norm(b[j]-pb))',q('a[j]-pa','b[j]-pb'))
 assert s.count('2*rho*')==6
 Path('mix_'+src+'.cpp').write_text(s)
 s=Path('two_'+src+'.cpp').read_text()
 n=s.rindex(' for(int j=1;j<=n;j++)old[j]')
 s=s[:n]+' for(int j=1;j<=n;j++){a[j]+=.5*b[j];b[j]*=sqrt(.75);}\n'+s[n:]
 Path('direct_'+src+'.cpp').write_text(s)
