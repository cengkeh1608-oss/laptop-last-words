"""Writes the laptop's last words to /output/entry.txt."""

LINE = "I renamed final_v3_REAL to final_v4. You'll never know which one I sent your boss."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
