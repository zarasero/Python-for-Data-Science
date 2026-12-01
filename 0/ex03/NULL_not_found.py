import math


def NULL_not_found(object: any) -> int:
    """Print the type of null-like values and return 0 or 1."""
    if isinstance(object, float) and math.isnan(object):
        print(f"Cheese: {object} {type(object)}")
        return 0

    if object is None:
        print(f"Nothing: {object} {type(object)}")
        return 0

    if isinstance(object, bool) and object is False:
        print(f"Fake: {object} {type(object)}")
        return 0

    if isinstance(object, int) and object == 0:
        print(f"Zero: {object} {type(object)}")
        return 0

    if isinstance(object, str) and object == "":
        print(f"Empty: {object}{type(object)}")
        return 0

    print("Type not Found")
    return 1
