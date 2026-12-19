from run import *
s=Path('encounter.cpp').read_text().replace('40*d,range','70*d,range').replace('argc>10','argc>11').replace('X+5,','X+atof(argv[10]),').replace('X-5,','X-atof(argv[10]),').replace('argc==10&&(n==0||n==12*d||n==24*d||n==32*d||n==nt)','n%4==0')
def event(j):
 r=[]
 for line in sp.check_output([exe,*map(str,j)],text=True).splitlines():
  n,peak,x,y,z,w,m,p=map(float,line.split())
  r.append([n/40,read(complex(z,w)),abs(complex(z,w)),peak])
 assert len(r)==141
 return j,r
jobs=[(8,1,a,b,1,1,.25,80,.15,D)for D in [5.5,7,9]for a in range(-1,5)for b in range(-1,5)]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/time'
 sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(4)as pool:res=list(pool.map(event,jobs))
Path('arrival.json').write_text(json.dumps(res))
