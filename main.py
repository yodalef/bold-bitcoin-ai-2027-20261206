# One Line, 2027: The Bold Bitcoin and AI Call: a bold, checkable prediction about Bitcoin and AI in 2027, for the make.fun competition.
# The claim commits to two checkable things: Bitcoin back above $100,000, and AI agents making most on-chain transactions.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "In 2027 Bitcoin reclaims $100,000, and AI agents will make more than half of all on-chain Bitcoin transactions."
LIMIT = 180


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
