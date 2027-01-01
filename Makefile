IMAGE_NAME ?= my-python-app
IMAGE_TAG  ?= latest
DOCKER     ?= docker

.PHONY: help install test lint build run ci-test push

help:
	@echo "Available Makefile targets:"
	@echo "  make install   - Install local dependencies (pytest, etc.)"
	@echo "  make test      - Run local unit tests using pytest"
	@echo "  make lint      - Run code linter (flake8/ruff if configured)"
	@echo "  make build     - Build the Docker image (IMAGE_NAME=$(IMAGE_NAME), IMAGE_TAG=$(IMAGE_TAG))"
	@echo "  make run       - Run tests inside a temporary Docker container"
	@echo "  make ci-test   - Run CI test workflow locally"
	@echo "  make push      - Push Docker image to registry (IMAGE_NAME=$(IMAGE_NAME), IMAGE_TAG=$(IMAGE_TAG))"

install:
	@echo "Installing dependencies..."
	pip install --upgrade pip
	if [ -f requirements.txt ]; then pip install -r requirements.txt; fi
	pip install pytest

test:
	@echo "Running local tests..."
	pytest

lint:
	@echo "Running linters..."
	@if command -v ruff > /dev/null; then ruff check .; \
	elif command -v flake8 > /dev/null; then flake8 .; \
	else echo "No linter (ruff/flake8) found. Skipping linting step."; fi

build:
	@echo "Building Docker image: $(IMAGE_NAME):$(IMAGE_TAG)..."
	$(DOCKER) build -t $(IMAGE_NAME):$(IMAGE_TAG) .

run: build
	@echo "Running containerized tests..."
	$(DOCKER) run --rm $(IMAGE_NAME):$(IMAGE_TAG)

ci-test: install lint test
	@echo "CI test suite installed and verified."

push:
	@echo "Pushing Docker image $(IMAGE_NAME):$(IMAGE_TAG)..."
	$(DOCKER) push $(IMAGE_NAME):$(IMAGE_TAG)
