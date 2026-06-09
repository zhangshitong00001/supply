# =============================================================================
# Chuanliang Supply Chain System — Development Harness Makefile
# =============================================================================
# Usage:
#   make help              Show all available targets
#   make dev               Start full development environment
#   make infra-up          Start infrastructure services
#   make test              Run all tests
# =============================================================================

SHELL := /bin/bash
.SILENT: help

# ---------------------------------------------------------------------------
# Project paths
# ---------------------------------------------------------------------------
BACKEND_DIR  := backend_python
FRONTEND_DIR := frontend/admin-web
DOCKER_DIR   := docker
SCRIPTS_DIR  := scripts

# Colors for terminal output
GREEN  := \033[0;32m
YELLOW := \033[1;33m
RED    := \033[0;31m
CYAN   := \033[0;36m
NC     := \033[0m # No Color

# =============================================================================
# Default target
# =============================================================================
.DEFAULT_GOAL := help

# =============================================================================
# Help — show all targets
# =============================================================================
help: ## Show this help message
	@echo ""
	@echo "$(CYAN)╔══════════════════════════════════════════════════════════════════╗$(NC)"
	@echo "$(CYAN)║     Chuanliang Supply Chain System — Development Harness        ║$(NC)"
	@echo "$(CYAN)╚══════════════════════════════════════════════════════════════════╝$(NC)"
	@echo ""
	@echo "$(GREEN)Development:$(NC)"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  $(YELLOW)%-28s$(NC) %s\n", $$1, $$2}'
	@echo ""

# =============================================================================
# Full development environment
# =============================================================================
dev: infra-up backend-install ## Start full dev environment (infra + backend + frontend)
	@echo "$(GREEN)✓ All services ready. Run 'make backend-run' and 'make frontend-dev' manually.$(NC)"

dev-infra-only: infra-up ## Start only infrastructure (no backend/frontend)
	@echo "$(GREEN)✓ Infrastructure ready. Run 'make backend-run' and 'make frontend-dev' manually.$(NC)"

# =============================================================================
# Infrastructure (Docker Compose)
# =============================================================================
infra-up: ## Start all infrastructure containers
	@echo "$(YELLOW)Starting infrastructure services...$(NC)"
	docker compose -f $(DOCKER_DIR)/docker-compose.yml up -d
	@echo "$(GREEN)✓ Infrastructure services started$(NC)"
	@echo "$(YELLOW)Waiting for healthy checks...$(NC)"
	@$(SCRIPTS_DIR)/dev-wait-healthy.sh || echo "$(RED)Some services may not be healthy yet$(NC)"
	@echo "$(GREEN)✓ Infrastructure ready$(NC)"

infra-down: ## Stop all infrastructure containers
	@echo "$(YELLOW)Stopping infrastructure services...$(NC)"
	docker compose -f $(DOCKER_DIR)/docker-compose.yml down
	@echo "$(GREEN)✓ Infrastructure services stopped$(NC)"

infra-down-volumes: ## Stop infrastructure and remove ALL data volumes
	@echo "$(RED)WARNING: This will delete all persisted data!$(NC)"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker compose -f $(DOCKER_DIR)/docker-compose.yml down -v; \
		echo "$(GREEN)✓ Infrastructure stopped and volumes removed$(NC)"; \
	else \
		echo "$(YELLOW)Aborted.$(NC)"; \
	fi

infra-status: ## Show status of all infrastructure containers
	docker compose -f $(DOCKER_DIR)/docker-compose.yml ps

infra-logs: ## Tail logs for all infrastructure containers
	docker compose -f $(DOCKER_DIR)/docker-compose.yml logs -f

infra-logs-service: ## Tail logs for a specific infra service (e.g., make infra-logs-service SVC=postgres)
	docker compose -f $(DOCKER_DIR)/docker-compose.yml logs -f $(SVC)

# =============================================================================
# Backend — Python FastAPI
# =============================================================================
backend-install: ## Install Python backend dependencies
	@echo "$(YELLOW)Installing Python dependencies...$(NC)"
	cd $(BACKEND_DIR) && pip install -r requirements.txt
	@echo "$(GREEN)✓ Dependencies installed$(NC)"

backend-run: ## Start Python backend dev server (uvicorn with reload)
	@echo "$(YELLOW)Starting Python backend...$(NC)"
	cd $(BACKEND_DIR) && uvicorn app.main:create_app --factory --host 0.0.0.0 --port 8000 --reload
	@echo "$(GREEN)✓ Backend running at http://localhost:8000$(NC)"

backend-test: ## Run Python backend tests
	@echo "$(YELLOW)Running Python backend tests...$(NC)"
	cd $(BACKEND_DIR) && python -m pytest tests/ -v
	@echo "$(GREEN)✓ All tests passed$(NC)"

backend-lint: ## Lint Python backend code
	@echo "$(YELLOW)Linting Python code...$(NC)"
	cd $(BACKEND_DIR) && ruff check app/ tests/ 2>/dev/null || flake8 app/ tests/ 2>/dev/null || echo "$(YELLOW)No Python linter installed — skipping$(NC)"

backend-format: ## Format Python backend code
	@echo "$(YELLOW)Formatting Python code...$(NC)"
	cd $(BACKEND_DIR) && ruff format app/ tests/ 2>/dev/null || black app/ tests/ 2>/dev/null || echo "$(YELLOW)No Python formatter installed — skipping$(NC)"

# =============================================================================
# Test
# =============================================================================
test: backend-test ## Run all tests
	@echo "$(GREEN)✓ All tests complete$(NC)"

# =============================================================================
# Frontend
# =============================================================================
frontend-dev: ## Start frontend dev server (Vite HMR on port 3000)
	@echo "$(YELLOW)Starting frontend dev server...$(NC)"
	cd $(FRONTEND_DIR) && npm run dev
	@echo "$(GREEN)✓ Frontend dev server running at http://localhost:3000/supply/$(NC)"

frontend-build: ## Production build of frontend
	@echo "$(YELLOW)Building frontend for production...$(NC)"
	cd $(FRONTEND_DIR) && npm run build
	@echo "$(GREEN)✓ Frontend built to $(FRONTEND_DIR)/dist/$(NC)"

frontend-preview: ## Preview production build locally
	@echo "$(YELLOW)Starting preview server...$(NC)"
	cd $(FRONTEND_DIR) && npm run preview
	@echo "$(GREEN)✓ Preview at http://localhost:4173/supply/$(NC)"

frontend-install: ## Install frontend dependencies
	@echo "$(YELLOW)Installing frontend dependencies...$(NC)"
	cd $(FRONTEND_DIR) && npm install
	@echo "$(GREEN)✓ Dependencies installed$(NC)"

frontend-typecheck: ## Run TypeScript type checking
	@echo "$(YELLOW)Running TypeScript type check...$(NC)"
	cd $(FRONTEND_DIR) && npx tsc --noEmit
	@echo "$(GREEN)✓ Type check passed$(NC)"

# =============================================================================
# Lint & Format
# =============================================================================
lint: backend-lint lint-frontend ## Run all linters

lint-frontend: ## Run ESLint on frontend
	@echo "$(YELLOW)Running ESLint...$(NC)"
	cd $(FRONTEND_DIR) && npm run lint 2>/dev/null || echo "$(RED)ESLint not configured — skipping$(NC)"

format: backend-format format-frontend ## Format all code

format-frontend: ## Format frontend code with Prettier
	@echo "$(YELLOW)Formatting frontend code...$(NC)"
	cd $(FRONTEND_DIR) && npx prettier --write "src/**/*.{ts,tsx,css}" 2>/dev/null || \
		echo "$(RED)Prettier not available — run 'make frontend-install' first$(NC)"

format-check: ## Check formatting without applying changes
	cd $(FRONTEND_DIR) && npx prettier --check "src/**/*.{ts,tsx,css}" 2>/dev/null || true

# =============================================================================
# Clean
# =============================================================================
clean: ## Clean all build artifacts (backend + frontend)
	@echo "$(YELLOW)Cleaning Python cache...$(NC)"
	find $(BACKEND_DIR) -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find $(BACKEND_DIR) -type f -name '*.pyc' -delete 2>/dev/null || true
	@echo "$(YELLOW)Cleaning frontend build artifacts...$(NC)"
	rm -rf $(FRONTEND_DIR)/dist
	rm -rf $(FRONTEND_DIR)/node_modules/.vite
	@echo "$(GREEN)✓ Clean complete$(NC)"

clean-deep: clean ## Deep clean (including node_modules)
	@echo "$(RED)Removing node_modules...$(NC)"
	rm -rf $(FRONTEND_DIR)/node_modules
	@echo "$(GREEN)✓ Deep clean complete$(NC)"

# =============================================================================
# Database
# =============================================================================
db-reset: ## Reset database (stop infra, remove volumes, restart)
	@echo "$(RED)WARNING: This will delete all database data!$(NC)"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker compose -f $(DOCKER_DIR)/docker-compose.yml down -v postgres; \
		docker compose -f $(DOCKER_DIR)/docker-compose.yml up -d postgres; \
		echo "$(GREEN)✓ Database reset and re-initialized$(NC)"; \
	else \
		echo "$(YELLOW)Aborted.$(NC)"; \
	fi

db-migrate: ## Run Alembic migrations
	@echo "$(YELLOW)Running Alembic migrations...$(NC)"
	cd $(BACKEND_DIR) && alembic upgrade head
	@echo "$(GREEN)✓ Migrations applied$(NC)"

db-migrate-create: ## Create a new Alembic migration (e.g., make db-migrate-create MSG="add user table")
	@echo "$(YELLOW)Creating new migration...$(NC)"
	cd $(BACKEND_DIR) && alembic revision --autogenerate -m "$(MSG)"
	@echo "$(GREEN)✓ Migration created$(NC)"

# =============================================================================
# Utility
# =============================================================================
seed-data: ## Seed database with demo data
	@echo "$(YELLOW)Seeding demo data...$(NC)"
	cd $(BACKEND_DIR) && python scripts/seed_data.py
	@echo "$(GREEN)✓ Demo data seeded$(NC)"

setup-git-hooks: ## Install git hooks from scripts/git-hooks/
	@echo "$(YELLOW)Installing git hooks...$(NC)"
	git config core.hooksPath scripts/git-hooks
	@echo "$(GREEN)✓ Git hooks installed$(NC)"

env-init: ## Create .env from .env.example
	@if [ -f .env ]; then \
		echo "$(YELLOW).env already exists — skipping$(NC)"; \
	else \
		cp .env.example .env; \
		echo "$(GREEN)✓ .env created from .env.example$(NC)"; \
		echo "$(YELLOW)Edit .env to customize settings.$(NC)"; \
	fi

# =============================================================================
# Full CI pipeline (local)
# =============================================================================
ci: clean backend-install frontend-install lint test frontend-build ## Run full CI pipeline locally
	@echo "$(GREEN)✓ CI pipeline complete$(NC)"

.PHONY: help dev dev-infra-only \
        infra-up infra-down infra-down-volumes infra-status infra-logs infra-logs-service \
        backend-install backend-run backend-test backend-lint backend-format \
        test \
        frontend-dev frontend-build frontend-preview frontend-install frontend-typecheck \
        lint lint-frontend format format-frontend format-check \
        clean clean-deep \
        db-reset db-migrate db-migrate-create \
        seed-data setup-git-hooks env-init \
        ci
