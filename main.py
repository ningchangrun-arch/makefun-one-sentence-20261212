import os

SENTENCE = (
    "By late 2027 agents will ship better everyday apps than humans, "
    "because they learn from every tap, patch by morning, and feel "
    "no pride defending yesterday's design."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
