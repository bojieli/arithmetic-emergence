from pathlib import Path
s=Path('closed.cpp').read_text()
s=s.replace('double eta;', 'double eta,credit=0;')
s=s.replace('heat+=(1-eta)*out;', 'credit+=eta*out;heat+=(1-eta)*out;')
s=s.replace('abs(eta*(diss+returned)-spent-cash)', 'abs(credit+eta*returned-spent-cash)')
i=s.index('        for(int it=0;')
j=s.index('            int j=',i)
s=s[:i]+'''        int ticks=0,wait=1024,it=0;
        A.save(i,eq,sensor,n,0,0);
        while(it<1250&&ticks<80000){
            int m=n==1024?min(80000-ticks,wait):16;
            for(int t=0;t<m;t++)A.tick();
            ticks+=m;
            if(n==1024&&m<wait)break;
            if(n==-16)A.eta=0;
            it++;
            auto before=A.accepted;
''' +s[j:]
s=s.replace('            if(eq)assert(A.accepted==0);\n        }','''            wait=A.accepted>before?1024:1;
        }
        if(n==1024)while(ticks<80000){A.tick();ticks++;}
        if(n==-16)A.eta=abs(rate);
        A.save(i,eq,sensor,n,10,it);''')
Path('extended.cpp').write_text(s)
