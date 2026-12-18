# Paper files

`bounded_autonomy.pdf` is the authoritative paper version in this repository. It is the verified 11-page Chromium print of the self-contained HTML. Other browsers or editors may repaginate the manuscript.

To replace the paper sources, place the author's final HTML at `paper/bounded_autonomy.html` and the authoritative PDF at `paper/bounded_autonomy.pdf`. The included HTML embeds its styles and figure images, so it can be opened or printed without a network connection. The PDF supplied here is the existing final paper; no placeholder PDF is used.

## Regenerate figures

From the repository root, run:

```bash
python code/generate_figures.py
```

The script writes three 300-dpi PNGs to `paper/figures/figure1.png`, `paper/figures/figure2.png`, and `paper/figures/figure3.png`. The released HTML embeds its figure images as data, so update those embedded images if you revise the generated PNGs and want the PDF to use them.

## Build the PDF from HTML

Chrome or Chromium headless:

```bash
google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=paper/bounded_autonomy.pdf file://$PWD/paper/bounded_autonomy.html
```

WeasyPrint:

```bash
weasyprint paper/bounded_autonomy.html paper/bounded_autonomy.pdf
```

After changing the HTML, recount the output PDF and update the Comments page count in the HTML before release. Use the PDF for exact pagination; the HTML is the editable, self-contained source.
