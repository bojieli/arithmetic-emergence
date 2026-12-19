# Effect of forecast precision

In the precision sweep only the forecast passed to the controller is altered. The half variants separately reduce the amplitude of the b input. Each carrier case uses four nonzero first messages and four observations. Prim refers to +42. The step suffix gives fractional bits in the absolute rounding grid. The bias suffix specifies half a step of systematic error at that precision. Old and new refer to solitary controls. With controls includes pre-write, old-only and solitary-second success for the same input at that time. Joint applies spatial criteria. Blank records a driven field with no carrier.

| Variant | Pre /4 | Prim /4 | Direct /16 | With controls /16 | Joint /16 | Old /16 | New /16 | Blank /16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| exact | 4 | 4 | 16 | 16 | 8 | 16 | 16 | 0 |
| binary32 | 4 | 4 | 16 | 16 | 8 | 16 | 16 | 0 |
| step15 | 4 | 4 | 16 | 16 | 8 | 16 | 16 | 0 |
| step14 | 4 | 4 | 16 | 16 | 8 | 16 | 16 | 0 |
| step13 | 2 | 0 | 2 | 0 | 0 | 1 | 1 | 3 |
| half | 4 | 4 | 16 | 16 | 8 | 16 | 16 | 0 |
| half-off | 4 | 0 | 4 | 4 | 2 | 16 | 16 | 4 |

## Detector events

Counts are cell events across all five scan settings and all histories on each background. Silent includes ticks with no applied input, including the no-write subset in the last column. The half-off comparator has no trigger. The bias trials have no inputs.

| Variant | Background | In support | Missed | Outside on b | On a | Silent | No-write subset |
|---|---|---:|---:|---:|---:|---:|---:|
| exact | carrier | 41882880 | 0 | 0 | 0 | 0 | 0 |
| exact | blank | 41882880 | 0 | 0 | 0 | 0 | 0 |
| binary32 | carrier | 41882880 | 0 | 0 | 0 | 0 | 0 |
| binary32 | blank | 41882880 | 0 | 0 | 0 | 0 | 0 |
| step15 | carrier | 41882880 | 0 | 0 | 0 | 0 | 0 |
| step15 | blank | 41882880 | 0 | 0 | 0 | 0 | 0 |
| step14 | carrier | 41881534 | 1346 | 0 | 0 | 0 | 0 |
| step14 | blank | 41882522 | 358 | 0 | 0 | 0 | 0 |
| step13 | carrier | 41859886 | 22994 | 36767442 | 55817489 | 51843904710 | 0 |
| step13 | blank | 41874660 | 8220 | 13682372 | 31661018 | 27028897147 | 0 |
| half | carrier | 38383320 | 3499560 | 0 | 0 | 0 | 0 |
| half | blank | 38383320 | 3499560 | 0 | 0 | 0 | 0 |
| bias14 | carrier | 0 | 0 | 0 | 0 | 0 | 0 |
| bias14 | blank | 0 | 0 | 0 | 0 | 0 | 0 |
| bias13 | carrier | 0 | 0 | 0 | 0 | 17381250000 | 17381250000 |
| bias13 | blank | 0 | 0 | 0 | 0 | 17381250000 | 17381250000 |
