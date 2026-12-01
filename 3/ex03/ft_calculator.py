class calculator:
    """Calculator class for vector-scalar operations."""

    def __init__(self, vector: list):
        """Constructor for calculator.

        Args:
            vector: List of numbers
        """
        self.vector = vector

    def __add__(self, scalar) -> None:
        """Add a scalar to each element of the vector."""
        self.vector = [x + scalar for x in self.vector]
        print(self.vector)

    def __mul__(self, scalar) -> None:
        """Multiply each element of the vector by a scalar."""
        self.vector = [x * scalar for x in self.vector]
        print(self.vector)

    def __sub__(self, scalar) -> None:
        """Subtract a scalar from each element of the vector."""
        self.vector = [x - scalar for x in self.vector]
        print(self.vector)

    def __truediv__(self, scalar) -> None:
        """Divide each element of the vector by a scalar."""
        if scalar == 0:
            raise ZeroDivisionError("division by zero is not allowed")
        self.vector = [x / scalar for x in self.vector]
        print(self.vector)


def main():
    """Main function for testing the calculator class."""
    try:
        v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
        v1 + 5
        print("---")
        v11 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
        v11.__add__(5)
        print("---")

        v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
        v2 * 5
        print("---")

        v3 = calculator([10.0, 15.0, 20.0])
        v3 - 5
        v3 / 5
    except ZeroDivisionError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
