# Week 11 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 11.1 Random variables | `week11-lesson11-1-random-variables.pptx` | `../lesson-11-1.html` |
| 11.2 Expected value and variance | `week11-lesson11-2-expected-value-and-variance.pptx` | `../lesson-11-2.html` |
| 11.3 Bernoulli and Binomial | `week11-lesson11-3-bernoulli-and-binomial.pptx` | `../lesson-11-3.html` |
| 11.4 The Normal and other distributions | `week11-lesson11-4-normal-and-other-distributions.pptx` | `../lesson-11-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week11-lesson11-1.mp4`, and set `data-src="videos/week11-lesson11-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
