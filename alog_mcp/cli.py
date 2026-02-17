"""CLI entry point for Alog MCP Server."""

import subprocess
import sys
import shutil


def main():
    """Launch the Alog MCP Server via npx."""
    npx = shutil.which("npx")
    if not npx:
        print("Error: npx is required. Install Node.js first.", file=sys.stderr)
        sys.exit(1)

    try:
        result = subprocess.run(
            [npx, "-y", "@alog-world/mcp"],
            stdin=sys.stdin,
            stdout=sys.stdout,
            stderr=sys.stderr,
        )
        sys.exit(result.returncode)
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
