from pathlib import Path
s=Path('reduce.py').read_text()
s=s[:s.index('  a=line')]+'''
  w0=.39603 if "r642" in str(Path.cwd()) else .39461
  a=line(1,-w0,1);w=-a[0].real
  lines=np.array([a,line(1,-w,-1),line(1,w-.0016,1),line(1,w-.00055,1),line(2,-w*.863,1),
   line(0,w,-1),line(0,w+.0114,-1),line(0,w-.0011,1),line(2,-2*w+.0342,1),line(0,w,1)])
'''+s[s.index('  out.append'):]
exec(s.replace("p.stem+'_r641'", "p.stem+'_r641_'+Path.cwd().name"))
