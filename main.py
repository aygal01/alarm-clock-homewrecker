#!/usr/bin/env python3
"""Print one excuse, in the alarm clock's own voice, for not waking you.

The joke: after enough snoozes, the clock politely gives up. It has
decided the snooze button is not a button at all, but a relationship,
and it refuses to be the third party who ruins it.
"""

LINE = (
    "After your ninth snooze, I stopped ringing out of respect — "
    "you're clearly in a committed relationship with that button, "
    "and I'm no homewrecker."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
