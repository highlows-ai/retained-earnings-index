PYTHON=python
PIP=pip

.PHONY: setup test lint run clean

setup:
	$(PIP) install --upgrade pip
	$(PIP) install pytest black pylint

test:
	$(PYTHON) -m pytest -q

lint:
	black --check .
	pylint src/rei

run:
	$(PYTHON) src/main.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
