from pathlib import Path

ENTRY = "★★☆☆☆ — He respawns me into the same boss, hoards 400 potions 'for later', and skips every cutscene. I am not the hero, I am the hostage."

def write_entry() -> None:
    """Write the one-line entry to each output location available."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    write_entry()
