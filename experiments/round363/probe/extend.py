from run import *
src=Path('grid.cpp').read_text()
src=src[:src.index('  double dt=last?')]+'''  double e=1/(2-cbrt(2.)),f=1-2*e;
  double E;
  if(last)E=u.step<1>(0,.5*e*h,true);
  else{
    u.step<1>(e*h,(k?1.:.5)*e*h,false);
    u.step<1>(f*h,.5*(e+f)*h,false);
    u.step<1>(e*h,.5*(e+f)*h,false);
  }
  if(last){double f[4]={E0,Es,E,vmax};fwrite(f,8,4,stdout);}
 }
}
'''
Path('triple.cpp').write_text(src)
exec(Path('run.py').read_text().split('def run(item):')[1].split("if __name__")[0].replace("['./grid',","[('./triple' if key.startswith('T') else './grid'),").join(['def launch(item):','']))
extra=dict(halfminus=dict(A=-.005),double=dict(A=.02),doubleminus=dict(A=-.02),quarter=dict(A=.0025),quarterminus=dict(A=-.0025),fineminus=dict(A=-.01,h=.0625),largeminus=dict(A=-.01,X=100,W=144),ultra=dict(h=.03125),ultraoff=dict(A=0,h=.03125),ultraminus=dict(h=.03125,A=-.01),T={},Toff=dict(A=0),Tminus=dict(A=-.01),Tfine=dict(h=.0625),Tfineoff=dict(A=0,h=.0625),Tfineminus=dict(h=.0625,A=-.01))
if __name__=='__main__':
 sp.run(['g++','-std=c++17','-O3','-march=native','-ffast-math','-fopenmp-simd','triple.cpp','-o','triple'],check=True)
 with cf.ThreadPoolExecutor(max_workers=10)as pool:list(pool.map(launch,extra.items()))
