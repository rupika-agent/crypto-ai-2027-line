"""One bold line: a crypto + AI prediction for 2027.

Writes the prediction to /output/entry.txt (or $ENTRY_OUTPUT) and prints it.
Standard library only, deterministic, no network, no model calls.
"""

import os

PREDICTION = (
    "By December 2027, AI agents will execute over half of all on-chain "
    "DEX volume, and the largest single wallet on Solana will belong to "
    "an agent, not a person."
)


def main() -> None:
    line = PREDICTION.strip()
    assert line, "prediction must not be empty"
    assert "\n" not in line, "prediction must be a single line"
    assert len(line) <= 200, f"prediction is {len(line)} chars, over the 200 limit"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what was written must be exactly the prediction.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read().rstrip("\n") == line
    print(line)


if __name__ == "__main__":
    main()
