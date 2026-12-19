# Replay frozen intervals on reversed pulse order

Take the first coarse R1714 sensor phase witnesses from 4401 as fixed before seeing 4407. Compare phase from arm 2 on [17403.5,18003.5] and arm 1 on [17405.5,18006.5] without smoothing. Repeat on [17408.5,18024] and [17410.5,18027] using 49 readings per mean. Compute the first phase with an independent interpolation derivative and summed phase increments. Require strictly positive margins and R1693 overlap and physical gates. Report failures of these particular endpoints separately from the general search.
