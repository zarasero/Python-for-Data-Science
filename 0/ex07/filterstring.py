"""A program that filters words from a string based on their length."""

import sys


def filter_words(func, words: list[str]) -> list[str]:
    """Filter words list using a given condition function."""
    return [w for w in words if func(w)]


def main() -> None:
    """Entry point for the string filter program."""
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")

        s_arg = sys.argv[1]
        n_arg = sys.argv[2]

        try:
            n = int(n_arg)
        except ValueError:
            raise AssertionError("the arguments are bad")

        try:
            int(s_arg)
            raise AssertionError("the arguments are bad")
        except ValueError:
            pass

        for char in s_arg:
            if not (char.isalnum() or char.isspace()):
                raise AssertionError("the arguments are bad")

        words = s_arg.split()

        result = filter_words(lambda w: len(w) > n, words)

        print(result)

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
