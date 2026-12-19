from pathlib import Path
for source in ['evolve','broad','reverse','heavy']:
 s=Path(source+'.cpp').read_text()
 for u,v in [('norm(a[j]+b[j])','(norm(a[j])+norm(b[j]))'),('Z pr=0.;','Z pa=0.,pb=0.;'),('Z u=a[j]+b[j],ab=','Z ab='),('norm(u-pr)','(norm(a[j]-pa)+norm(b[j]-pb))'),('norm(u)','(norm(a[j])+norm(b[j]))'),('pr=u;','pa=a[j];pb=b[j];')]:
  assert u in s,u
  s=s.replace(u,v)
 assert 'a[j]+b[j]' not in s
 Path('two_'+source+'.cpp').write_text(s)
