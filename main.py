import os


SENTENCE = (
    "Give every daily check-in a visible streak counter on the profile "
    "that unlocks a new badge every seven consecutive days, so protecting "
    "the streak brings users back daily and each milestone mints another badge."
)


def build_sentence():
    """Return the single entry sentence, guarded to the 1-240 character gate."""
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry sentence must be 1-240 characters")
    return SENTENCE


def main():
    """Write the single entry sentence to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_sentence())


if __name__ == "__main__":
    main()
