from pathlib import Path
s=Path('ax.cu').read_text().replace('int main(',Path('moment.cu').read_text()+'\nint main(')
s=s.replace('for(int i=0;i<=N;i++){','double *stats;ck(cudaMalloc(&stats,logs*6*8));ck(cudaMemset(stats,0,logs*6*8));\n for(int i=0;i<=N;i++){\n    if(i%stride==0)moment<<<(R*Z+127)/128,128>>>(x,v,h,R,Z,stats+6*(i/stride));')
s=s.replace('fwrite(b,8,logs*25L*Z,stdout);','fwrite(b,8,logs*25L*Z,stdout);ck(cudaMemcpy(b,stats,logs*6*8,cudaMemcpyDeviceToHost));fwrite(b,8,logs*6,stdout);')
s=s.replace('if(i>=R||j>=Z)return;', 'if(i>=R)i=R;')
Path('meas.cu').write_text(s)
s=Path('run.py').read_text().replace("'./ax'","'./meas'").replace("A=np.frombuffer(raw,dtype=float).reshape(-1,5,5,Z)","ub=np.frombuffer(raw,dtype=float);m=6*(round(T*2)+1);mom=ub[-m:].reshape(-1,6)*2*np.pi*h**3/25;A=ub[:-m].reshape(-1,5,5,Z)")
s=s.replace('np.savez_compressed(name,t=', 'np.savez_compressed(name,mom=mom,track=mom[:,1]/mom[:,0],t=')
Path('meas.py').write_text(s)
