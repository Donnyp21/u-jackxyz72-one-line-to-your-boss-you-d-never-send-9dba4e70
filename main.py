"""One Line to Your Boss You'd Never Send.

One line, at most 200 characters: what you would say to your boss if
there were no consequences, naming the exact moment.
"""

LINE = (
    "Congrats: I presented my idea in March and met it again in June "
    "with your name on the slide and 'great thinking' underneath."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
