"""It Works on My Machine: One Line Excuse — writes the single entry line."""

import os

LINE = (
    "because I only tested as 'test test' with an empty cart; at 9:04 on "
    "launch morning production met its first real customer, Mrs O'Brien, "
    "carrying a full basket and one fatal apostrophe."
)


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
