# Slide builder

Builds the lesson decks as Beamer-style PowerPoint files in the course palette:
maroon headline bar with a gold rule, a three-part footline (course, lesson, page number),
triangle bullets, beamer blocks (block, alert, example) and an outline slide.
Equations are native PowerPoint equations, so fractions stay editable.

```
pip install python-pptx lxml      # and install pandoc (converts LaTeX to PowerPoint equations)
python tools/slides/build_week01.py
```

- `beamer_theme.py`: the reusable theme (`Deck`, frame elements, LaTeX to PowerPoint equations).
- `build_week01.py`: Week 1 content and speaker notes. Copy it for each new week.

Fonts: headings use **Newsreader** and body text **Source Serif 4** (free from Google Fonts).
Install both before opening the decks, or PowerPoint will substitute another font. Equations use Cambria Math.
