# Project configuration
PYTHON ?= python3
VENV_DIR ?= venv
VENV_PYTHON := $(VENV_DIR)/bin/python
INSTALL_STAMP := $(VENV_DIR)/.requirements-installed
MAIN_FILE := src/main.py
CACHE_ENV := MPLCONFIGDIR=$(VENV_DIR)/.matplotlib XDG_CACHE_HOME=$(VENV_DIR)/.cache

.PHONY: setup run clean help

setup: $(INSTALL_STAMP)
	@echo "Environment ready."

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV_DIR)

$(INSTALL_STAMP): $(VENV_PYTHON) requirements.txt
	$(VENV_PYTHON) -m pip install -r requirements.txt
	@touch $(INSTALL_STAMP)

run: setup
	@echo "Starting Space Mission Log..."
	$(CACHE_ENV) $(VENV_PYTHON) $(MAIN_FILE)

clean:
	@echo "Cleaning temporary files..."
	find src -type f -name "*.pyc" -delete
	find src -type d -name "__pycache__" -delete
	find src -type f -name "parser.out" -delete
	find src -type f -name "parsetab.py" -delete

help:
	@echo "Available commands:"
	@echo "  make setup  - Create the virtual environment and install dependencies"
	@echo "  make run    - Set up and start the application"
	@echo "  make clean  - Remove generated Python and PLY files"
	@echo "  make help   - Show this help"
