import sys


def analyze_text(text: str):
    """Count and display character types in the given text."""
    total = len(text)
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = sum(1 for c in text if c.isspace())

    punctuation = total - (upper + lower + digits + spaces)

    print(f"The text contains {total} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main():
    """Handle command-line arguments and run text analysis."""
    try:
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")

        if len(sys.argv) == 1 or sys.argv[1] == "":
            try:
                print("What is the text to count?")
                text = sys.stdin.readline()
            except KeyboardInterrupt:
                return
        else:
            text = sys.argv[1]

        analyze_text(text)

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
