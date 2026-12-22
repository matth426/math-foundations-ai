# Week 13 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 13.1 Confidence intervals | `week13-lesson13-1-confidence-intervals.pptx` | `../lesson-13-1.html` |
| 13.2 Intervals for real data | `week13-lesson13-2-intervals-for-real-data.pptx` | `../lesson-13-2.html` |
| 13.3 Hypothesis tests and p-values | `week13-lesson13-3-hypothesis-tests.pptx` | `../lesson-13-3.html` |
| 13.4 Errors and power | `week13-lesson13-4-errors-and-power.pptx` | `../lesson-13-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week13-lesson13-1.mp4`, and set `data-src="videos/week13-lesson13-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
