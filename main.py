from pathlib import Path

ENTRY = "Late for the Q4 review--my cat claimed my still-warm sneakers, hasn't blinked in four minutes, and HR doesn't cover hostage negotiations."

def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)

if __name__ == "__main__":
    main()
