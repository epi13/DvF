.PHONY: setup format lint typecheck test validate docs all

setup:
	python -m pip install -e '.[dev]'

format:
	python -m ruff format .
	python -m ruff check --fix .

lint:
	python -m ruff check .
	python -m ruff format --check .

typecheck:
	python -m mypy

test:
	python -m pytest

validate:
	python -m dvf validate --strict

docs:
	python -m mkdocs build --strict

all: lint typecheck test validate docs
