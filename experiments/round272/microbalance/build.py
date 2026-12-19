from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('nrec=20','nrec=12').replace('double*src,double f,int start){\n int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)', 'double*src,double*direct,double*stab,double f,int start){\n int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)')
s=s.replace('F=0,E=0','F=0,E=0,B=0')
s=s.replace('if(k<2)E+=.5*K*dz*dz;', 'if(k<2){E+=.5*K*dz*dz;B+=.5*K*dz*dz;}').replace('E+=.5*H*dz*dz;', 'E+=.5*H*dz*dz;B+=.5*H*dz*dz;')
s=s.replace(' src[id]=gamma0',' direct[id]=gamma0*(F+inv*inv*inv*B);stab[id]=-z*z*z*z*z/(d*d*d*d);\n src[id]=gamma0')
s=s[:s.index('constexpr unsigned plane=')]+Path('diag.cu').read_text()+s[s.index('int main(){'):s.index(' size_t avail,total;')]+Path('driver.cu').read_text()
Path('model.cu').write_text(s)
