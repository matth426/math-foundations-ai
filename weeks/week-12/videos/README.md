# Week 12 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 12.1 Populations and samples | `week12-lesson12-1-populations-and-samples.pptx` | `../lesson-12-1.html` |
| 12.2 Sampling variability | `week12-lesson12-2-sampling-variability.pptx` | `../lesson-12-2.html` |
| 12.3 The Law of Large Numbers | `week12-lesson12-3-law-of-large-numbers.pptx` | `../lesson-12-3.html` |
| 12.4 The Central Limit Theorem | `week12-lesson12-4-central-limit-theorem.pptx` | `../lesson-12-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week12-lesson12-1.mp4`, and set `data-src="videos/week12-lesson12-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
