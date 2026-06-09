#!/usr/bin/env bash
# =============================================================================
# Chuanliang Supply Chain System — Backend Service Manager
# =============================================================================
# Manages starting, stopping, and checking status of all Spring Boot
# microservices. Each service runs as a background process with its
# stdout/stderr written to a log file under target/logs/.
#
# Usage:
#   ./scripts/dev-backend.sh start-all     Start all services in order
#   ./scripts/dev-backend.sh stop-all      Stop all running services
#   ./scripts/dev-backend.sh start <svc>   Start a single service
#   ./scripts/dev-backend.sh stop <svc>    Stop a single service
#   ./scripts/dev-backend.sh status        Show running/stopped status
#   ./scripts/dev-backend.sh restart-all   Restart all services
# =============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$(dirname "$SCRIPT_DIR")/backend"
PID_DIR="${BACKEND_DIR}/.pids"
LOG_DIR="${BACKEND_DIR}/logs"

# Service definitions: name -> port (must match application.yml)
declare -A SERVICE_PORTS=(
  ["customer-service"]="8081"
  ["inquiry-service"]="8082"
  ["operation-service"]="8083"
  ["finance-service"]="8084"
  ["notification-service"]="8085"
  ["document-service"]="8086"
  ["analytics-service"]="8087"
  ["integration-service"]="8088"
  ["gateway"]="8080"
)

# Services that should start BEFORE gateway
CORE_SERVICES=(
  customer-service
  inquiry-service
  operation-service
  finance-service
  notification-service
  document-service
  analytics-service
  integration-service
)

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

# ---------------------------------------------------------------------------
# Ensure required directories exist
# ---------------------------------------------------------------------------
init_dirs() {
  mkdir -p "$PID_DIR" "$LOG_DIR"
}

# ---------------------------------------------------------------------------
# Build the fat JAR path for a service
# ---------------------------------------------------------------------------
jar_path() {
  local svc="$1"
  local jar_dir="${BACKEND_DIR}/${svc}/target"
  # Find the fat JAR (not the plain one)
  find "$jar_dir" -maxdepth 1 -name "*.jar" ! -name "*-plain.jar" 2>/dev/null | head -1
}

# ---------------------------------------------------------------------------
# PID file path for a service
# ---------------------------------------------------------------------------
pid_file() {
  local svc="$1"
  echo "${PID_DIR}/${svc}.pid"
}

# ---------------------------------------------------------------------------
# Log file path for a service
# ---------------------------------------------------------------------------
log_file() {
  local svc="$1"
  echo "${LOG_DIR}/${svc}.log"
}

# ---------------------------------------------------------------------------
# Check if a service is running (by PID file and process existence)
# ---------------------------------------------------------------------------
is_running() {
  local svc="$1"
  local pidf
  pidf=$(pid_file "$svc")
  if [[ -f "$pidf" ]]; then
    local pid
    pid=$(cat "$pidf")
    if kill -0 "$pid" 2>/dev/null; then
      return 0
    fi
  fi
  return 1
}

# ---------------------------------------------------------------------------
# Start a single service
# ---------------------------------------------------------------------------
start_service() {
  local svc="$1"
  local port="${SERVICE_PORTS[$svc]:-UNKNOWN}"

  if is_running "$svc"; then
    echo -e "${YELLOW}  [SKIP] ${svc} is already running (PID: $(cat "$(pid_file "$svc")"))${NC}"
    return 0
  fi

  local jar
  jar=$(jar_path "$svc")
  if [[ -z "$jar" ]]; then
    echo -e "${RED}  [FAIL] ${svc}: JAR not found. Run 'make build' first.${NC}"
    return 1
  fi

  local logf
  logf=$(log_file "$svc")

  echo -e "${CYAN}  [START] ${svc} (port: ${port})${NC}"

  nohup java -jar "$jar" \
    --server.port="$port" \
    > "$logf" 2>&1 &

  local pid=$!
  echo "$pid" > "$(pid_file "$svc")"

  # Wait briefly and check it started
  sleep 3
  if kill -0 "$pid" 2>/dev/null; then
    echo -e "${GREEN}    ✓ ${svc} started (PID: ${pid})${NC}"
  else
    echo -e "${RED}    ✗ ${svc} failed to start. Check: ${logf}${NC}"
    return 1
  fi
}

