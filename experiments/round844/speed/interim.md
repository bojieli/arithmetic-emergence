# Three new W kicks

The R841 predictions (`../../round841/models/forecast.csv`) and their checksums were verified. The .10 history remains pending. Measured velocity and online rate use 40–200. Errors below are observed minus predicted in millionths of rest rate. The independent speed is .713625356. Anchors use a single W boost.

| Kick | Velocity | Rate | Fixed square root | Anchored square root | Anchored fourth order | Anchored quadratic | R40 power ratio |
|---|---:|---:|---:|---:|---:|---:|---:|
| .25 | .281989 | .918634 | 17 | 121 | 553 | 2417 | .920 |
| .40 | .399944 | .828343 | 148 | 379 | −552 | −3122 | .830 |
| .48 | .443477 | .783620 | 160 | 459 | −2452 | −9159 | .781 |

The .48 launch-speed forecast .449219 overshot. Its unconditional anchored rate forecast .776699 missed by .006921. At measured velocity, the square root performs well, though substituting a displacement center shifts its fixed-speed residual from .000160 to .001870. That sensitivity matters when discriminating higher-order models. The two fast launches fail retention. Only .25 simultaneously passes the retention and rate thresholds here. Detector comparisons (`latest.log`) and law scores (`../../round845/speed/latest.log`).
