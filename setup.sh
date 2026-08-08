#!/usr/bin/env bash
set -e

API_REPO="https://github.com/Pica-Eduard-Ionut/Smartcheck-API.git"
API_DIR="api"

echo "======================================"
echo " SMART Disk Monitor - Setup"
echo "======================================"

if [ -d "$API_DIR" ]; then
    echo "[INFO] $API_DIR already exists."
    echo "[INFO] Skipping clone."
else
    echo "[INFO] Cloning Smartcheck-API..."

    git clone "$API_REPO" "$API_DIR"

    echo "[OK] Smartcheck-API cloned."
fi

echo
echo "[INFO] Setup complete."
echo
echo "You can now start the stack with:"
echo
echo "    docker compose up -d --build"
echo
