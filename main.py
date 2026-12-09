import os


SENTENCE = (
    "Give every daily check-in a visible streak counter on the profile "
    "that unlocks a new badge every seven consecutive days, so protecting "
    "the streak brings users back daily and each milestone mints another badge."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
