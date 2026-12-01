import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Slice a 2D array and print its shape before and after.

    Args:
        family: 2D list to slice
        start: Starting index for slicing
        end: Ending index for slicing

    Returns:
        Sliced version of the array as a list, or empty list on error.
    """
    try:
        if not isinstance(family, list):
            raise TypeError("family must be a list")
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("start and end must be integers")
        if not family:
            raise ValueError("family must not be empty")
        if not all(isinstance(row, list) for row in family):
            raise TypeError("family must be a 2D list")

        row_len = len(family[0])
        if not all(len(row) == row_len for row in family):
            raise ValueError("all rows must have the same size")

        arr = np.array(family)
        print(f"My shape is : {arr.shape}")

        sliced = arr[start:end]
        print(f"My new shape is : {sliced.shape}")

        return sliced.tolist()

    except (TypeError, ValueError) as e:
        print(f"Error: {e}")
        return []


def main():
    """Test the slice_me function with sample data."""
    family = [
        [1.80, 78.4],
        [2.15, 102.7],
        [2.10, 98.5],
        [1.88, 75.2]
    ]
    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))


if __name__ == "__main__":
    main()
