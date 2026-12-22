# Slide builder

Builds the lesson decks as Beamer-style PowerPoint files in the course palette:
maroon headline bar with a gold rule, a three-part footline (course, lesson, page number),
triangle bullets, beamer blocks (block, alert, example) and an outline slide.
Equations are native PowerPoint equations, so fractions stay editable.

```
pip install python-pptx lxml      # and install pandoc (converts LaTeX to PowerPoint equations)
python tools/slides/build_week01.py
python tools/slides/build_week02.py
python tools/slides/build_week03.py
python tools/slides/build_week04.py
python tools/slides/build_week05.py
python tools/slides/build_week06.py
python tools/slides/build_week07.py
python tools/slides/build_week08.py
python tools/slides/build_week10.py
python tools/slides/build_week11.py
python tools/slides/build_week12.py
python tools/slides/build_week13.py
python tools/slides/build_week14.py
python tools/slides/build_week15.py
python tools/slides/build_week16.py
python tools/slides/build_week17.py
```

Viewers other than PowerPoint cannot always show PowerPoint equations. For them, each equation also
carries a typeset picture. To include the pictures, have Node with Playwright, unpack the `katex` npm
package, and set `KATEX_DIR` to its folder before you build. Without it, those viewers show plain text.

- `render_equations.js`: draws the equation pictures.
- `beamer_theme.py`: the reusable theme (`Deck`, frame elements, LaTeX to PowerPoint equations).
- `build_week01.py`, `build_week02.py`, `build_week03.py`, `build_week04.py`, `build_week05.py`, `build_week06.py`, `build_week07.py`, `build_week08.py`, `build_week10.py`, `build_week11.py`, `build_week12.py`, `build_week13.py`, `build_week14.py`, `build_week15.py`, `build_week16.py`, `build_week17.py`: each week's content and speaker notes. Copy one for each new week.
- Frame elements include bullets, text, equations, blocks, code, tables, columns, flow boxes and `venn` (a two-set Venn diagram drawn with native, editable shapes, with any region shaded), `plot` (function graphs, vectors and shaded shapes on axes) and `numline` (solution sets on a number line), all drawn with native, editable shapes.

Fonts: headings use **Newsreader** and body text **Source Serif 4** (free from Google Fonts).
Install both before opening the decks, or PowerPoint will substitute another font. Equations use Cambria Math.
