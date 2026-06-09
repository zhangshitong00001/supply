#!/usr/bin/env bash
# =============================================================================
# Chuanliang Supply Chain System — Development Environment Launcher
# =============================================================================
# Starts the full development stack: infrastructure, backend, and frontend.
# This is the primary "one command to rule them all" for developers.
#
# Usage:
#   ./scripts/dev.sh              Start everything
#   ./scripts/dev.sh --frontend-only  Start only infrastructure + frontend
#   ./scripts/dev.sh --backend-only   Start only infrastructure + backend
#   ./scripts/dev.sh --stop           Stop everything
# =============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║   Chuanliang Supply Chain — Development Environment          ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

case "${1:-start}" in
  --stop|stop)
    echo -e "${YELLOW}Stopping frontend dev server...${NC}"
    pkill -f "vite" 2>/dev/null || true

    echo -e "${YELLOW}Stopping backend services...${NC}"
    "$SCRIPT_DIR/dev-backend.sh" stop-all

    echo -e "${YELLOW}Stopping infrastructure...${NC}"
    docker compose -f "$PROJECT_DIR/docker/docker-compose.yml" down

    echo ""
    echo -e "${GREEN}✓ Development environment stopped.${NC}"
    ;;

  --frontend-only|frontend)
    echo -e "${YELLOW}Starting infrastructure...${NC}"
    docker compose -f "$PROJECT_DIR/docker/docker-compose.yml" up -d
    "$SCRIPT_DIR/dev-wait-healthy.sh" || true

    echo -e "${YELLOW}Starting frontend dev server...${NC}"
    echo ""
    echo -e "${GREEN}  Frontend:  http://localhost:3000/supply/${NC}"
    echo -e "${GREEN}  API Docs:  http://localhost:8080/swagger-ui.html${NC}"
    echo ""
    cd "$PROJECT_DIR/frontend/admin-web" && npm run dev
    ;;

  --backend-only|backend)
    echo -e "${YELLOW}Starting infrastructure...${NC}"
    docker compose -f "$PROJECT_DIR/docker/docker-compose.yml" up -d
    "$SCRIPT_DIR/dev-wait-healthy.sh" || true

    echo -e "${YELLOW}Building backend...${NC}"
    mvn -f "$PROJECT_DIR/backend/pom.xml" clean package -DskipTests -q

    echo -e "${YELLOW}Starting backend services...${NC}"
    "$SCRIPT_DIR/dev-backend.sh" start-all

    echo ""
    echo -e "${GREEN}✓ Backend services running:${NC}"
    "$SCRIPT_DIR/dev-backend.sh" status
    ;;

  start|*)
    echo -e "${YELLOW}[1/3] Starting infrastructure...${NC}"
    docker compose -f "$PROJECT_DIR/docker/docker-compose.yml" up -d
    "$SCRIPT_DIR/dev-wait-healthy.sh" || echo -e "${YELLOW}(continuing anyway)${NC}"

    echo ""
    echo -e "${YELLOW}[2/3] Building and starting backend...${NC}"
    mvn -f "$PROJECT_DIR/backend/pom.xml" clean package -DskipTests -q
    "$SCRIPT_DIR/dev-backend.sh" start-all

    echo ""
    echo -e "${YELLOW}[3/3] Starting frontend dev server...${NC}"
    echo ""
    echo -e "${GREEN}╔══════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║  Frontend:  http://localhost:3000/supply/                    ║${NC}"
    echo -e "${GREEN}║  Gateway:   http://localhost:8080                            ║${NC}"
    echo -e "${GREEN}║  Nacos:     http://localhost:8848/nacos                      ║${NC}"
    echo -e "${GREEN}║  RabbitMQ:  http://localhost:15672                           ║${NC}"
    echo -e "${GREEN}║  MinIO:     http://localhost:9001                            ║${NC}"
    echo -e "${GREEN}╚══════════════════════════════════════════════════════════════╝${NC}"
    echo ""
    cd "$PROJECT_DIR/frontend/admin-web" && npm run dev
    ;;
esac
