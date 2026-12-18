"""What Your Smart Fridge Judges You For at 2 AM: writes one line to /output/entry.txt."""
import pathlib

TEXT = "2 AM, fourth door opening. I'm not judging the cheese; I'm judging that you said 'just looking' to a fridge."

def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")

write_entry()