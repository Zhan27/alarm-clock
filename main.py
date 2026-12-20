"""Funniest One-Line Alarm Clock Review: writes one review text to /output/entry.txt."""
from pathlib import Path

LINE = "1 star: its red glow judges me all night, then it shrieks at 6:30 like I owe it money; snooze is its only apology."

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"; out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
