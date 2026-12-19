from pathlib import Path
s=Path('../../round828/store/strict.cpp').read_text()
i=s.index('    if(sensor==1')
j=s.index('    for(int i=0;i<k;i++){\n        auto &cash',i)
s=s[:i]+'''    // Snapshot the proposed window and put old balances in local packets.
    double old[6],packet[6],alloc[6],before=0;
    double now=0;
    for(int i=0;i<6;i++){
        int l=(j+i)%L;
        old[i]=packet[i]=bank[l];bank[l]=0;
        before+=old[i];costs[i]/=L*N;now+=max(0.,costs[i]);
    }
    for(int i=5;i>0;i--){
        tick();packet[i-1]+=packet[i];packet[i]=0;
    }
    bool wants=(sensor==0||estimate<-1.e-13);
    if(wants)requested++;
    bool funded=wants&&packet[0]>=now;
    if(funded)negotiated++;
    double spare=packet[0]-now;
    for(int i=0;i<6;i++){
        alloc[i]=funded&&before>0?max(0.,costs[i])+old[i]*(spare/before):old[i];
        if(i<5){
            assert(packet[i]+1e-13>=alloc[i]);
            packet[i+1]=max(0.,packet[i]-alloc[i]);packet[i]=0;
            tick();
        }else{
            assert(abs(alloc[i]-packet[i])<1.e-13);alloc[i]=packet[i];
        }
        bank[(j+i)%L]+=alloc[i];
    }
    if(!funded){if(wants)broke++;return;}
    // Requote from the live post-message field. A local failure vetoes the switch.
    bool feasible=true;
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=nw[i];double value=0;
        for(int g=0;g<N;g++){
            double y=f[l][g]*Z[p][g];
            value+=y*y*(B[t][g]-B[p][g]);
        }
        costs[i]=value/(L*N);
        if(costs[i]>bank[l])feasible=false;
    }
    if(!feasible){broke++;stale++;return;}
''' +s[j:]
s=s.replace('long requested=0,broke=0;', 'long requested=0,broke=0,negotiated=0,stale=0;')
s=s.replace('    printf("%d %d %d %.4g','    printf("%ld %ld ",negotiated,stale);\n    printf("%d %d %d %.4g').replace('printf("seed eq','printf("negotiated stale seed eq')
s=s.replace('if(target!=old)A.propose(j,target,sensor);','if(target!=old)A.propose(j,target,sensor);else for(int t=0;t<10;t++)A.tick();')
Path('delay.cpp').write_text(s)
