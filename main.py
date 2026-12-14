"""Save and print one excuse for being late."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I left early enough to feel smug about it, "
    "which was apparently when the universe took it personally."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE, flush=True)


if __name__ == "__main__":
    main()
