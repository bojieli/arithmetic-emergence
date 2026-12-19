from pathlib import Path
s=Path('../../round719/transport/wave.cu').read_text().replace('bool frozen','int frozen').replace('double g=(cr','if(frozen==2)cr=cl=.712768189823743;\n double g=(cr')
s=s.replace('if(p==0&&it%stride==0)v+=u[i]*cos(2*M_PI*(j%3)*i/5)*.2;','if(p%(n/8)==0&&it%stride==0)o[((it/stride)*24+j)*40+5*(p/(n/8))+i]=u[i];').replace('if(p==0&&it%stride==0)o[(it/stride)*18+j]=v;','')
s=s.replace('n*90','n*120').replace('(nt/stride+1)*18','(nt/stride+1)*24*40').replace('j<18','j<24').replace('/128,18','/128,24').replace('(j<9?1e-5:.01)','(j<12?.01:.03)').replace('cos(2*M_PI*modes[j/3%3]*p/n)','(j%12>=9 ? sin(2*M_PI*5*p/n)*pow(.5+.5*cos(2*M_PI*p/n),18) : cos(2*M_PI*modes[j%12/3]*p/n))')
s=s[:s.index(' for(int t=0;t<=nt/stride')]+' fwrite(s.data(),8,s.size(),stdout);\n}\n'
Path('wave.cu').write_text(s)
