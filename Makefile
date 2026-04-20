.PHONY: install test lint format clean help

help:
	@echo "Available commands:"
	@echo "  make install  : Install dependencies using Poetry"
	@echo "  make test     : Run tests with pytest"
	@echo "  make lint     : Check code quality with ruff and mypy"
	@echo "  make format   : Format code with ruff"
	@echo "  make clean    : Remove temporary files"

install:
	poetry install
	poetry run pre-commit install

test:
	poetry run pytest tests/

lint:
	poetry run ruff check .
	poetry run mypy src/

format:
	poetry run ruff format .

clean:
	rm -rf `find . -type d -name "__pycache__"`
	rm -rf .pytest_cache
	rm -rf .ruff_cache
	rm -rf .mypy_cache
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf dist/
	rm -rf build/
