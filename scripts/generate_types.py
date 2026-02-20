#!/usr/bin/env python3
"""Generate TypeScript types from FastAPI's OpenAPI schema.

Usage:
    python scripts/generate_types.py

This script:
1. Imports the FastAPI app to get the OpenAPI schema
2. Writes it to a temporary JSON file
3. Runs openapi-typescript to generate TypeScript types
"""

import json
import subprocess
import sys
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from app.main import app  # noqa: E402

SCHEMA_PATH = Path(__file__).parent.parent / "frontend" / "src" / "types" / "openapi.json"
TYPES_PATH = Path(__file__).parent.parent / "frontend" / "src" / "types" / "api.d.ts"
NPX = "npx"


def main() -> None:
    # Get OpenAPI schema from FastAPI
    schema = app.openapi()

    # Write schema to JSON
    SCHEMA_PATH.parent.mkdir(parents=True, exist_ok=True)
    SCHEMA_PATH.write_text(json.dumps(schema, indent=2))
    print(f"OpenAPI schema written to {SCHEMA_PATH}")

    # Generate TypeScript types
    result = subprocess.run(
        [NPX, "openapi-typescript", str(SCHEMA_PATH), "-o", str(TYPES_PATH)],
        capture_output=True,
        text=True,
        cwd=str(Path(__file__).parent.parent / "frontend"),
    )

    if result.returncode != 0:
        print(f"Error generating types:\n{result.stderr}", file=sys.stderr)
        sys.exit(1)

    print(f"TypeScript types generated at {TYPES_PATH}")

    # Clean up schema file (types file is the source of truth)
    SCHEMA_PATH.unlink()
    print("Cleaned up intermediate schema file")


if __name__ == "__main__":
    main()
