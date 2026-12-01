import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Load life expectancy data and plot France
    life expectancy over time."""
    try:
        df = load("life_expectancy_years.csv")
        if df is None:
            return

        france_data = df[df["country"] == "France"]
        if france_data.empty:
            print("Error: France not found in dataset")
            return

        years = france_data.columns[1:].astype(int)

        values = france_data.iloc[0, 1:]

        plt.plot(years, values)
        plt.title("France Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")

        plt.xticks(years[::40])

        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
