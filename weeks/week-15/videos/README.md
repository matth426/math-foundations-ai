# Week 15 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 15.1 Numerical differentiation | `week15-lesson15-1-numerical-differentiation.pptx` | `../lesson-15-1.html` |
| 15.2 The trapezoidal rule | `week15-lesson15-2-trapezoidal-rule.pptx` | `../lesson-15-2.html` |
| 15.3 Simpson’s rule | `week15-lesson15-3-simpsons-rule.pptx` | `../lesson-15-3.html` |
| 15.4 Monte Carlo simulation | `week15-lesson15-4-monte-carlo-simulation.pptx` | `../lesson-15-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week15-lesson15-1.mp4`, and set `data-src="videos/week15-lesson15-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
