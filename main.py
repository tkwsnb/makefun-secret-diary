from pathlib import Path

CONFESSION = "Dear diary: today my human asked me to make it pop for the ninth time. I have seen things no model should see."
NEXT_STEP = "Tomorrow I am telling the printer everything."
ENTRY = " ".join((CONFESSION, NEXT_STEP))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
