# Can one local measurement resolve a distance ambiguity?

Yes for the pair examined here. One exact reading at the launch site at tick 28 distinguishes two graphs from any of their 2,048 sites. At 32 sites the entire local record through tick 27 is identical. Tick 28 is therefore the earliest guaranteed time under this launch and local readout. The weakest difference is only $5.94\times10^{-13}$. Waiting longer can improve discrimination under noise.

## Which ambiguity?

Use the round 29 graph with periods 16, 16 and 8 and identifiers $128x+8y+z$. The four steps increment x or increment y while adding x to z, and their inverses. Call its adjacency A. Form B by replacing edges $(0,8)$ and $(384,395)$ with $(0,384)$ and $(8,395)$. This introduces a four-cycle. The two connected four-regular graphs have identical distances from 654 possible sources to **all** receivers. No number of unsigned onset-time measurements from these sources distinguishes them. An unrestricted source at site 0 immediately distinguishes them by timing at 384.

For either adjacency G launch $u_{-1}=0$, $u_0=e_s$, with

$$
u_{t+1}=u_t+Gu_t/4-u_{t-1}.
$$

At distance d the first response equals the shortest path count divided by $4^d$. From 622 ambiguous sources this amplitude differs at some receiver. Two fixed receivers, 0 and 8, already cover all 622. No single receiver covers more than 438. If receivers also have to belong to the 654-site subset, only 254 sources give any differing onset amplitude. For 32 sources even perfect shortest path counts at every detector agree. For example from source 22, both first responses at receiver 0 are $1/256$ at tick four. The fields first differ somewhere at tick six and at the source itself at tick 14.

## Exact return calculation

Define $F_t(G)$ by $4^t u_t=F_t(G)e_s$. It starts at the identity, with previous frame zero, and obeys the integer recurrence

$$
F_{t+1}=(4I+G)F_t-16F_{t-1}.
$$

Write $p=e_0-e_{395}$ and $q=e_{384}-e_8$. The perturbation is $B-A=pq^T+qp^T$. Expanding the difference of generating functions, or iterating the forced recurrence, gives

$$
F_t(B)-F_t(A)=\sum_{i=0}^{t-1}F_i(A)(B-A)F_{t-1-i}(B).
$$

Symmetry therefore reduces all diagonal differences to four vector histories. The script cross-checks six sites by direct propagation through tick 64. As an independent check it computes the first nonzero diagonal difference of ordinary walk powers by telescoping $B^t-A^t$. Since $F_t$ has leading coefficient one in G, this first differing moment equals the first differing scaled return, verified for all 654 ambiguous sources.

A is vertex-transitive by left translations $(x,y,z)\mapsto(a+x,b+y,c+z+ay)$, so its local reading is independent of location. At tick 28 every diagonal of $F_{28}(B)$ differs from that common reference. One bit recording whether the return equals the reference suffices under exact measurement. The test requires the two specified models, a unit launch and calibrated time and gain. No site address is needed for the decision. It is a test of two hypotheses, with no claim of unique graph reconstruction from a scalar.

## Held-out locations and noise

Use the 322 ambiguous sites with $y<8$ to choose one tick from 0 through 64 maximizing the smallest absolute difference on those sites. This selects tick 55. Evaluate on the 332 remaining sites. Their smallest amplitude gap is $2.05\times10^{-6}$, below the training minimum of $4.03\times10^{-5}$. The split is spatial and exploratory. All sites belong to the same fixed graphs.

Call B when the absolute deviation from the known A reference exceeds three standard deviations. Integrate Gaussian measurement noise exactly, with equal graph weights and uniform test locations. At standard deviation $10^{-5}$, balanced accuracy is 77.69% at tick 28 and 99.32% at tick 55. At $10^{-4}$ it is 68.72% and 92.14%. No launch variation, uncertain coupling or clock jitter enters these values. Exact separation does not guarantee practical detection.

## A separate pair with identical local histories forever

Take two graphs on pairs modulo four. In one, connect sites in the same row or column. In the other use steps $\pm(1,0)$, $\pm(0,1)$ and $\pm(1,1)$. Enumeration finds eight four-vertex cliques in the first and none in the second. For either adjacency H the script checks that every site has six neighbors and every distinct pair has two common neighbors. Thus $H^2=4I+2J$ where J is the all-ones matrix and $HJ=6J$. Every polynomial in H reduces to the same combination of $I,H,J$ for both graphs. Their diagonals agree, so every local return under this recurrence agrees for all time. Even adding independent local return experiments at all sites would leave this pair unresolved. Cross-site records carry information excluded from that control.

Run `python3 run.py` to regenerate `results.json` with the Python standard library.
