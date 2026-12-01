# from functools import wraps
# from typing import Any, Callable
from typing import Any


def callLimit(limit: int):
    """
    Decorator factory that limits the number of times
    a function can be called.
    """
    count = 0

    def callLimiter(function):
        """Wrap one function with the configured call limit."""

        # @wraps(function)
        def limit_function(*args: Any, **kwds: Any):
            """Call the wrapped function while calls remain."""
            nonlocal count
            if count < limit:
                count += 1
                return function(*args, **kwds)
            print(f"Error: {function} call too many times")
        return limit_function

    return callLimiter


def main():
    """Main function to satisfy the general instructions requirement."""
    @callLimit(3)
    def f():
        print("f()")

    @callLimit(1)
    def g():
        print("g()")

    for i in range(3):
        f()
        g()
# print(f.__name__)


if __name__ == "__main__":
    main()
