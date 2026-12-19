from pathlib import Path
p=Path('packet.cu').read_text().replace('struct Config{','__constant__ double radius;\nstruct Config{')
p=p[:p.index('__global__ void fields')]+Path('edges.inc').read_text()+p[p.index('__device__ double maximum'):]
p=p.replace('int tick,Row*parts','int tick,const double2*E,Row*parts')
p=p.replace('row.f[2]=.2*M;row.f[3]=S*S;','row.f[2]=E[i/5].x;row.f[3]=E[i/5].y;')
p=p.replace('int id;double gam;', 'int id;double gam,Rmax;').replace('cin>>id>>gam>>','cin>>id>>gam>>Rmax>>')
p=p.replace('*lap,*SW,*M;double2*sig;','*lap,*SW,*G;double2*sig,*M,*coeff;').replace('&lap,&SW}','&lap,&SW,&G}')
p=p.replace('OK(cudaMalloc(&M,8ULL*(N/5)));','OK(cudaMalloc(&M,16ULL*(N/5)));OK(cudaMalloc(&coeff,16ULL*(N/5)));')
p=p.replace('  vacuum<<<1,1>>>','  OK(cudaMemcpyToSymbol(radius,&Rmax,sizeof(double)));\n  vacuum<<<1,1>>>')
p=p.replace('   if(t<=128','   decompose<<<(N/5+255)/256,256>>>(c,u,lap,SW,coeff);\n   bonds<<<(N/5+255)/256,256>>>(c,SW,coeff,G,M);\n   if(t<=128')
p=p.replace('(c,u,lap,B,t,part);','(c,u,lap,B,t,M,part);')
p=p[:p.index('   fields<<<')]+'''   applybond<<<(N+255)/256,256>>>(c,u,p,lap,G,M,gam);
'''+p[p.index('   swap(u,p);'):]
p=p.replace('lap,SW,M})','lap,SW,G})').replace('OK(cudaFree(part));','OK(cudaFree(M));OK(cudaFree(coeff));OK(cudaFree(part));')
Path('bond.cu').write_text(p)
s=Path('template.py').read_text().replace('saturated.cu','bond.cu').replace('saturated113','bond115').replace(' -gt 76000',' -gt 20000')
s=s.replace('    return rows','    return rows').replace("rows[f's{m}","rows[f'e{m}")
s=s.replace('    for phase in map(int,sys.argv[1:]):launch(jobs(phase))','''    for phase in map(int,sys.argv[1:]):
        for name,c in jobs(phase).items():
            if Path(name+'.txt').exists():continue
            if c['m']>=500 and not c['gamma']:continue
            launch({name:c})''')
s=s.replace("    cmd=","    need=round(max(c['m']**2*c['n']*232/2**20 for c in configs.values())+4000)\n    cmd=")
s=s.replace("    tmp={",'''    cmd=cmd.replace(" -gt 20000"," -gt "+str(need))
    tmp={''')
Path('gpu.py').write_text(s)
