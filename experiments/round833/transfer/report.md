# R833 · Diffusion leaves too little energy where a switch needs it

**At 90% capture, conservative nearest-neighbor diffusion cannot fund a first legal switch on any of these 16 starting paths.** At perfect capture two paths briefly admit one distinct edit each. The actual random proposals miss both. After relaxation the cheapest single-site change costs at least 1.441 times one site's uniformly diffused balance, even with perfect capture.

**Explicit transfers to the sites requesting work do support changes.** At 90% capture, directing the proposals by estimated flux improvement reduced median W split from 1.554% to 1.204% with a five-hop request and five-hop reply. Both paths and funding decisions were computed locally in the edited segment. The protocol still assumes a scheduler, coordinated transport and simultaneous commitment.

## First-edit obstruction

Use the first 16 [R828](../../round828/store/report.md) initially unit-strain chains with no stored work. After each local field relaxation tick, credit the stores exactly as in R828. In the diffusion test each site then keeps half and sends a quarter to each neighbor. At a proposed switch require **each** changed site to pay its own fixed-strain cost. Either all can pay, or the proposal fails with no change. Pooling across 125 labels within a site remains. Test both always-request and the [R822](../../round822/local/report.md) six-bond flux rule. With η=.9 or 1 and either 1 or 16 ticks between attempts, neither rule accepted any switch in 20,000 proposals per combination. The result also held without store diffusion.

The static obstruction is independent of the proposal sequence. Given an unchanged initial path, let bⱼg denote the old stiffness, b′ⱼg the new one and F_g=1/meanⱼ(1/bⱼg). Equilibrium strain at j is Sⱼg=F_g/bⱼg. The change in twice the mean strain energy at that site is

    wⱼ = Σ_g Sⱼg² (b′ⱼg − bⱼg) / (125 L).

At equilibrium, diffused storage per site is η(.9495−K)/L where K=mean_g F_g. Minimize wⱼ over all sites and all different offsets, relaxing even the path constraints. Across seeds the cheapest possible site costs .005019–.005314, compared with .003476–.003508 available at η=1. The required multiplier is 1.441–1.515. At η=.9 the required balance is at least 1.60 times the equilibrium balance.

### Transient checks

An equilibrium estimate alone could miss affordable early changes. Before the first edit, stored balances are proportional to η. For every legal six-step primitive replacement, take the maximum of cost per changed site divided by that site's balance at η=1. This is the efficiency needed for the edit. Each attempted switch uses at least one relaxation tick. At tick zero all strains are one, so every site has zero total switching cost by the preserved stiffness histogram. Allowing a free initial edit would change this test.

- Through tick 256 all possible six-step edits at every starting position were enumerated at each tick. In 14 paths even the best required η>1. For seed 4 the replacement of site 15 by offset 65 was feasible over ticks 17–102, with minimum required η=.947467 at tick 40. For seed 7 site 60 could take offset 61 over ticks 14–22, with minimum η=.993049 at tick 17. The directed rule accepts these two if offered. Independent vectorized recomputation (`witness.txt`) finds one distinct change per seed with five different windows realizing each. These are first-switch possibilities under chosen proposals. The trajectories with randomly sampled proposals had none.
- From ticks 257 through 40,000, bound costs from below in short time intervals. For each positive stiffness difference use the smallest S² in that interval, and for each negative difference use the largest. Divide by the largest balance at that site in the interval. Keep the hardest changed site for each edit and minimize over all edits. The weakest bound across intervals and seeds is 1.10955.
- After 40,000 the flux remains between its current channel-wise minimum and maximum because the fixed-coefficient update is a convex combination. Use these extrema to bound future S². No balance can exceed the largest current balance plus all remaining field energy above K, since diffusion is averaging. Even allowing arbitrary one-site changes, the smallest resulting multiplier is 1.44121.

These numerical bounds include future ticks by induction on the absence of any first switch. They use double precision without certified interval rounding and apply only to these initial paths, the specified diffusion and the six-step edit class. Early and full scan (`fine.txt`) · Post-256 scan (`late.txt`) · Tail and static bounds (`bounds.txt`). The all-offset early bounds in bounds.txt alone are too weak because they admit illegal changes.

## Finite transfers

An implementation check first freezes the elastic field, gathers contributions by adjacent links and distributes the budget to pay each site's demand. Its paths and ledgers reproduce all 96 primary R828 checkpoints at η=.9 within 1.2×10⁻¹⁵. This is a routing check on the previous shared-budget solution.

[Delayed routing](delay.cpp) starts with 16 ordinary ticks. The current six local balances are placed in packets. A request gathers their energy and snapshot information toward the left over five nearest-neighbor hops. The reply moves back across the segment, assigning each bond its estimated work and returning unused funds in proportion to the initial balances. If the quoted work is unaffordable or rejected by the sensor, the original contributions return. The field advances one tick per hop. Energy newly released during the ten hops stays local. There is no background diffusion of storage in these directed-transfer trials. At the end every bond recomputes its actual cost against its own balance. If the price rose too far, all veto and the transported balances stay at their destinations. Successful switches debit the current per-site amounts. The action uses the original snapshot decision and the live affordability check. Idle proposals consume the same field time.

In the basic test the elastic field pauses for final coordination. A follow-up allows ten more ticks for veto and reply. During these ticks only the six involved sites are locked by disabling all flux exchanges touching them. The rest of the field relaxes normally with the same dissipation accounting on active edges. This lock and the synchronized update of all involved offsets are explicit control assumptions. The code evaluates the equivalent final veto as a reduction on the locked sites. It does not model signal processing costs.

| η=.9, 16 seeds × 1250 attempts | Median accepted | K excess | W RMS | Pairs improving both vs unbiased |
|---|---:|---:|---:|---:|
| Diffusion only, 16 ticks | 0 | 1.073% | 1.579% | 0 |
| Strict debit, no transfer, 26 ticks | 0 | 1.073% | 1.579% | 0 |
| Immediate shared payment, 26 ticks | 70 | .610% | 1.168% | 14 |
| Delayed transfer, 16+10 ticks | 71.5 | .603% | 1.204% | 14 |
| Delayed transfer with local lock, 16+10+10 ticks | 68 | .585% | 1.173% | 15 |

Table values use the directed sensor except for the comparison counts. K excess and normalized W RMS are the frozen h→0 curvature metrics of [R819](../../round819/relax/report.md). At η=.9 the ordinary delayed protocol funded 1,130 directed quotes. Fifteen failed the final price check. Of 1,115 actual changes, 421 raised fully relaxed K. The unbiased route completed 2,337 of 2,359 quotes. The lock variant completed 1,076 of 1,082 directed quotes, compared with 2,332 of 2,349 unbiased. Perfect capture with ordinary delayed routing produced directed W RMS 1.198% versus 1.499% unbiased. No delayed endpoint brought every mass branch within 1% of neutral. Storage, heat and field accounting errors across these tests remained below 5×10⁻¹⁴ in twice-energy units.

The transport logic **actively concentrates energy**, using a six-site rule and free lossless packets. Passive diffusion lacks this targeting. Neither a self-organizing scheduler nor a source of initial strain follows from the original arithmetic model.

[Protocol](protocol.md) · Scoring and counters (`results.txt`) · [Replay](replay.sh). Run `sh replay.sh` here with clang++, NumPy and SciPy. The path and score code reuses earlier rounds. The optional one-tick immediate-pool stress test includes a small amount of exothermic credit, recorded separately. No delayed run required such a credit.
