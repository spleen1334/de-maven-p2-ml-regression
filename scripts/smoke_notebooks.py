"""Run selected solved projects; save execution copies and a JSON report."""

import argparse
import hashlib
import json
from pathlib import Path
import sys
import time

from ipykernel.kernelspec import get_kernel_dict
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpec, KernelSpecManager
from nbclient import NotebookClient
import nbformat


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "artifacts" / "smoke"
SELECTED = (
    Path("notebooks/projects/07_regression_modelling_project_solutions.ipynb"),
    Path("notebooks/projects/09_regularized_regression_project_solution.ipynb"),
    Path("notebooks/projects/11_time_series_project_solutions.ipynb"),
)


class EnvironmentKernelSpecs(KernelSpecManager):
    def get_kernel_spec(self, kernel_name):
        # Do not let a system or user python3 kernelspec shadow this environment.
        if kernel_name == "python3":
            return KernelSpec(**get_kernel_dict())
        return super().get_kernel_spec(kernel_name)


def run_notebook(path):
    result = {"source": path.relative_to(ROOT).as_posix(), "status": "failed"}
    started = time.monotonic()
    original = None
    notebook = None
    try:
        original = path.read_bytes()
        result["source_sha256"] = hashlib.sha256(original).hexdigest()
        notebook = nbformat.reads(original.decode("utf-8"), as_version=4)
        # Remove saved outputs so failures cannot masquerade as newly executed cells.
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.outputs = []
                cell.execution_count = None
        kernel = KernelManager(kernel_name="python3",
                               kernel_spec_manager=EnvironmentKernelSpecs())
        NotebookClient(notebook, km=kernel, timeout=300, allow_errors=False,
                       resources={"metadata": {"path": str(path.parent)}}).execute(cleanup_kc=True)
        result["status"] = "passed"
    except Exception as exc:
        result.update(error_type=type(exc).__name__, error=str(exc))

    if notebook is not None:
        destination = OUTPUT / path.name
        nbformat.write(notebook, destination)
        result["output"] = destination.relative_to(ROOT).as_posix()
    result["source_unchanged"] = (
        original is not None and path.is_file() and original == path.read_bytes()
    )
    if original is not None and not result["source_unchanged"]:
        result.update(status="failed", source_error="Notebook source changed during execution.")
    result["seconds"] = round(time.monotonic() - started, 3)
    print(f"{result['status'].upper()}: {result['source']} ({result['seconds']}s)", flush=True)
    if result["status"] == "failed":
        print(result.get("error", result.get("source_error")), file=sys.stderr)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebooks", nargs="*", type=Path,
                        help="override defaults with repo-relative notebook paths")
    args = parser.parse_args()
    paths = [(ROOT / path).resolve() for path in (args.notebooks or SELECTED)]
    if any(not path.is_relative_to(ROOT) or path.is_relative_to(ROOT / "artifacts")
           or path.suffix != ".ipynb" for path in paths):
        parser.error("expected .ipynb sources inside the repository and outside artifacts")
    if len({path.name.casefold() for path in paths}) != len(paths):
        parser.error("selected notebooks must have distinct filenames")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    report = {"python": sys.version, "executable": sys.executable, "kernel": "python3",
              "notebooks": [run_notebook(path) for path in paths]}
    report["passed"] = all(item["status"] == "passed" for item in report["notebooks"])
    report_path = OUTPUT / "report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Smoke report: {report_path.relative_to(ROOT)}")
    return not report["passed"]


if __name__ == "__main__":
    raise SystemExit(main())
