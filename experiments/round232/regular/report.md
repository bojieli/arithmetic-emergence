# Two distinct graphs give identical answers to every fixed-position experiment

**An observer who can write and read all five counter components at one fixed position cannot distinguish these two graphs.** The equality holds for arbitrary sequences of local interventions, including feedback, throughout the nonlinear evolution. The graphs remain non-isomorphic after removing all axis labels and edge weights.

This is a counterexample in an explicit extension of the scalar model. In the original family [R219](../../round219/localorder/report.md), a point impulse distinguished all twelve candidate loop orders. Here we keep the same five-state arithmetic counter and add a 28-valued spatial index h. One position means one fixed tuple (x,y,w,h). Access to multiple h values at the same (x,y,w) is access to multiple positions.

## Construction

Each h is one of the 28 unordered pairs of symbols 0 through 7. Graph I joins pairs sharing a symbol. For Graph II mark the four pairs 01, 23, 45 and 67. Reverse adjacency between the marked set and its complement, leaving all other pairs unchanged.

Direct enumeration gives both graphs degree 12. Adjacent vertices have six common neighbors, and nonadjacent distinct vertices have four. Nevertheless Graph I contains eight complete subgraphs on seven vertices. Graph II has none.

The three periodic coordinates have lengths 20. The X step advances x and the Y step advances y while adding x modulo five to the arithmetic counter. A signed W step advances w by one in that direction, dividing its weight equally among the twelve hidden neighbors. Repeating s times uses the corresponding s-step weights. Each signed direction retains unit total weight. The alternating sign (−1)^(x+y+w) reverses on every unit and fifth link. We retain the fourth-link interaction and apply the original nonlinear bond expression to each endpoint before summing with its weight.

## Why every one-position experiment agrees

Partition the 28 vertices relative to the observer's h into its own vertex, its twelve neighbors and its fifteen other vertices. Each vertex in a given class has the same counts of neighbors in the three classes. Both graphs give exactly

    observer          0  12  0
    neighbor          1   6  5
    other             0   4  8

At every (x,y,w) and every counter value, initially identical states within a class remain identical. All unit, fourth and fifth moves have matching total weights into each class. Local nonlinearities and counter averages preserve equality, as does the next momentum and displacement update. A write at the observer changes only a singleton class. Therefore both observers receive the same answers at every step, and an adaptive observer chooses the same next intervention in both models.

The proof assumes a common initial state on these classes, including the undisturbed background, and interventions confined to that fixed position. It covers the whole time interval on which the rule is defined. It does not cover arbitrary unknown disturbances elsewhere, a moving observer or the ability to examine individual incident links. Even if an experiment is restarted at each possible position, identical one-position records provide no way to distinguish the graphs.

A direct simulation kept all 1,120,000 scalar components per graph. Across six feedback interventions with both momentum and displacement changes, the largest difference in the five measured displacements and five momenta was 5.33×10⁻¹⁵. The equality follows from the partition proof. This numerical result checks the implementation.

## What extra access resolves

**Two marked positions.** Write opposite displacements +1 and −1 to two counter entries at hidden label 02, one W layer above the detector at 01. Half the difference between those entries at the detector after one tick is 5.42124×10⁻⁶ in Graph I and zero in Graph II. The two labels denote a link in one graph only. This test needs known correspondence of the two positions.

**A pair with matching adjacency.** Hidden labels 57 and 37 are adjacent in both graphs. At a common (x,y,w), give both positions equal displacement four in every counter. At the first position the first-tick difference is about 4.45×10⁻²⁶ at coupling .032. The two graphs have different numbers of edges among those vertices' six common neighbors. The nonlinear interaction measures this difference. A [rational bound](pair-proof.md) proves a nonzero sign. This is much too small for ordinary double-precision detection. With the interaction coefficient set to zero the first-tick difference vanishes for this matched pair.

**Unmarked positions.** A network of observers can reconstruct unit connections using separate zero-mean impulses and counter contrasts. In the resulting unweighted graph, exactly eight common neighbors identifies two hidden nonneighbors in the same fibre. The connected components of that relation are copies of the hidden complement. Complementing them recovers the hidden graph and permits counting its seven-vertex cliques. Direct enumeration also verifies the corresponding invariant when the unit and fifth connections are merged or all three link lengths are merged. Thus the discrepancy is a property of the connectivity itself.

The operational lesson is that longer sampling or better calibration at one fixed position cannot resolve an exact equality of responses. The extra information comes from controlling or comparing distinct positions.

[Methods](methods.md) · Enumeration (`census.json`) · Full-field check (`field.txt`) · Two-position certificate (`certificate.txt`) · [Replay](replay.sh)
