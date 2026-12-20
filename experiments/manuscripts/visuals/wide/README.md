# Article figures

The paths in `04-x-article.md` set the reading order. Each animated GIF has a PNG of the final frame for print and reduced motion. The 39 figures measure 1440 × 810. The cover and the optional summary table measure 1920 × 1080.

Run these commands from `manuscripts` in the research workspace. The renderers use Python, NumPy, Pillow, the local fonts and helpers in `visuals/story`. The document build also uses Pandoc, Chrome and Poppler. The raw experiment folders are outside the publication archive.

```sh
python3 visuals/wide/companions.py
python3 visuals/wide/duration.py
python3 visuals/wide/dimensions.py
python3 visuals/wide/timearrow.py
python3 visuals/wide/plots.py
python3 visuals/wide/tests.py
python3 visuals/wide/discovery.py controls window
python3 visuals/wide/motion.py
python3 visuals/story/cover.py
python3 visuals/story/gallery.py
python3 build.py 04
python3 package.py
python3 visuals/wide/verify.py
```

For a single chart, pass its function name, for example `python3 visuals/wide/plots.py scaling`. The scaling and resolution plots use rounds 1160 and 1177. The long survival record combines rounds 654 and 661. The clock comparisons use separate records for the long run and the reversal test. The memory and observer charts use rounds 1091 and 1095. See the renderers for file paths and selection criteria. The animations include explanatory drawings and numerical replays. The captions describe what is measured in each case.

The gallery separates seven earlier clock illustrations from the article. The upload package includes the article figures, their stills, the cover and the summary table.

The three-site window shows potential influences between observations, not particle trajectories. The pass counts use the native-law rows in round1094/observer/controls.csv and the thresholds in round1095/selection/selection.py. The primary tracks are IDs 8 through 39. The remaining 16 tracks are controls. Section 5 uses the archived R535 snapshots. The source labels C, A, B are relabeled A, B, C in timestamp order and presented as C, A, B. The two surviving orders follow from a unique middle frame and reversal symmetry. The force comparison illustrates a rescaling of the recorded gaps. All figures and explanations display without buttons.

The conversation about the anthropic principle in the introduction to Part III paraphrases the author’s question, the assistant’s circularity example and the follow-up request for experiments on 16 December 2026. The article draws no conclusion about the frequency of intelligent observers.
