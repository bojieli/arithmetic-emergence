from pathlib import Path
s=Path('../../round828/store/strict.cpp').read_text().replace('diss+=out;f.swap(q);','''diss+=out;f.swap(q);
    double next[125];
    for(int i=0;i<L;i++)next[i]=.25*(bank[(i+1)%L]+bank[(i+L-1)%L])+.5*bank[i];
    copy(next,next+L,bank.begin());''')
Path('transport.cpp').write_text(s)
s=Path('../../round828/store/closed.cpp').read_text()
s=s.replace('double cost=0;','double cost=0,costs[6]={};').replace('cost+=y*y*(B[t][g]-B[p][g]);','costs[i]+=y*y*(B[t][g]-B[p][g]);cost+=y*y*(B[t][g]-B[p][g]);')
s=s.replace('double factor=1-cost/pot;', '''assert(radius==6);
        // Collect payments at the left edge by neighbor transfers.
        // Allocate nonnegative work to each site from left to right.
        double debits[6],work[6];
        for(int i=0;i<6;i++){
            debits[i]=bank[(j+i)%L]*(cost/pot);
            work[i]=costs[i]/(L*N);
            assert(work[i]>=0 && bank[(j+i)%L]>=debits[i]);
        }
        for(int i=5;i>0;i--){debits[i-1]+=debits[i];debits[i]=0;}
        for(int i=0;i<6;i++){
            assert(debits[i]+1.e-14>=work[i]);
            if(i<5)debits[i+1]=debits[i]-work[i];
            else assert(abs(debits[i]-work[i])<1.e-14);
        }
        double factor=1-cost/pot;''')
Path('route.cpp').write_text(s)
