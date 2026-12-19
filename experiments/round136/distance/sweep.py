import sys
sys.path.insert(0,'../../round134/encounter')
from run import read,sp,Path,ThreadPoolExecutor,tempfile,json
s=Path('../../round134/encounter/encounter.cpp').read_text().replace('40*d,range','10*d*atoi(argv[10]),range').replace('argc>10','argc>11').replace('X+5,','X+atof(argv[10]),').replace('X-5,','X-atof(argv[10]),').replace('argc==10&&(n==0||n==12*d||n==24*d||n==32*d||n==nt)','n%4==0')
def event(j):
 r=[]
 for line in sp.check_output([exe,*map(str,j)],text=True).splitlines():
  n,peak,x,y,z,w,m,p=map(float,line.split())
  r.append([n/(5*j[0]),z,w,peak,m,p])
 assert len(r)==10*j[0]*j[-1]//4+1
 return j,r
jobs=[(d,1,a,b,1,1,.25,L,.15,D)for d,L,Ds in [(8,80,[9,11,13,15]),(8,160,[15]),(16,80,[9,15])]for D in Ds for a,b in [(2,i)for i in range(-1,5)]+[(-1,2),(-1,-1)]]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/time'
 sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(3)as pool:res=list(pool.map(event,jobs))
Path('distance.json').write_text(json.dumps(res))
