"""Write one standalone excuse for forgetting to reply to a text."""

import os

LINE = (
    "Sorry, I answered you in my head at 9:04, told Marco it was a great "
    "reply, then gave it 6 hours to send itself. It declined."
)


def main() -> None:
    # The gate wants exactly one non-empty line of at most 200 characters.
    assert LINE == LINE.strip() and LINE, "entry must not be blank or padded"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
