# Autonomous readouts on finite pairs

Take all functions F on (Z/q)². Starting from each (a,b), the first coordinate after t steps must equal a+b, and after s steps must equal ab, modulo q. Both times are fixed independently of the input. No other registers are available.

## Counts of labelled functions

Each row lists s from 1 to 6. A range for t gives the same row at each listed time.

| q | t | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 0 | 1 | 1 | 1 | 0 | 2 |
| 2 | 2 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2 | 3 | 0 | 1 | 0 | 1 | 0 | 1 |
| 2 | 4 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2 | 5 | 0 | 1 | 1 | 1 | 0 | 2 |
| 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 1 | 1 | 2 | 0 | 1 |
| 3 | 2–6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 1 | 0 | 1 | 1 | 22 | 6 | 20 |
| 4 | 2–6 | 0 | 0 | 0 | 0 | 0 | 0 |

For every q ≥ 2, (t,s) = (1,2) forces F(a,b) = (a+b,ab−a−b) by applying the sum rule twice. If s divides t, (0,1) keeps zero as first coordinate on all s-step multiples by the product rule, contradicting the sum rule.

**Modulus 6 breaks the pattern.** Witnesses exist at (2,6) and (3,6), even though both are impossible modulo 3. Any such F must fail to respect reduction modulo 3. Otherwise the induced function on residue pairs would solve the same problem modulo 3. At (3,6), F³ necessarily equals the unique (1,2) map. Thus an iterative cube root exists modulo 6 even though there is none modulo 3. The two searches at q = 6 stop after one solution apiece. No claim is made about larger times.

## Reproduction and completeness

Run `python3 search.py` with Python 3.10+ to regenerate `search.json`. Each witness array stores F at index qa+b using the same encoding for values. The first 108 rows are exhaustive. The last two rows report lower bounds.

The search maintains domains Dᵢ(x) for Fⁱ(x). For observed readings Rⱼ and Rₖ at j ≤ k, every candidate y for Fᵏ⁻ʲ(x) must satisfy Rⱼ(y) = Rₖ(x). Two states with unequal readings at k cannot merge at any time ≤ k. Finally Fⁱ⁺ʲ(x) must belong to Dⱼ(y) for y = Fⁱ(x). This removes intermediates whose onward domain misses the endpoint domain, restricts the endpoint to the union of possible onward domains, and restricts a forced intermediate's onward domain to the endpoint domain. Each deletion preserves all solutions. Branching on one domain partitions solutions because F determines all iterates. Singleton first-step maps are checked by direct forward iteration.

All 36 binary counts also agree with enumeration of all 256 maps. An independent path-tracing search checks the 20 ternary cases with min(t,s) ≤ 2.
