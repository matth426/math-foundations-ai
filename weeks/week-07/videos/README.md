# Week 7 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 7.1 Partial derivatives | `week07-lesson7-1-partial-derivatives.pptx` | `../lesson-7-1.html` |
| 7.2 The gradient | `week07-lesson7-2-the-gradient.pptx` | `../lesson-7-2.html` |
| 7.3 Maxima and minima | `week07-lesson7-3-maxima-and-minima.pptx` | `../lesson-7-3.html` |
| 7.4 Maxima and minima with two inputs | `week07-lesson7-4-maxima-and-minima-with-two-inputs.pptx` | `../lesson-7-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week07-lesson7-1.mp4`, and set `data-src="videos/week07-lesson7-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
