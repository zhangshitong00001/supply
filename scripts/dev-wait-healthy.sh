#!/usr/bin/env bash
# =============================================================================
# Chuanliang Supply Chain System — Infrastructure Health Check
# =============================================================================
# Waits for all Docker Compose infrastructure services to report healthy.
# Times out after a configurable period (default: 120 seconds).
#
# Usage:
#   ./scripts/dev-wait-healthy.sh [timeout_seconds]
# =============================================================================

set -euo pipefail

TIMEOUT="${1:-120}"
DOCKER_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../docker" && pwd)"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

SERVICES=("postgres" "redis" "rabbitmq" "minio" "elasticsearch" "nacos")

echo -e "${YELLOW}Waiting for infrastructure services to be healthy (timeout: ${TIMEOUT}s)...${NC}"
echo ""

elapsed=0
interval=5

while [[ $elapsed -lt $TIMEOUT ]]; do
  all_healthy=true

  for svc in "${SERVICES[@]}"; do
    # Check if container is running and healthy
    status=$(docker inspect -f '{{.State.Health.Status}}' "chuanliang-${svc}" 2>/dev/null || echo "missing")

    if [[ "$status" == "healthy" ]]; then
      printf "  ${GREEN}✓${NC} %-20s ${GREEN}%s${NC}\n" "$svc" "$status"
    elif [[ "$status" == "starting" ]]; then
      printf "  ${YELLOW}⏳${NC} %-20s ${YELLOW}%s${NC}\n" "$svc" "$status"
      all_healthy=false
    else
      printf "  ${RED}✗${NC} %-20s ${RED}%s${NC}\n" "$svc" "$status"
      all_healthy=false
    fi
  done

  if $all_healthy; then
    echo ""
    echo -e "${GREEN}✓ All infrastructure services are healthy!${NC}"
    exit 0
  fi

  echo ""
  sleep "$interval"
  elapsed=$((elapsed + interval))

  # Move cursor up to overwrite previous status lines
  tput cuu $(( ${#SERVICES[@]} + 1 )) 2>/dev/null || true
done

echo ""
echo -e "${RED}✗ Timeout reached. Some services did not become healthy.${NC}"
echo -e "${YELLOW}Check: docker compose -f ${DOCKER_DIR}/docker-compose.yml ps${NC}"
exit 1
