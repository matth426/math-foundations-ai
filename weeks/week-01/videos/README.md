# Week 1 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 1.1 Welcome and how this course works | `week01-lesson1-1-how-this-course-works.pptx` | `../lesson-1-1.html` |
| 1.2 Why mathematics matters in AI | `week01-lesson1-2-why-math-matters-in-ai.pptx` | `../lesson-1-2.html` |
| 1.3 Your first Python calculations | `week01-lesson1-3-first-python-calculations.pptx` | `../lesson-1-3.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week01-lesson1-1.mp4`, and set `data-src="videos/week01-lesson1-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
