from pathlib import Path
s=Path('collect.py').read_text()
s=s[:s.rindex('jobs=[')]+'''jobs=[(2,3,g,k,.41)for g in [0,.001]for k in (-1,3,-5,20,-20)]
'''+s[s.index('with tempfile.TemporaryDirectory()'):]
s=s.replace('local.jsonl','held.jsonl').replace('projection.cpp','held.cpp')
s=s.replace("(here/'held.cpp')", """s=s[:s.index('     if(kind==1)')]+'''     return real(psi[ii(i,mod(w-B))]*polar(1.,phi+t+kind*tau*(w-B)/L));
'''+s[s.index('    };',s.index('     if(kind==1)')):]
s=s.replace('if(kind>0)','if(kind!=0)')
(here/'held.cpp')""")
exec(s)
