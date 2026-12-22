# Week 14 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 14.1 Floating-point numbers | `week14-lesson14-1-floating-point-numbers.pptx` | `../lesson-14-1.html` |
| 14.2 Round-off and truncation errors | `week14-lesson14-2-round-off-and-truncation.pptx` | `../lesson-14-2.html` |
| 14.3 The bisection method | `week14-lesson14-3-bisection-method.pptx` | `../lesson-14-3.html` |
| 14.4 The Newton–Raphson method | `week14-lesson14-4-newton-raphson-method.pptx` | `../lesson-14-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week14-lesson14-1.mp4`, and set `data-src="videos/week14-lesson14-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
