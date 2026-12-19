from pathlib import Path
base=Path('../../round955/cadence')
s=(base/'wave.cpp').read_text().replace('N=125','N=65').replace('if(fread(idx,4,625,stdin)!=625)return 1;', 'int weight[N];if(fread(idx,4,5*N,stdin)!=5*N||fread(weight,4,N,stdin)!=N)return 1;').replace('av[i]+=q/N','av[i]+=q*weight[k]/125.')
Path('wave.cpp').write_text(s)
s='from pathlib import Path\n'+(base/'wave.py').read_text().replace(' pre.append(f.tobytes())',''' idx=data("tour")[0]
 exec('x,y='+Path('../../round858/memory/fold.py').read_text().split('x,y=')[1].split("code='raw=")[0])
 pre[0]=idx.astype('i').tobytes()+np.bincount(cl).astype('i').tobytes()
 pre.append(f.tobytes())''').replace('2+4*n,125)','2+4*n,65)[:,:,cl]')
s=s[:s.index('np.savez_compressed')]+"np.savez(k+f'pilot{h}_{dt}.npz',D=dist,h=h,A=A,R=R)\n"
Path('wave.py').write_text(s)
