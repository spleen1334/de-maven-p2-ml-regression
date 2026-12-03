.DEFAULT_GOAL := help
PYTHON := .venv/bin/python

.PHONY: help setup notebook check smoke
help:
	@printf '%s\n' 'make setup    Create Python 3.11 environment with uv' 'make notebook Launch JupyterLab' 'make check    Validate notebooks and local links without executing cells' 'make smoke    Execute all three solved projects into artifacts/smoke'

setup:
	uv venv --python 3.11 --allow-existing .venv
	uv pip install --python $(PYTHON) -r requirements.txt

notebook:
	$(PYTHON) -m jupyterlab --LabApp.app_settings_dir="$(CURDIR)/config/jupyterlab"

check:
	$(PYTHON) -m unittest discover -s scripts -v
	$(PYTHON) scripts/check_notebooks.py

smoke:
	$(PYTHON) scripts/smoke_notebooks.py
