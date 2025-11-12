.PHONY: dev run test

VENV?=.venv
PY?=$(VENV)/bin/python
PIP?=$(VENV)/bin/pip

dev:
	python3 -m venv $(VENV)
	$(PIP) install -U pip
	$(PIP) install -e .[dev]

run:
	uvicorn support_rag.api.server:app --host 0.0.0.0 --port 8000 --reload

test:
	pytest -q

