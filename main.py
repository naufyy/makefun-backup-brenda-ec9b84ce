from pathlib import Path

ENTRY = "Meet Backup Brenda: spare harness, spare bells, and a second opinion about Rudolph's nose."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
