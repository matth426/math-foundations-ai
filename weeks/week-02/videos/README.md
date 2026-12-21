# Week 2 lesson videos

Each lesson page opens its discussion with the video, shown as a placeholder until the recording is added. Record each video from the matching deck in `../slides/` (the speaker notes are the script, with timestamps).

| Lesson | Slides | Page to edit |
|---|---|---|
| 2.1 Sets and subsets | `week02-lesson2-1-sets-and-subsets.pptx` | `../lesson-2-1.html` |
| 2.2 Set operations and Venn diagrams | `week02-lesson2-2-set-operations-and-venn-diagrams.pptx` | `../lesson-2-2.html` |
| 2.3 Propositions, connectives and truth tables | `week02-lesson2-3-logic-and-truth-tables.pptx` | `../lesson-2-3.html` |

## Adding a video

In the lesson page, find the `<div class="video" ...>` at the top of the Discussion step and fill in **one** attribute:

- **YouTube (recommended):** `data-youtube="VIDEO_ID"`, the part after `watch?v=` in the video link. Captions from YouTube show automatically.
- **Video file in this repository:** put the file in this folder, for example `week02-lesson2-1.mp4`, and set `data-src="videos/week02-lesson2-1.mp4"`. Keep files small; GitHub rejects files over 100 MB.

For OpenLearning, upload or embed the same video on the lesson page above the discussion text.
