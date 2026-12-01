#!/usr/bin/env bash
# Auto-bootstrapping Python runner for dwi-menulis (PEP 668 safe, no uv required).
# Provides python-docx, Pillow, and puts scripts/ on PYTHONPATH automatically.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${DWI_MENULIS_VENV:-$HOME/.cache/dwi-menulis-venv}"

if [[ ! -x "$VENV_DIR/bin/python3" ]]; then
  echo "[dwi-menulis] Membuat virtualenv lokal di $VENV_DIR ..." >&2
  mkdir -p "$(dirname "$VENV_DIR")"
  /usr/bin/python3 -m venv "$VENV_DIR"
  "$VENV_DIR/bin/pip" install --quiet --upgrade pip
  "$VENV_DIR/bin/pip" install --quiet python-docx Pillow
fi

if ! "$VENV_DIR/bin/python3" -c "import docx, PIL" >/dev/null 2>&1; then
  "$VENV_DIR/bin/pip" install --quiet python-docx Pillow
fi

export PYTHONPATH="${SCRIPT_DIR}${PYTHONPATH:+:$PYTHONPATH}"
exec "$VENV_DIR/bin/python3" "$@"
