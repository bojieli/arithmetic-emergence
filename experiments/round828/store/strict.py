from pathlib import Path
s=Path('closed.cpp').read_text()
s=s.replace('double cost=0;', 'double cost=0,costs[6]={};').replace('cost+=y*y*(B[t][g]-B[p][g]);','costs[i]+=y*y*(B[t][g]-B[p][g]);cost+=y*y*(B[t][g]-B[p][g]);')
i=s.index('    int start=j+L');j=s.index('    ++accepted;',i)
s=s[:i]+'''    for(int i=0;i<k;i++){
        costs[i]/=L*N;
        if(costs[i]>bank[(j+i)%L]){broke++;return;}
    }
    for(int i=0;i<k;i++){
        auto &cash=bank[(j+i)%L];double x=costs[i];
        if(x>0){spent+=x;cash-=x;}
        else {returned-=x;heat-=(1-eta)*x;cash-=eta*x;}
        assert(cash>=0);
    }
''' +s[j:]
Path('strict.cpp').write_text(s)
