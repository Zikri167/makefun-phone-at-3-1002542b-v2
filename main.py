"""Your Phone at 3%: a one-line comedy entry.

The joke works because the roles flip. The phone is the one dying at
3%, yet it spends its last words judging its owner: three failed
traffic-light tests, and the device built to verify humans is no
longer sure about this one. The twist sits in the final clause, so
the sentence reads as a complaint and lands as a verdict.
"""

# The entry: one sentence, spoken by the phone itself at 3%.
# Timing note: the semicolon is the breath before the verdict, and
# "I'm starting to doubt you too" is the payload, so it goes last
# with nothing after it to soften the landing.
ENTRY = (
    "You've failed the 'select all traffic lights' test three times; "
    "I have 3% and I'm starting to doubt you too."
)

OUTPUT_PATH = "/output/entry.txt"


def save_entry() -> None:
    """Write the entry to the output file when the path allows it.

    This is best-effort by design: on a machine where /output is
    missing or read-only, the printed line still counts, so any
    filesystem error here is swallowed on purpose.
    """
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


def main() -> None:
    """Print the entry and, when possible, save it for the judges."""
    # Stdout is the guaranteed channel, so it always happens first.
    print(ENTRY)
    save_entry()


if __name__ == "__main__":
    main()
