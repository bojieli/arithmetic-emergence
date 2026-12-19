from run import *
s=Path('seven.cpp').read_text()
for a,b in zip(['1.2751294694326845','.3624352652825158','.14888804105721784','.3115523497122332'],['1.2751294694887712','.36243526525561476','.14888804095981262','.3115523493168701']):
 assert a in s
 s=s.replace(a,b)
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/seven'
 sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','-x','c++','-','-o',exe],check=True,input=s,text=True)
 job,r=json.loads(gzip.decompress(Path('train2.gz').read_bytes()))
 y=sp.check_output([exe],input=' '.join(map(str,job))+'\n',text=True)
 rr=[list(map(float,l.split())) for l in y.splitlines()]
 assert len(rr)==len(r)
 Path('precise.gz').write_bytes(gzip.compress(json.dumps(rr).encode(),mtime=0))
