# R1022 final age report

The online local estimator reconstructs an unseen chirped incident scalar with sub-percent pointwise error. Integrating its inferred lapse gives useful elapsed-time estimates during the pulse, but does not produce a universal clock age after the pulse. The detailed report is in report.md. The table below is the final elapsed-time result. Values are microtime RMS, with raw phase age, online recovered time, and a known-pulse oracle.

|Input|Active raw|Active online|Late raw|Late online|Late oracle|Final online|Worst final|
|---|---:|---:|---:|---:|---:|---:|---:|
|Chirp dense|15442|146|100|67|105|60|97|
|Chirp random|15861|155|100|83|125|80|125|
|Chirp coherent|16404|169|100|107|131|102|156|
|R1008 restored dense|31394|421|591|532|582|950|1858|
|R1008 stripped dense|31394|450|619|593|609|814|1572|
|R1008 restored fractional|31159|1075|590|1711|1638|1975|5405|
|R1008 stripped fractional|31158|1081|618|1763|1645|2014|5830|

The estimator is causal and single-history, but relies on a matching isolated phase table, known sampling order, local multi-channel access, and phase monotonicity. It cannot resolve clock memory that is indistinguishable from a self-field response.

See report.md for the complete results and assumptions. The exploratory one-sided degree-four integration of the same recovered lapse cuts clean fractional restored/stripped late RMS to 511.07/650.47 microtime. With channel SD 10⁻⁵ these return to 1937.31/2016.13. In the no-noise case, even substituting the true incident field leaves 583.71/610.98. 
