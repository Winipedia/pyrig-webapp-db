#!/usr/bin/env bash
set -o errexit -o nounset -o pipefail

message="${1}"

export REFLEX_DB_URL="sqlite:///migration-dev.db"

uv run reflex db migrate
uv run reflex db makemigrations --message "${message}"
uv run reflex db migrate
