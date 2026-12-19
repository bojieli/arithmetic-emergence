from pathlib import Path
import subprocess,tempfile,json
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/check'
 subprocess.run(['c++','-std=c++17','-O3','check.cpp','-o',exe],check=True)
 vals=subprocess.check_output([exe],text=True)
 print(vals)
 check=[[float(x) for x in row.split()[1:]] for row in vals.splitlines()]
 assert check[5][-1]<1e-7
 assert abs(check[6][1]-check[6][2])<1e-10
 if Path('bond').is_file():assert check[7][1]>0
 else:assert check[7][1]<0 and abs(check[7][1]-check[7][2])<1e-10
 Path('check.json').write_text(json.dumps(dict(derivative=check[:6],source=check[6:]),indent=1)+'\n')
