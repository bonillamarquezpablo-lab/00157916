#!/usr/bin/env python3
"""Reject files that belong to the separate EL SIN NOMBRE web-game repository."""

from __future__ import annotations

import subprocess
import sys

GAME_ONLY_PREFIXES = (
    "inspector/",
    "scripts/nordic/",
)
GAME_ONLY_EXACT_PATHS = {
    "index.html",
    "sw.js",
    "ai/NPC_AGENT_BRIDGE.md",
    "scripts/game-session-recorder.js",
    "scripts/npc-agent-core.js",
    "scripts/npc-agent-runtime.js",
    "scripts/npc-dialogue-core.js",
    "scripts/npc-dialogue-runtime.js",
    "scripts/npc-village-brain-core.js",
}
GAME_ASSET_SUFFIXES = {".glb", ".gltf", ".babylon"}


def tracked_paths() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return [
        item.decode("utf-8", errors="strict")
        for item in result.stdout.split(b"\0")
        if item
    ]


def main() -> int:
    violations: list[str] = []
    for path in tracked_paths():
        normalized = path.replace("\\", "/")
        lowered = normalized.lower()
        suffix = "." + lowered.rsplit(".", 1)[-1] if "." in lowered.rsplit("/", 1)[-1] else ""
        if (
            lowered.startswith(GAME_ONLY_PREFIXES)
            or normalized in GAME_ONLY_EXACT_PATHS
            or suffix in GAME_ASSET_SUFFIXES
        ):
            violations.append(path)

    if violations:
        print("Repository boundary violation: EL SIN NOMBRE game files found in the Android app repository:")
        for path in sorted(violations):
            print(f" - {path}")
        return 1

    print("Repository boundary OK: no EL SIN NOMBRE runtime, Inspector, NPC or 3D model files are tracked here.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
