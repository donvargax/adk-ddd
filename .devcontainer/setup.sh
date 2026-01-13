#!/bin/bash
set -e

# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add uv to PATH for current session
export PATH="$HOME/.cargo/bin:$PATH"

# Sync dependencies
uv sync --group dev

# Install pre-commit hooks
uv run pre-commit install
