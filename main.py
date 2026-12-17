"""Save the burnt rice: exactly three steps, draft.

Keep the unburnt top layer, leave the scorched layer behind, and use
a bread slice to pull the burnt smell out. Draft wording below.
"""

# Tightened verbs ("Remove from heat immediately", "Gently transfer")
# and the bread step now says to discard it before fluffing.
STEPS = (
    "1) Remove from heat immediately without stirring. "
    "2) Gently transfer unburnt rice to a clean pot, leaving the "
    "scorched layer behind. "
    "3) Cover with a slice of white bread for 5 minutes, then "
    "discard bread and fluff."
)


def main() -> None:
    assert len(STEPS) <= 280
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(STEPS)
    except OSError:
        pass
    print(STEPS)


if __name__ == "__main__":
    main()
