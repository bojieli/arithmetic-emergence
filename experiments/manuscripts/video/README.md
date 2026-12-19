# Can arithmetic explain matter, time and gravity?

Three-minute introduction (`intro.mp4`) · [Cover](cover.png) · [Timed text](intro.srt) · [Transcript with sources](transcript.md)

This silent film uses 18 ten-second scenes. The first-person opening describes the author’s motivation and reported use of GPT-6.3 Astra and up to 32 GPUs. All main captions are part of the image. The optional SRT repeats those captions for players that can position them separately.

## Reading the figures

The opening traces the three horizontal and two vertical steps from the multiplication example. Each scientific illustration is one playback of a project GIF or a still PNG. Each GIF keeps its recorded frame durations to within one video frame, then holds the last frame. A short dissolve connects successive scenes. Animation time and time in each experiment differ.

The [arithmetic manuscript](../01-arithmetic.md) explains what can be recovered from wave signals. The [speed and clocks manuscript](../02-speed-clocks.md) specifies the preparation and clock comparisons. The [matter and gravity manuscript](../03-matter-gravity.md) gives the assumptions for the scalar field and energy measurements. The film compares several models. None of these experiments establishes a computational origin for the physical universe.

* The [arithmetic diagrams](../visuals/algebra/README.md) show step order and a comparison between two systems with the same frequencies. Sorting dots represents ordering the measurements.
* Formation (`../visuals/matter/formation.gif`) compares two laws from one preparation. The retention curve (`../visuals/matter/survival.png`) uses a larger radius and a long selected simulation. The energy reference is the early formed core. The [entropy calculation](../visuals/entropy/README.md) is a separate reversible experiment.
* The [propagation plots](../visuals/speed/README.md) distinguish a one-dimensional simulation from calculated effective fronts. The [clock plots](../visuals/clocks/README.md) compare a uniform moving state with separate return experiments. RMS means root mean square. The under-0.3% figure uses a specified tracker and correction. The second-half discrepancy assumes a prescribed incident field.
* The [gravity diagrams](../visuals/gravity/README.md) show measured centroid motion enlarged thirtyfold, then an analytic comparison with exaggerated bending and a conditional geometric argument. No electromagnetic field was simulated.

## Local reproduction

Run from this directory with FFmpeg, ffprobe, Python 3, Pillow and the standard macOS Georgia and Avenir Next fonts. The CPU encoder uses four x264 threads. A local Pillow installation can replace the uv prefix.

```sh
uv run --offline --with pillow python edit.py
uv run --offline --with pillow python -B check.py > verification.txt
```

The renderer also generates proof.jpg for layout checks. The verifier decodes the video, compares subtitles with on-screen text and writes decoded.jpg for inspection at 5.17 seconds into each scene. Both contact sheets are temporary. The verification record (`verification.txt`) refers to the delivered bytes. Different font and encoder builds can change the output hash.
