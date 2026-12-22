# Week 16 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 16.1 The modeling cycle | `week16-lesson16-1-the-modeling-cycle.pptx` | `../lesson-16-1.html` |
| 16.2 From words to a formulation | `week16-lesson16-2-from-words-to-a-formulation.pptx` | `../lesson-16-2.html` |
| 16.3 Difference equations | `week16-lesson16-3-difference-equations.pptx` | `../lesson-16-3.html` |
| 16.4 Markov chains | `week16-lesson16-4-markov-chains.pptx` | `../lesson-16-4.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week16-lesson16-1.mp4`, and set `data-src="videos/week16-lesson16-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
