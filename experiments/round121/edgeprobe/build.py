from pathlib import Path
src=Path('../../round119/delayed')
s=(src/'model.cu').read_text().replace('__global__ void nonlinear',Path('edge.inc').read_text()+'\n__global__ void nonlinear')
s=s.replace('back[z]=S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z);','back[z]=RULE==0?S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z):prod[k+z*V];')
s=s.replace('double rem=.2*','double rem=RULE==2?0.:.2*').replace('>2.||fabs(a)>2.||fabs(b)>2.', '>1.||fabs(a)>1.||fabs(b)>1.')
s=s.replace(' auto advance=', ' double *delta=alloc(V),*part=alloc(NB),*sums=alloc(T);\n auto advance=')
s=s.replace('  prep<2><<<NB,BS>>>(q,lap,S,prod,src);','''  if(RULE==0){prep<2><<<NB,BS>>>(q,lap,S,prod,src);}
  else{
   edgeFirst<<<NB,BS>>>(q,lap,S,delta);
   edgeSecond<<<NB,BS>>>(q,S,delta,prod,src);
  }
  if(t<T){
   localSum<<<NB,BS>>>(src,part);
   totalSum<<<1,BS>>>(part,sums+t);
  }''')
s=s.replace(' swap(q,sq);swap(p,sp);', ''' vector<double> norm(T);
 OK(cudaMemcpy(norm.data(),sums,T*8,cudaMemcpyDeviceToHost));
 for(int i=0;i<T;i++)fprintf(stderr,"strength %d %.17g\\n",i,norm[i]);
 swap(q,sq);swap(p,sp);''')
Path('model.cu').write_text(s)
s=(src/'launch.sh').read_text().replace('set -eu','set -eu\ncase "$2" in cubic)rule=0;;edge)rule=1;;affine)rule=2;;*)exit 1;;esac',1)
s=s.replace('-DSIDE=$side','-DRULE=$rule -DSIDE=$side').replace('"$1.part"','"$2-$1.part"').replace('"$1.log"','"$2-$1.log"').replace('"$1.bin"','"$2-$1.bin"')
Path('launch.sh').write_text(s)
Path('cases.py').write_text((src/'cases.py').read_text())
s=(src/'analyze.py').read_text().replace("Path(key+'.log')","Path(rule+'-'+key+'.log')").replace("open(key+'.bin'","open(rule+'-'+key+'.bin'").replace("Path(key+'.json')","Path(rule+'-'+key+'.json')").replace("Path('summary.json')","Path(rule+'-summary.json')")
s=s.replace("if __name__=='__main__':\n for key in sys.argv[1:]", "if __name__=='__main__':\n rule=sys.argv[1]\n for key in sys.argv[2:]")
Path('analyze.py').write_text(s)
