# Week 4 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 4.1 Vectors and norms | `week04-lesson4-1-vectors-and-norms.pptx` | `../lesson-4-1.html` |
| 4.2 Dot products and angles | `week04-lesson4-2-dot-products-and-angles.pptx` | `../lesson-4-2.html` |
| 4.3 Matrices and matrix operations | `week04-lesson4-3-matrices-and-matrix-operations.pptx` | `../lesson-4-3.html` |
| 4.4 Matrix multiplication | `week04-lesson4-4-matrix-multiplication.pptx` | `../lesson-4-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week04-lesson4-1.mp4`, and set `data-src="videos/week04-lesson4-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
