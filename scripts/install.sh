#!/bin/sh
# Install the 3d-creation skill and its runtimes without touching global MCP config.
#   sh scripts/install.sh              # skill + Sculta (npm WASM)
#   sh scripts/install.sh --with-bob   # also build the native Apple Silicon Bob
# Env overrides: SKILL_DIR, RUNTIME_DIR
set -eu

HERE="$(cd "$(dirname "$0")/.." && pwd)"
SKILL_DIR="${SKILL_DIR:-$HOME/.agents/skills/3d-creation}"
RUNTIME_DIR="${RUNTIME_DIR:-$HOME/.local/share/3d-creation}"
SCULTA_VERSION="0.4.7"
BOB_COMMIT="6cab334b75db8fd564bd75d98e3fb4663a1f584b"
WITH_BOB=0
[ "${1:-}" = "--with-bob" ] && WITH_BOB=1

command -v npm >/dev/null || { echo "npm is required for Sculta (Node 18+)" >&2; exit 1; }

mkdir -p "$SKILL_DIR" "$RUNTIME_DIR/bin"
rm -rf "$SKILL_DIR/references" "$SKILL_DIR/scripts" "$SKILL_DIR/evals"
cp "$HERE/SKILL.md" "$SKILL_DIR/"
cp -R "$HERE/references" "$HERE/scripts" "$HERE/evals" "$SKILL_DIR/"
chmod +x "$SKILL_DIR/scripts/engine" "$SKILL_DIR/scripts/verify.py" "$SKILL_DIR/scripts/install.sh"

echo "Installing Sculta $SCULTA_VERSION (WASM) into $RUNTIME_DIR/sculta ..."
npm install --prefix "$RUNTIME_DIR/sculta" --ignore-scripts --no-audit --no-fund \
  --save-exact "sculta-3d@$SCULTA_VERSION" >/dev/null

if [ "$WITH_BOB" = 1 ]; then
  if [ "$(uname -s)-$(uname -m)" = "Darwin-arm64" ] && command -v rustc >/dev/null && command -v xcrun >/dev/null; then
    echo "Building Bob $BOB_COMMIT (experimental native Metal) ..."
    tmp="$(mktemp -d)"
    trap 'rm -rf "$tmp"' EXIT
    curl -fsSL "https://github.com/Bndrwe/bob/archive/$BOB_COMMIT.tar.gz" | tar -xzf - -C "$tmp" --strip-components 1
    (cd "$tmp" && python3 tools/metal/build.py)
    cp "$tmp/target/bob-metal" "$RUNTIME_DIR/bin/bob"
    chmod +x "$RUNTIME_DIR/bin/bob"
  else
    echo "Skipping Bob native build: needs macOS arm64 + Rust + Xcode Command Line Tools." >&2
    echo "See references/runtime.md for Linux x86-64 release and Docker/QEMU alternatives." >&2
  fi
else
  echo "Bob not installed. Re-run with --with-bob on Apple Silicon, or follow references/runtime.md." >&2
fi

echo
echo "Installed skill: $SKILL_DIR"
THREE_D_CREATION_HOME="$RUNTIME_DIR" "$SKILL_DIR/scripts/engine" doctor
