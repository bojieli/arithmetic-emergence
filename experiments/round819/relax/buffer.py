from pathlib import Path
s=Path('path.cpp').read_text().replace('int L;', 'int L,buffer;')
s=s.replace('long accepted=0','long missed=0,accepted=0')
s=s.replace('if(commit && (mode==0 || (mode==1?exact:linear*L/N)<-1e-13)){','''if(commit && exact< -1e-13){
        Field A={};
        for(int i=0;i<buffer;i++){
            int site=pos[(j+i-(buffer-k)/2+L)%L];
            for(int g=0;g<N;g++)A[g]+=Z[site][g];
        }
        double local=0;
        for(int g=0;g<N;g++){
            double d=v[g]-u[g], F=L/u[g];
            local-=F*F*d*A[g]/(A[g]+d);
        }
        local/=L*N;
        assert(local>=exact-1e-14);
        if(local>=-1e-13){missed++;return exact;}''')
s=s.replace('if(sweep==100&&mode==1)','if(false)').replace('eligible,accepted,increase,down,total,best,K/N','eligible,accepted,missed,down,total,best,K/N')
s=s.replace('increases downhill','missed downhill').replace('L,seed,k,preserve,mode,sweep','L,seed,k,preserve,buffer,sweep')
s=s.replace('for(int l:{125,500})','for(int l:{125})').replace('choice<(L==125?3:1)','choice<1').replace('for(int mode=0;mode<(choice?2:3);mode++){','for(int m:{6,12,24,48,96,125}){buffer=m;int mode=1;')
Path('buffer.cpp').write_text(s)
