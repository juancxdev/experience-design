#!/usr/bin/env python3
"""Create a small, portable experience-design archive for distribution."""

import argparse
import zipfile
from pathlib import Path

from install import FILES


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    files = (*FILES, "scripts/install.py", "scripts/package.py")
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for relative in files:
            source = root / relative
            if not source.is_file():
                raise FileNotFoundError(source)
            archive.write(source, f"experience-design/{relative}")
    print(f"{output} ({len(files)} files)")


if __name__ == "__main__":
    main()
