from typing import Callable


def square(x: int | float) -> int | float:
    """Return the square of argument."""
    return x ** 2


def pow(x: int | float) -> int | float:
    """Return the exponentiation of argument by himself."""
    return x ** x


def outer(x: int | float, function: Callable) -> object:
    """
    Return an object that when called returns the result of the
    arguments calculation.
    """
    count = 0

    def inner() -> float:
        nonlocal x
        nonlocal count

        x = function(x)
        count += 1
        return x

    return inner


def main():
    """Main function to satisfy the general instructions requirement."""
    my_counter = outer(3, square)
    print(my_counter())
    print(my_counter())
    print(my_counter())
    print("---")
    another_counter = outer(1.5, pow)
    print(another_counter())
    print(another_counter())
    print(another_counter())


if __name__ == "__main__":
    main()
