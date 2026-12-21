# Runtime and provenance

Quick install from the repository: `sh scripts/install.sh --with-bob` (skill + Sculta + optional native Apple Silicon Bob). It does not register MCP or edit shell profiles. Override locations with `SKILL_DIR` / `RUNTIME_DIR`; the dispatcher also accepts `THREE_D_CREATION_HOME`.

This Mac (Apple M1 Pro, arm64): tested Sculta npm WASM 0.4.7 and Bob native experimental Metal 1.0.1, built from commit `6cab334b75db8fd564bd75d98e3fb4663a1f584b`, binary SHA256 `09b5766a78631c6e3643cbe01226d24f953aa0eb7038fbcbda15f39a57d65dde`. Bob native quick checks passed topology regression #34, Metal repeat, transparent shadows and animation. Still experimental, formal proofs do not apply to this port. Blender 5.2.2 LTS GLB import verified; build123d environment not certified by this skill. No MCP registration. Runtime is separate from skill directory: `~/.local/share/3d-creation`, override via `THREE_D_CREATION_HOME`. `BLENDER_BIN` overrides Blender path.

## Reproduce on another host (only with user authorization)

- Sculta: `npm install --prefix "$HOME/.local/share/3d-creation/sculta" --ignore-scripts --no-audit --no-fund --save-exact sculta-3d@0.4.7`. Confirm package metadata and `sculta version`. GPL-3.0-or-later; check obligations before distributing or embedding in commercial products.
- Bob: obtain the pinned Git commit from https://github.com/Bndrwe/bob in a new source checkout, inspect `tools/metal/build.py`, use native arm64 Python, arm64 Rust, Xcode Command Line Tools. From source run `python3 tools/metal/build.py`; run `python3 tools/metal/check.py`; after passing copy `target/bob-metal` to `~/.local/share/3d-creation/bin/bob` and record provenance/checksum. Linux x86-64 official release is another route; check published SHA256. On Apple Silicon the Linux build under Rosetta is known to give incorrect geometry; do not use it there. Docker + native QEMU is upstream alternative; don't install Docker silently. MIT license. Read https://github.com/Bndrwe/bob/blob/main/tools/metal/README.md for current caveats.
- Blender: existing installed app, or explicit `BLENDER_BIN`. For build123d use project Python/venv as defined by existing CAD workflow. No automatic global installations, no shell profile modifications, no automatic upgrades, no MCP.

Run the dispatcher `doctor` and check version after installation. Actual task validation is mandatory after a change in engine version.
