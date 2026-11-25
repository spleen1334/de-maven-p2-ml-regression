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

## Keep explanations and practice connected

- Put standalone explanations and slide figures in [`docs/lectures/`](docs/lectures/README.md).
  Link to the material from the relevant notebook cell rather than duplicating
  it. Keep prose-only notebook edits out of executable cells and saved outputs.
- When adding a slide crop, include alt text and attribute the course and PDF
  page. Register the crop with [`scripts/build_illustrated_lectures.py`](scripts/build_illustrated_lectures.py)
  so it can be regenerated. Notes should display without the local course PDF;
  keep the source PDF and generated `artifacts/` out of Git.

## Verify what changed

- Run `make check` for notebook or course-link changes; it validates notebooks
  without executing cells. If executable cells change, also run the affected
  notebook or relevant cells. For slide crops, regenerate and visually inspect
  them, following the [lecture figure instructions](docs/lectures/README.md#regenerating-the-figures-optional).
