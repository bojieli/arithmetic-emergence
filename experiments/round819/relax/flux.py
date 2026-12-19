from pathlib import Path
s=Path('path.cpp').read_text().replace('int L;', 'int L,scale;')
s=s.replace('if(mode==2)linear+=d/(u[g]*u[g]);','''double w=(scale==99?L/2.1025:scale*u[g]/2);
        linear+=(d+d*d/w)/(u[g]*u[g]);''')
s=s.replace('if(sweep==100&&mode==1)','if(false)').replace('L,seed,k,preserve,mode,sweep','L,seed,k,preserve,scale,sweep')
s=s.replace('for(int l:{125,500})','for(int l:{125})').replace('choice<(L==125?3:1)','choice<1').replace('for(int mode=0;mode<(choice?2:3);mode++){','for(int m:{1,2,4,99}){scale=m;int mode=2;')
Path('flux.cpp').write_text(s)
