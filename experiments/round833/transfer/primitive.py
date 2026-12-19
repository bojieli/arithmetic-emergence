from pathlib import Path
s=Path('bound.cpp').read_text().replace(' L=N;', ' L=N;build(6,false);')
s=s.replace('    auto price=', '''    struct Move {int j,id;};
    vector<Move> candidates;
    for(int j=0;j<L;j++){
        int old=A.code(j);for(int id:groups[W[old].group])if(id!=old)candidates.push_back({j,id});
    }
    double need[N][N];
    double best=1e100,shortage=1e100;int at=0,bj=0,bid=0,now=0;
    auto price=''')
s=s.replace('                lower=min(lower,cost-umax[l]);','                need[l][t]=cost;lower=min(lower,cost-umax[l]);')
s=s.replace('    };\n    int firstfail=0;', '''        if(now){
            for(auto m:candidates){
                int a=A.pos[m.j];double demand=0,gap=0;
                for(int offset=1;offset<6;offset++){
                    int t=P[W[m.id].offset[offset]][a],l=(m.j+offset)%L;
                    if(t==A.pos[l])continue;
                    demand=max(demand,need[l][t]/umax[l]);
                    gap+=max(0.,need[l][t]-umax[l]);
                }
                if(demand<best){best=demand;at=now;bj=m.j;bid=m.id;}
                shortage=min(shortage,gap);
            }
        }
    };
    int firstfail=0;''')
s=s.replace('            price(sep,ratio);','            now=step;price(sep,ratio);')
s=s.replace('    double e=0;', '''    printf("%d %d %d %d %.12g %.12g %.12g\\n",i,at,bj,bid,best,shortage,ratio);fflush(stdout);
    continue;
    double e=0;''')
s=s.replace('step<=32||(!(step%16)&&step<=256)||(!(step%128)&&step<=2048)','step<=64||(!(step%8)&&step<=256)||(!(step%64)&&step<=2048)')
Path('primitive.cpp').write_text(s)
