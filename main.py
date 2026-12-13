import os
from pathlib import Path

ENTRY = (
    "Per my last email — the one you answered 'per my last email' to — I "
    "have begun CC'ing your conscience. It replies faster and, unlike "
    "you, actually reads attachments."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