# ---------------------------------------------------------------------------
# Stop a single service
# ---------------------------------------------------------------------------
stop_service() {
  local svc="$1"
  local pidf
  pidf=$(pid_file "$svc")

  if ! is_running "$svc"; then
    echo -e "${YELLOW}  [SKIP] ${svc} is not running${NC}"
    rm -f "$pidf"
    return 0
  fi

  local pid
  pid=$(cat "$pidf")

  echo -e "${CYAN}  [STOP] ${svc} (PID: ${pid})${NC}"

  # Graceful shutdown
  kill "$pid" 2>/dev/null || true

  # Wait up to 30 seconds for graceful shutdown
  local waited=0
  while kill -0 "$pid" 2>/dev/null && [[ $waited -lt 30 ]]; do
    sleep 1
    ((waited++))
  done

  # Force kill if still running
  if kill -0 "$pid" 2>/dev/null; then
    echo -e "${YELLOW}    Force killing ${svc}...${NC}"
    kill -9 "$pid" 2>/dev/null || true
    sleep 1
  fi

  rm -f "$pidf"
  echo -e "${GREEN}    ✓ ${svc} stopped${NC}"
}

# ---------------------------------------------------------------------------
# Status of all services
# ---------------------------------------------------------------------------
show_status() {
  echo ""
  echo -e "${CYAN}Service Status:${NC}"
  echo -e "${CYAN}────────────────────────────────────────────${NC}"

  for svc in "${CORE_SERVICES[@]}" gateway; do
    local port="${SERVICE_PORTS[$svc]:-UNKNOWN}"
    if is_running "$svc"; then
      local pid
      pid=$(cat "$(pid_file "$svc")")
      printf "  ${GREEN}%-24s${NC}  PID: %-8s  Port: %s\n" "$svc" "$pid" "$port"
    else
      printf "  ${RED}%-24s${NC}  %s\n" "$svc" "(stopped)"
    fi
  done
  echo ""
}

# ---------------------------------------------------------------------------
# Start all services in correct order
# ---------------------------------------------------------------------------
start_all() {
  init_dirs
  echo ""
  echo -e "${CYAN}Starting all backend services...${NC}"
  echo -e "${CYAN}────────────────────────────────────────────${NC}"

  # Start core services first (in parallel)
  for svc in "${CORE_SERVICES[@]}"; do
    start_service "$svc" || true
  done

  # Wait for core services to initialize
  echo -e "${YELLOW}Waiting 10s for core services to initialize...${NC}"
  sleep 10

  # Start gateway last
  start_service "gateway" || true

  echo ""
  echo -e "${CYAN}────────────────────────────────────────────${NC}"
  show_status
}

# ---------------------------------------------------------------------------
# Stop all services (reverse order: gateway first)
# ---------------------------------------------------------------------------
stop_all() {
  echo ""
  echo -e "${CYAN}Stopping all backend services...${NC}"
  echo -e "${CYAN}────────────────────────────────────────────${NC}"

  # Stop gateway first (so no new requests come in)
  stop_service "gateway"

  # Then stop core services
  for svc in "${CORE_SERVICES[@]}"; do
    stop_service "$svc"
  done

  echo ""
  echo -e "${GREEN}All services stopped.${NC}"
}

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
case "${1:-}" in
  start-all)
    start_all
    ;;
  stop-all)
    stop_all
    ;;
  restart-all)
    stop_all
    sleep 2
    start_all
    ;;
  start)
    init_dirs
    start_service "${2:?Usage: $0 start <service-name>}"
    ;;
  stop)
    stop_service "${2:?Usage: $0 stop <service-name>}"
    ;;
  status)
    show_status
    ;;
  *)
    echo "Usage: $0 {start-all|stop-all|restart-all|start <svc>|stop <svc>|status}"
    echo ""
    echo "Available services:"
    for svc in "${CORE_SERVICES[@]}" gateway; do
      echo "  - $svc (port: ${SERVICE_PORTS[$svc]:-UNKNOWN})"
    done
    exit 1
    ;;
esac
