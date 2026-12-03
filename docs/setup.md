# Setup and execution

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and make
sure `make` is available. From the course root, run:

```sh
make setup
make notebook
```

`make setup` creates a local Python 3.11 environment in `.venv/`. Use that
environment's Python kernel. Notebook data paths are relative to the
notebook's containing folder, not the repository root.

`make notebook` enables suggestions as you type using the project's
[JupyterLab defaults](../config/jupyterlab/overrides.json). **Tab** still requests
suggestions on demand. If you previously set a conflicting value in JupyterLab's
Settings Editor, your personal setting takes precedence.

`make setup` also installs [JupyterLab LSP](https://jupyterlab-lsp.readthedocs.io/en/latest/)
and Python LSP Server in `.venv` for hover help, go-to-definition, and basic
diagnostics. If JupyterLab is already running, save your work and stop the old
server before relaunching with `make notebook`.

| Command | What it does |
| --- | --- |
| `make check` | Validates notebook structure and local file references without running lesson cells. |
| `make smoke` | Runs all three solved projects against bundled data and saves results under `artifacts/smoke/`. |

The dependency versions preserve legacy lesson APIs, such as
scikit-learn’s `mean_squared_error(..., squared=False)`. Keep the course
environment separate from other projects.

Exercises can contain deliberately incomplete cells. For demos, restart the
kernel and run all cells from the top to recreate the saved results.
