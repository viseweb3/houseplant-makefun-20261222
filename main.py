"""Your Houseplant Writes Your Performance Review — one line, written exactly, no trailing newline."""
import os

ENTRY = "Exceeds expectations at apologizing, meets expectations at watering, and needs improvement: I have been 'getting more light soon' since March."
assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip()

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
