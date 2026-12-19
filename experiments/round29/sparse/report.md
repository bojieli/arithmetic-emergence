# Can a few detectors identify an unseen graph?

With 16 addressed stations on 2,048 sites, four adaptive launches uniquely identified a graph in 378 of 408 noiseless trials within a specified family of 17 possibilities. A broader class admits an exact obstruction. Two nonisomorphic graphs give identical arrival times from 654 possible launch sites to every detector. Even a perfect adaptive experiment confined to those sources cannot distinguish this pair.

## What the clocks measure

Use the unsigned scalar rule $u_{t+1}=u_t+Au_t/4-u_{t-1}$ from a unit source and zero previous frame. Here $A$ is adjacency. The earliest nonzero response at distance $d$ equals the number of shortest paths divided by $4^d$, since shorter walks never reach that site. We therefore generate ideal onset times by breadth-first search. The experiment separates sparse coverage from the phase cancellation tested in round 28. It presumes ideal onset detection before imposing timing errors. The impossibility result below concerns unsigned first arrivals. Amplitude records, controllable twists and probes elsewhere could supply additional information.

## An explicit ambiguity beyond relabeling

Use coordinates $(x,y,z)$ with periods $(16,16,8)$, encoded by $128x+8y+z$. The original graph has steps incrementing x or incrementing y while adding x to z, plus their inverses. Remove edges $(0,8)$ and $(384,395)$ and insert $(0,384)$ and $(8,395)$. Both graphs remain simple, connected, four-regular and bipartite. The original has no four-cycle. The modified graph has exactly one. Their distance between sites 0 and 384 changes from three to one.

For each possible source away from the four endpoints, retain its original distance labels. On the modified graph check that labels differ by one across each edge and that each positive label has a neighbor one lower. Only the four endpoints need rechecking. The first condition bounds the distance from below and the second constructs a matching path. Exactly 654 sources pass this test. Independent breadth-first searches check the entire distance vectors again for the first 16. Choosing any detectors and confining all launches to this set yields identical observations. This is a deliberately constructed ambiguity. It does not estimate the probability of failure under random placement.

## Restricting the graph family

Keep the same periods and change the increment in z during a positive y step to $kx$. Add c to z on wrapping forward in x and b on wrapping forward in y. Use inverse shifts on reverse edges. The script lists 17 specified triples $(k,c,b)$ selected to have distinct distance-shell histograms. The shifts commute with changing x by 16 because $16k$ vanishes modulo eight. Left translations under the group product

$$
(x,y,z)(u,v,w)=(x+u,y+v,z+w+kxv)
$$

descend to these quotients. This makes each graph vertex-transitive. The distinct shell histograms establish pairwise nonisomorphism. This selection favors model identification and excludes arbitrary local changes such as the edge switch.

In the addressed experiment the observer knows the coordinate addresses of the installed stations. All remaining sites have neither sources nor detectors. Use 24 uniform placements per station count and try all 17 models on each. Every station acts as a passive receiver and can be selected once as a source. Test random order against an adaptive choice minimizing the sum of squared block sizes when candidate models are partitioned by their predicted next timing vector. For equal weights this minimizes expected surviving count under exact observations. After each launch retain all models matching the available exact data. In the jitter test include models within four squared ticks of the smallest accumulated squared error for choosing the next launch. This last choice is heuristic. Final selection always uses the smallest loss over the full list with randomized tie breaking. Both policies share the same potential observations.

## Identification and prediction are distinct

Four noiseless launches at four stations uniquely identify 257 of 408 models. At eight stations four adaptive launches identify 325 versus 318 for random launches. At 16 stations the corresponding counts are 378 versus 351. Doubling the adaptive budget to eight launches still yields 378 in these placements. Correct selections including ties reach 401 at four adaptive launches. A lucky tie does not count as unique identification.

Erase each directed observation independently with probability 0.25. Four adaptive launches at 16 stations still uniquely identify 373 cases. Adding independent Gaussian timing jitter of standard deviation one tick to the surviving observations gives 381 correct selections versus 361 for random launches. With jitter all models have positive likelihood. Correct selection here measures classification accuracy.

For each placement score 512 randomly drawn pairs with both endpoints outside the station set. These addresses are used only for evaluation. The adaptive jitter experiment at 16 stations predicts about 99.89% of those distances exactly. Several candidate graphs differ on very few distances, so this high score coexists with classification errors. The pair scores share graphs and placements and are dependent.

## Withhold even the station addresses

For a separate one-launch control, draw the other stations uniformly without replacement. A candidate with $h_d$ sites at distance d from the source has likelihood proportional to $\prod_d {h_d\choose n_d}$ for the observed counts $n_d$. Randomly break maximum-likelihood ties. At 16 total stations this identifies 690 of 1,360 cases, with only 50 having a unique feasible model. At 256 stations the counts are 902 and 80. A full census distinguishes all 17 by construction. For comparison, a single uniformly chosen launch among 16 addressed stations yielded 354 correct and 308 uniquely feasible cases out of 408. The address-free and addressed tests use different random samples. Multiple anonymous launches were outside this control.

Run `python3 run.py` to regenerate `results.json`. It includes all shell histograms, switch witnesses, detection conditions and raw counts. The computational conclusion is conditional. Sparse clocks can select among well-separated specified graphs, while unseen connectivity remains underdetermined even with degree, bipartiteness and site count fixed.
