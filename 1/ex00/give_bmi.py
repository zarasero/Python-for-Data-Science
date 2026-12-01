import numpy as np


def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """Calculate BMI values from height and weight lists.

    Args:
        height: List of heights in meters.
        weight: List of weights in kg.

    Returns:
        List of BMI values, or an empty list on error.
    """
    try:
        if not isinstance(height, list) or not isinstance(weight, list):
            print("Error: Arguments must be lists.")
            return []

        if len(height) != len(weight):
            print("Error: Height and weight lists must have the same size.")
            return []

        for h, w in zip(height, weight):
            if not isinstance(h, (int, float)) or \
               not isinstance(w, (int, float)):
                print("Error: List elements must be integers or floats.")
                return []
            if h <= 0 or w <= 0:
                print("Error: Height and weight values must be positive.")
                return []

        height_arr = np.array(height, dtype=float)
        weight_arr = np.array(weight, dtype=float)
        bmi = weight_arr / (height_arr ** 2)
        return bmi.tolist()

    except Exception as e:
        print(f"Error: {e}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Check which BMI values are above a given limit.

    Args:
        bmi: List of BMI values.
        limit: Integer threshold.

    Returns:
        List of booleans (True if above limit), or empty list on error.
    """
    try:
        if not isinstance(bmi, list):
            print("Error: BMI argument must be a list.")
            return []

        if not isinstance(limit, int):
            print("Error: Limit must be an integer.")
            return []

        for b in bmi:
            if not isinstance(b, (int, float)):
                print("Error: BMI list elements must be integers or floats.")
                return []

        return [b > limit for b in bmi]

    except Exception as e:
        print(f"Error: {e}")
        return []


def main():
    """Test the functions with sample data."""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    bmi = give_bmi(height, weight)
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))


if __name__ == "__main__":
    main()
