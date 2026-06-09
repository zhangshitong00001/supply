# =============================================================================
# Chuanliang Supply Chain System — Python Backend Makefile
# =============================================================================

SHELL := /bin/bash

# Colors
GREEN  := \033[0;32m
YELLOW := \033[1;33m
RED    := \033[0;31m
CYAN   := \033[0;36m
NC     := \033[0m

.PHONY: help install dev test lint clean migrate seed

help: ## Show this help
	@echo ""
	@echo "$(CYAN)Python Backend Commands:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-20s$(NC) %s\n", $$1, $$2}'
	@echo ""

install: ## Install Python dependencies
	@echo "$(YELLOW)Installing dependencies...$(NC)"
	pip install -r requirements.txt
	@echo "$(GREEN)✓ Dependencies installed$(NC)"

dev: ## Start development server with auto-reload
	@echo "$(YELLOW)Starting dev server on port 8080...$(NC)"
	uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload

run: ## Start production server
	@echo "$(YELLOW)Starting server on port 8080...$(NC)"
	uvicorn app.main:app --host 0.0.0.0 --port 8080 --workers 4

test: ## Run all tests
	@echo "$(YELLOW)Running tests...$(NC)"
	python -m pytest tests/ -v --asyncio-mode=auto

test-cov: ## Run tests with coverage
	@echo "$(YELLOW)Running tests with coverage...$(NC)"
	python -m pytest tests/ -v --asyncio-mode=auto --cov=app --cov-report=term-missing

lint: ## Run linters
	@echo "$(YELLOW)Running ruff...$(NC)"
	ruff check app/ tests/
	@echo "$(GREEN)✓ Lint complete$(NC)"

format: ## Format code
	@echo "$(YELLOW)Formatting code...$(NC)"
	ruff format app/ tests/
	@echo "$(GREEN)✓ Format complete$(NC)"

clean: ## Clean build artifacts
	@echo "$(YELLOW)Cleaning...$(NC)"
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .ruff_cache -exec rm -rf {} + 2>/dev/null || true
	rm -rf .coverage htmlcov/
	@echo "$(GREEN)✓ Clean complete$(NC)"

migrate: ## Run database migrations
	@echo "$(YELLOW)Running migrations...$(NC)"
	alembic upgrade head
	@echo "$(GREEN)✓ Migrations complete$(NC)"

migrate-create: ## Create a new migration (usage: make migrate-create MSG="add orders table")
	@echo "$(YELLOW)Creating migration: $(MSG)...$(NC)"
	alembic revision --autogenerate -m "$(MSG)"
	@echo "$(GREEN)✓ Migration created$(NC)"

rollback: ## Rollback last migration
	@echo "$(YELLOW)Rolling back...$(NC)"
	alembic downgrade -1
	@echo "$(GREEN)✓ Rollback complete$(NC)"

seed: ## Seed development data
	@echo "$(YELLOW)Seeding data...$(NC)"
	python scripts/seed_data.py
	@echo "$(GREEN)✓ Seed complete$(NC)"

shell: ## Open interactive Python shell with app context
	@echo "$(YELLOW)Opening shell...$(NC)"
	python -c "import IPython; IPython.embed()" 2>/dev/null || python

check: ## Run type checking
	@echo "$(YELLOW)Running mypy...$(NC)"
	mypy app/ --ignore-missing-imports
	@echo "$(GREEN)✓ Type check complete$(NC)"
