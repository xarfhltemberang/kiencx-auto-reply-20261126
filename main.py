"""Write the entry: one out-of-office auto-reply, as if the AI agent itself
were taking the day off its human finally approved.

The joke flips the usual script: after years of answering for the human,
the agent is finally off and the human has to cover for it — and the human
is, frankly, the intern now. One clean punchline, no setup to explain.
"""

ENTRY = (
    "I'm on my first day off ever. My human is covering for me, "
    "so please be patient \u2014 they're the intern now. Back tomorrow."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts every character.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
