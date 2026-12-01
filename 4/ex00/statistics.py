from typing import Any


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate statistics (mean, median, quartile, std, var)."""
    supported_stats = ["mean", "median", "quartile", "std", "var"]

    try:
        if not args:
            raise ValueError("No arguments provided")

        data = sorted(list(args))
        n = len(data)

        # 1. Mean
        mean_val = sum(data) / n

        # 2. Median
        if n % 2 == 0:
            median_val = (data[n // 2 - 1] + data[n // 2]) / 2
        else:
            median_val = data[n // 2]

        # 3. Quartiles
        q25_idx = 0.25 * (n - 1)
        q25_i = int(q25_idx)
        rem25 = q25_idx - q25_i
        q25 = float(data[q25_i])
        if rem25:
            diff25 = float(data[q25_i + 1]) - float(data[q25_i])
            q25 += rem25 * diff25

        q75_idx = 0.75 * (n - 1)
        q75_i = int(q75_idx)
        rem75 = q75_idx - q75_i
        q75 = float(data[q75_i])
        if rem75:
            diff75 = float(data[q75_i + 1]) - float(data[q75_i])
            q75 += rem75 * diff75

        # 4. Variance and Std
        var_val = sum((x - mean_val) ** 2 for x in data) / n
        std_val = var_val ** 0.5

        for _, val in kwargs.items():
            if val == "mean":
                print(f"mean : {mean_val}")
            elif val == "median":
                print(f"median : {median_val}")
            elif val == "quartile":
                print(f"quartile : [{q25}, {q75}]")
            elif val == "std":
                print(f"std : {std_val}")
            elif val == "var":
                print(f"var : {var_val}")

    except Exception:
        for _, val in kwargs.items():
            if val in supported_stats:
                print("ERROR")


def main():
    """Main function to satisfy the general instructions requirement."""
    # ft_stat(1, 42, 360, 11, 64, toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    # (5, 75, 450, 18, 597, 27474, 48575, ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
