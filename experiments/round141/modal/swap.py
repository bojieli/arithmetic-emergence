from run import *
s=Path('modes.cpp').read_text()
s=s.replace('   R neutral(V)', '''   if(n==170*d){
    bool save=a<0&&b<0;
    FILE *f=fopen("ref.bin",save?"wb":"rb");
    if(!f)return 5;
    for(auto p:{&u,&past})for(auto &w:*p){
     if(save){if(fwrite(&w.r,sizeof(Z),1,f)!=1)return 6;}
     else if(fread(&w.r,sizeof(Z),1,f)!=1)return 7;
    }
    fclose(f);
    if(save)return 0;
   }
   R neutral(V)''')
Path('swap.cpp').write_text(s)
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/swap'
 sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','swap.cpp','-o',exe],check=True)
 sp.run([exe],cwd=tmp,text=True,input='8 1 -1 -1 1 .001 120 .15 1.5 0 1\n',stdout=sp.DEVNULL,check=True)
 def work(k):
  a,b,g,L,amp,p=jobs[k]
  lines=sp.check_output([exe],cwd=tmp,text=True,input=f'8 1 {a} {b} 1 {g} {L} .15 {amp} {p} 1\n').splitlines()
  r=[list(map(float,x.split()))for x in lines]
  assert len(r)==501
  Path(f'swap{k:02d}.gz').write_bytes(gzip.compress(json.dumps([jobs[k],r],separators=(',',':')).encode(),mtime=0))
 with ThreadPoolExecutor(3)as pool:list(pool.map(work,[1,2,3,4,5]))
