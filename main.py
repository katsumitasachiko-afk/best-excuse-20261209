"""Write the fixed deadline excuse to the competition artifact."""

from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 140:
        raise ValueError("The sentence must contain 1 to 140 characters.")
    if entry.splitlines() != [entry]:
        raise ValueError("The sentence must occupy exactly one line without line breaks.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
