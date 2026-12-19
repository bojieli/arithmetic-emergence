# Could the universe be computational?

Three-minute film (`film.mp4`) · [Transcript](transcript.md) · [Subtitle file](film.srt) · [Cover](cover.png)

A 1920×1080 film at 24 frames per second with synthetic English narration, original synthesized music and open captions. The separate subtitle file is intended for import or accessibility. Enabling it over the video may duplicate the embedded text. The first-person account reflects the project author's description of the experiment. The 32 GPU graphic illustrates assigned capacity. It is not a telemetry recording.

## Scientific sources

- **00:00–00:24** The animated array represents the 125 internal labels. Space, time and field dynamics are supplied. Motivation and experimental account follow the [article](../04-x-article.md).
- **00:24–01:00** Operation order and multiplication are mathematical diagrams. The [125 detector readings](../visuals/algebra/README.md) use the first positive band. The two systems share the set of frequencies. The count of distinct responses is specific to this comparison.
- **01:00–01:36** The five-site diagram illustrates sampling. [R1160](../../round1160/cycles/report.md) and [R1163](../../round1163/launch/report.md) supply the amplitude comparisons. The error measures the largest fractional change in internal rotation charge over 100 units. The pure-mode power requires the assumptions in the [technical paper](../05-charge-scaling.md).
- **01:36–01:48** The [pulse simulations](../visuals/speed/README.md) compare particular spatial sequences with uniform lines. The limit is an analytical result under specific preparation conditions. The pulses alone cannot establish an upper bound.
- **01:48–02:12** The [formation and survival records](../visuals/matter/provenance.md) use spherical symmetry. Central slices interpolate shell density with fixed color scales. The comparison circle has radius 50. Long-run retention uses radius 100 and a trailing mean relative to the early core.
- **02:12–02:24** The [feedback comparison](../../round1247/release/report.md) uses the width-16 Gaussian and spacing .5. The gauges show nonneutral energy inside radius 24 relative to the initial whole-domain value. At time 768 the one-way case retains 0.63% and the responding case 82.76%. The latter stays above 77% throughout. This comparison uses the reduced mean-field equations. The long-lived object in the previous scene uses a separate preparation and aperture.
- **02:24–02:36** [Gravity](../visuals/gravity/README.md) uses measured core positions with displacement enlarged thirtyfold. The analytic deflection comparison is exaggerated. The neutral wave is a light analogue.
- **02:36–02:48** The [return test](../../round1244/cycle/report.md) shows the full envelope model at spacing .25, with a 2% dip. The field trace gives equal screen width to each stage. The bars give the largest error of either rhythm or their difference, over intervals lasting at least 32 predicted units within each stage. The [72-run check](../../round1246/adiabatic/report.md) varies sign, duration, mesh and preparation. Every run missed the post-return target.
- **02:48–03:00** The closing question concerns distinct kinds of moving matter in a single model. The simulations vary in their assumptions.

## Reproduction

Run from this directory in the research repository on macOS with Arial, Georgia, Avenir Next, a C compiler and FFmpeg. Use a fresh directory specified by FILM_WORK, default /tmp/fieldfilm. Install Python 3.12 there as .venv with kokoro-onnx 0.6.1, onnxruntime 1.32.0, soundfile 0.14.0, numpy 2.5.5, scipy 1.18.1 and pillow 13.0.0. The [Kokoro ONNX release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) provides kokoro-v1.0.int8.onnx and voices-v1.0.bin. Place them in FILM_WORK. The voice is af_heart. No manuscript text is sent to a speech service. Run voice.py and sound.py with this environment, then sh render.sh and the verification script. A clean work directory avoids reusing previous speech segments. Graphs require the original repository records.
