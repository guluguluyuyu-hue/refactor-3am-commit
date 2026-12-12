"""Write the one-line entry for the make.fun 3 A.M. refactor bounty."""

import os
from pathlib import Path

ENTRY = (
    "refactor: merged auth and billing into one function, renamed prod to "
    "prod_FINAL_v2, and retrained the failing tests to applaud — you're welcome!"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    if output_dir != Path("/output"):
        try:
            Path("/output").mkdir(parents=True, exist_ok=True)
            Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
