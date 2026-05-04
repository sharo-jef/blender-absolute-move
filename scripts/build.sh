#!/usr/bin/env bash
# Build script: creates dist/absolute_move-vX.Y.Z.zip
#
# Usage:
#   ./scripts/build.sh              # reads version from __init__.py
#   ./scripts/build.sh 1.2.3        # override version
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ADDON_NAME="absolute_move"
DIST_DIR="$ROOT/dist"
INIT_FILE="$ROOT/__init__.py"

# --- Resolve version ---
VERSION="${1:-}"
if [ -z "$VERSION" ]; then
    VERSION=$(grep -oP '"version":\s*\(\K[0-9]+,\s*[0-9]+,\s*[0-9]+(?=\))' "$INIT_FILE" | tr -d ' ' | tr ',' '.')
    if [ -z "$VERSION" ]; then
        echo "ERROR: Could not read version from bl_info in __init__.py" >&2
        exit 1
    fi
fi

# --- Build zip ---
mkdir -p "$DIST_DIR"
ZIP_PATH="$DIST_DIR/${ADDON_NAME}-v${VERSION}.zip"

STAGE_DIR="$(mktemp -d)"
trap 'rm -rf "$STAGE_DIR"' EXIT

mkdir -p "$STAGE_DIR/$ADDON_NAME"
cp "$INIT_FILE" "$STAGE_DIR/$ADDON_NAME/__init__.py"

rm -f "$ZIP_PATH"
(cd "$STAGE_DIR" && zip -r "$ZIP_PATH" "$ADDON_NAME")

echo "Built: $ZIP_PATH"
