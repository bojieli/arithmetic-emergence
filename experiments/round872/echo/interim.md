# Canceling a differential rate in one interval leaves it in another

The six pulse histories are complete. A saved P reference prefix through 724 covers every inverse-phase measurement. The frozen design (`freeze.sha256`) passed checksum verification. All R28, R36 and R42 tests pass. A final comparison with the complete reference follows separately.

| R36 clock pair | Window | Prediction | Odd ppm | Even ppm | Original sign | Reversed |
|---|---|---:|---:|---:|---:|---:|
| M−W | 540–720 | 0 | .011 | .791 | .802 | .781 |
| P−W | 540–720 | 0 | .652 | .860 | 1.512 | .208 |
| M−W | 600–720 | 2.090 | 2.165 | .771 | 2.936 | −1.393 |
| P−W | 600–720 | 17.960 | 18.841 | .879 | 19.719 | −17.962 |

Only the odd part, half the difference between signs, was targeted. The nonzero half-sums and narrower-window rates show why selecting one average can mask a response. Prefix scores (`prefix.log`).
