from predict import *
W=json.load(open('launch.json'))[1]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/theory'
 sp.run(['c++','-std=c++17','-O3','theory.cpp','-o',exe],check=True)
 x=array('d',sp.check_output([exe],input=' '.join(map(str,W)).encode()))
 z=list(map(complex,x[::2],x[1::2]))
fits={}
for n in (25,50):
 a=fit([z[i*1000+2+5*(100-n):i*1000+500:5]for i in range(50)])
 print(n,a['rank'],a['keep'],a['l1'],a['err'])
 fits[str(n)]=a['w']
Path('short.json').write_text(json.dumps(fits))
