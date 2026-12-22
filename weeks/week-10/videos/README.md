# Week 10 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 10.1 Counting without listing | `week10-lesson10-1-counting.pptx` | `../lesson-10-1.html` |
| 10.2 The rules of probability | `week10-lesson10-2-probability-rules.pptx` | `../lesson-10-2.html` |
| 10.3 Conditional probability and independence | `week10-lesson10-3-conditional-probability.pptx` | `../lesson-10-3.html` |
| 10.4 Bayes' theorem | `week10-lesson10-4-bayes-theorem.pptx` | `../lesson-10-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week10-lesson10-1.mp4`, and set `data-src="videos/week10-lesson10-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
