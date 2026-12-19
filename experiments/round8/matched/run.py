from pathlib import Path
import json
s=Path('../moving/run.py').read_text()
exec(s[:s.index('int main(){')]+"""int main(){
 for(int m:{4,8})for(bool linear:{false,true})solve(m,.4,1e-12,4,linear);
}
""" +s[s.index("'''\nwith tempfile"):s.index('assert len(rows)')])
assert len(rows)==44
out=[rows[i] for i in [10,21,32,43]]
print([(r['m'],r['linear'],r['core']) for r in out])
Path("results.json").write_text(json.dumps(out,indent=2)+'\n')
