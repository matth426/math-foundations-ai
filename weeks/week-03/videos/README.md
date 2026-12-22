# Week 3 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 3.1 Equations and inequalities | `week03-lesson3-1-equations-and-inequalities.pptx` | `../lesson-3-1.html` |
| 3.2 Exponents, logarithms and summation | `week03-lesson3-2-exponents-logarithms-and-summation.pptx` | `../lesson-3-2.html` |
| 3.3 Functions and their graphs | `week03-lesson3-3-functions-and-their-graphs.pptx` | `../lesson-3-3.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week03-lesson3-1.mp4`, and set `data-src="videos/week03-lesson3-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
