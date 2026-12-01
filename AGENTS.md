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

- Use the PDF as the primary teaching source. Follow its lesson order where
  the notebook's run order permits, and use its worked examples and step-by-step
  lists. Include each useful slide graph or diagram where it teaches a distinct
  point, including before/after views when comparing them is the lesson. Reproduce
  or lightly edit the slide text in Markdown. Keep it short and understandable
  without opening the PDF.
- Briefly explain existing code or saved results when needed to follow the
  notebook; this does not require Oracle's approval. Distinguish slide examples
  from what the notebook actually runs. New teaching material beyond the PDF
  requires Oracle's approval. If Oracle is unavailable, don't add it. Correct
  clear errors rather than carrying them into the notebook. Keep page numbers
  in brief figure credits and the learning map rather than repeating them in
  the prose.

## Keep explanations and practice connected

- Use the [Section 5 regression demo](notebooks/demos/02_Regression_Demos.ipynb)
  as the structure reference for other demos: open with the learning goal and
  pair short explanations and course visuals with the cells that apply them.
  Use the
  [insurance case study](notebooks/demos/02_Simple_Regression_Case_Study.ipynb)
  as a reference for applied walkthroughs: state the case and objectives,
  explore the data, fit and interpret the model, then make predictions and
  examine what the model misses. Adapt the structure to the lesson rather than
  copying headings or adding steps the lesson doesn't need.
- Make active demos and projects the main learning path. Put the explanation and
  any figure needed to follow an example in a Markdown cell immediately before
  the relevant code or exercise. Use relative image links to reuse the PNGs in
  [`docs/lectures/figures/`](docs/lectures/README.md#regenerating-the-figures-optional);
  do not paste image data into the notebook. Keep assignment blanks and
  project prompts free of solution details.
- Reserve separate lectures for optional foundations or deeper explanations.
  A reader should not need to open a lecture or the original PDF to follow an
  active notebook. In prose-only edits, preserve executable cells and their
  order. Explain meaningful differences without changing what data is used for
  fitting, tuning, refitting, or final scoring.
- When adding a slide crop, include alt text and attribute the course and PDF
  page. Register the crop with [`scripts/build_illustrated_lectures.py`](scripts/build_illustrated_lectures.py)
  so it can be regenerated. Notes should display without the local course PDF;
  keep the source PDF and generated `artifacts/` out of Git.

## Verify what changed

- Before finishing any change to an active notebook, execute its runnable
  cells in order from a fresh kernel and save the executed `.ipynb` back to the
  repo, including execution counts and any generated outputs. A run saved
  only to a temporary file does not count. Check that no runnable cell was
  skipped. Keep intentional learner blanks and placeholders intact; do not
  fill or execute them just to satisfy this rule. Report any other cell that
  could not be run and why.
- Run `make check` for notebook or course-link changes; it validates notebooks
  without executing cells. For slide crops, regenerate and visually inspect
  them, following the [lecture figure instructions](docs/lectures/README.md#regenerating-the-figures-optional).
