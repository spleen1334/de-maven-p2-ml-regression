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

| Command | What it does |
| --- | --- |
| `make check` | Validates notebook structure and local file references without running lesson cells. |
| `make smoke` | Runs the solved regression and time-series projects against bundled data and saves results under `artifacts/smoke/`. |

The dependency versions preserve legacy lesson APIs, such as
scikit-learn’s `mean_squared_error(..., squared=False)`. Keep the course
environment separate from other projects.

Exercises can contain deliberately incomplete cells. The original time-series
demo also contains a saved `KeyError` in the weather split example; consult
the [time-series solution](../notebooks/exercises/solutions/10_time_series_solutions.ipynb)
for a separate worked example.
