import os

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027 because "
    "they can watch every stumble, patch it overnight, and never fall "
    "in love with yesterday's design."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
