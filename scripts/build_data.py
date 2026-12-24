"""
Build the files of brutils/data from their official sources.

Usage:
    python -m scripts.build_data            # every file
    python -m scripts.build_data cbo ncm    # only these scripts

Each script of this folder has a build() function that downloads and checks
its source and returns the content of one or more files, by name. Nothing is
written for a script that fails, and the others still run.
"""

import sys
from importlib import import_module
from pathlib import Path

from scripts._internals import write_data


def list_scripts() -> list[str]:
    """List the scripts that build data files."""
    return sorted(
        path.stem
        for path in Path(__file__).parent.glob("*.py")
        if not path.stem.startswith("_") and path.stem != "build_data"
    )


def main(names: list[str]) -> int:
    """Run the scripts and return the exit code of the command."""
    known = list_scripts()
    unknown = [name for name in names if name not in known]

    if unknown:
        print(
            f"Unknown: {', '.join(unknown)}. Known: {', '.join(known)}.",
            file=sys.stderr,
        )
        return 1

    failed = False

    for name in names or known:
        try:
            files = import_module(f"scripts.{name}").build()

            for file, data in files.items():
                write_data(file, data)
                print(f"{file}.json: {len(data)} entries")
        except Exception as error:
            failed = True
            print(f"{name}: {error!r}", file=sys.stderr)

    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
