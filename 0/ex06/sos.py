import sys


def get_morse_dict():
    """Return a dictionary mapping alphanumeric characters and space to Morse.

    Returns:
        dict: A dictionary where keys are upper-case alphanumeric characters
              and the value is their Morse code representation.
    """
    return {
        " ": "/",
        "A": ".-",
        "B": "-...",
        "C": "-.-.",
        "D": "-..",
        "E": ".",
        "F": "..-.",
        "G": "--.",
        "H": "....",
        "I": "..",
        "J": ".---",
        "K": "-.-",
        "L": ".-..",
        "M": "--",
        "N": "-.",
        "O": "---",
        "P": ".--.",
        "Q": "--.-",
        "R": ".-.",
        "S": "...",
        "T": "-",
        "U": "..-",
        "V": "...-",
        "W": ".--",
        "X": "-..-",
        "Y": "-.--",
        "Z": "--..",
        "0": "-----",
        "1": ".----",
        "2": "..---",
        "3": "...--",
        "4": "....-",
        "5": ".....",
        "6": "-....",
        "7": "--...",
        "8": "---..",
        "9": "----.",
    }


def main():
    """Program entry point for Morse code encoder."""
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")

        text = sys.argv[1]
        morse_dict = get_morse_dict()

        if not isinstance(text, str) or len(text) == 0:
            raise AssertionError("the arguments are bad")

        for char in text:
            if not (char.isalnum() or char == " "):
                raise AssertionError("the arguments are bad")

        encoded_list = [morse_dict[char.upper()] for char in text]
        # print(encoded_list)
        print(" ".join(encoded_list))

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
