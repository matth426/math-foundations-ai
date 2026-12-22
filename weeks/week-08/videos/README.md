# Week 8 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 8.1 Area under a curve | `week08-lesson8-1-area-under-a-curve.pptx` | `../lesson-8-1.html` |
| 8.2 The definite integral | `week08-lesson8-2-the-definite-integral.pptx` | `../lesson-8-2.html` |
| 8.3 Antiderivatives and the fundamental theorem | `week08-lesson8-3-the-fundamental-theorem.pptx` | `../lesson-8-3.html` |
| 8.4 Using integrals | `week08-lesson8-4-using-integrals.pptx` | `../lesson-8-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week08-lesson8-1.mp4`, and set `data-src="videos/week08-lesson8-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
