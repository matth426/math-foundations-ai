# Week 17 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 17.1 What if? One change at a time | `week17-lesson17-1-one-change-at-a-time.pptx` | `../lesson-17-1.html` |
| 17.2 Derivatives measure sensitivity | `week17-lesson17-2-derivatives-measure-sensitivity.pptx` | `../lesson-17-2.html` |
| 17.3 Many uncertain inputs | `week17-lesson17-3-many-uncertain-inputs.pptx` | `../lesson-17-3.html` |
| 17.4 Report and present your model | `week17-lesson17-4-report-and-presentation.pptx` | `../lesson-17-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week17-lesson17-1.mp4`, and set `data-src="videos/week17-lesson17-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
