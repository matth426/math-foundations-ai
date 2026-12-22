# Week 6 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 6.1 Limits | `week06-lesson6-1-limits.pptx` | `../lesson-6-1.html` |
| 6.2 The derivative as a rate of change | `week06-lesson6-2-the-derivative.pptx` | `../lesson-6-2.html` |
| 6.3 Differentiation rules | `week06-lesson6-3-differentiation-rules.pptx` | `../lesson-6-3.html` |
| 6.4 The chain rule | `week06-lesson6-4-the-chain-rule.pptx` | `../lesson-6-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week06-lesson6-1.mp4`, and set `data-src="videos/week06-lesson6-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
