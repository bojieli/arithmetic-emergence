from pathlib import Path
s=Path('origin.cu').read_text()
s=s[:s.index('__device__ double read(')]+Path('cal.inc').read_text()+s[s.index('int dist('):]
s=s.replace('double s){','double s,double kappa,double movement){').replace('j<3?K:1.','j<3?kappa:1.').replace('s*rho[i/5]','s*((1-movement)*rho[i/5]+movement*rho[i/5+wrap(y-1)-y])')
s=s.replace('B=P*M*4','B=P*M*6').replace('w=j/(4*M),x=j/4%M','w=j/(6*M),x=j/6%M').replace('ylist[4]={7,11,13,17};int y=ylist[j%4]','ylist[6]={7,11,13,17,8,16};int y=ylist[j%6]')
s=s.replace('argc!=15','argc!=17').replace('36*C*P*8','36*3*(P+5)*8').replace('41*P*M*4*8ULL','41*P*M*6*8ULL').replace('ap=(P*M*4','ap=(P*M*6')
s=s.replace('max(-1,t-pre)));','max(-1,t-pre)),K*(1+atof(argv[15])),t==pre+1?atof(argv[16]):0);')
s=s.replace('int cursor=0;', 'int cursor=0;double *matrix;OK(cudaMalloc(&matrix,18*2*(M/5)*(P/10)*8));')
s=s.replace('signals<<<P,T>>>(buf,P,out+cursor);cursor+=C*P;', '''fit<<<3,T>>>(buf,P,matrix,out+cursor);
  applyfit<<<dim3(P,3),T>>>(buf,P,out+cursor);cursor+=3*(P+5);''')
Path('cal.cu').write_text(s)
s=Path('gpu.py').read_text().replace('from cases import cases','from calcases import calibrations').replace('cases()','calibrations()').replace('origin.cu','cal.cu').replace('protocol.sha256','cal.sha256').replace('(100,120,400)','(100,120,140,400)').replace('36*18*5*r[1]*8','36*3*(5*r[1]+5)*8').replace("f'o{i}.bin'","f'c{i}.bin'")
Path('calcuda.py').write_text(s)
