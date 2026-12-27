import os

SENTENCE = (
    "Dave watered me faithfully for nine days from the jug "
    "you labelled weedkiller, so I died obedient, poisoned, "
    "and technically weeded."
)


def main():
    assert 1 <= len(SENTENCE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
