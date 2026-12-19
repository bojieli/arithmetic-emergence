from pathlib import Path
s=Path('dynamics.cpp').read_text()
i=s.index('        for(int it=0;')
j=s.index('            int j=',i)
s=s[:i]+'''        int spent=0,cool=n,attempts=0;
        while(spent<80000&&attempts<1250){
            int m=min(80000-spent,cool);
            for(int t=0;t<m;t++)A.tick();
            spent+=m;
            if(m<cool)break;
            long before=A.accepted;
            attempts++;
''' +s[j:]
s=s.replace('        }\n    }\n    fflush(stdout);','''            cool=A.accepted>before?n:1;
        }
        while(spent<80000){A.tick();spent++;}
        printf("%d ",attempts);
        A.save(i,10,n,10);
    }
    fflush(stdout);''').replace('printf("seed sensor','printf("attempts seed sensor')
Path('timed.cpp').write_text(s)
