# Week 5 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 5.1 Systems of linear equations | `week05-lesson5-1-systems-of-linear-equations.pptx` | `../lesson-5-1.html` |
| 5.2 Determinants | `week05-lesson5-2-determinants.pptx` | `../lesson-5-2.html` |
| 5.3 Matrix inverses | `week05-lesson5-3-matrix-inverses.pptx` | `../lesson-5-3.html` |
| 5.4 Eigenvalues and eigenvectors | `week05-lesson5-4-eigenvalues-and-eigenvectors.pptx` | `../lesson-5-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week05-lesson5-1.mp4`, and set `data-src="videos/week05-lesson5-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
