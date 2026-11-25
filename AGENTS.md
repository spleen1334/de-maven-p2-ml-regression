# Project guidance

## Match course material before claiming coverage

- Use the [README learning map](README.md#learning-map) to find active notebooks
  and the [video appendix](docs/video-appendix.md) for Udemy titles and order.
  Keep the video list in the appendix, not in the lecture notes.
- Udemy section numbers, the repo study sequence, notebook filename prefixes,
  and PDF page numbers are different identifiers. Match lesson titles and slide
  headings, then inspect notebook cells. Say what is covered, what uses a
  different example, and what is missing; don't imply an official one-to-one
  mapping. Cite the exact PDF pages and notebook section when available.

## Follow the course PDF first

- Use the PDF as the primary teaching source. Follow its slide order, worked
  examples, and step-by-step lists. Reuse useful slide graphs and diagrams;
  reproduce or lightly edit the slide text in Markdown rather than rewriting
  explanations from scratch. Keep it short and understandable without opening
  the PDF.
- Don't add explanations or examples beyond the PDF without Oracle's approval.
  If Oracle is unavailable, keep the edit to the course material. Correct clear
  errors without carrying them into the notebook. Keep page numbers in brief
  figure credits and the learning map rather than repeating them in the prose.

## Keep explanations and practice connected

- Make active demos and projects the main learning path. Put the explanation and
  any figure needed to follow an example in a Markdown cell immediately before
  the relevant code or exercise. Use relative image links to reuse the PNGs in
  [`docs/lectures/figures/`](docs/lectures/README.md#regenerating-the-figures-optional);
  do not paste image data into the notebook. Keep assignment blanks and
  project prompts free of solution details.
- Reserve separate lectures for optional foundations or deeper explanations.
  A reader should not need to open a lecture or the original PDF to follow an
  active notebook. Keep prose-only edits out of code cells and saved outputs.
- When adding a slide crop, include alt text and attribute the course and PDF
  page. Register the crop with [`scripts/build_illustrated_lectures.py`](scripts/build_illustrated_lectures.py)
  so it can be regenerated. Notes should display without the local course PDF;
  keep the source PDF and generated `artifacts/` out of Git.

## Verify what changed

- Run `make check` for notebook or course-link changes; it validates notebooks
  without executing cells. If executable cells change, also run the affected
  notebook or relevant cells. For slide crops, regenerate and visually inspect
  them, following the [lecture figure instructions](docs/lectures/README.md#regenerating-the-figures-optional).
