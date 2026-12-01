import matplotlib.pyplot as plt
from load_csv import load


def parse_value(val):
    """Convert string like '29M', '1.5k', '2.3B' to float."""
    if isinstance(val, (int, float)):
        return float(val)
    val = str(val).strip().replace(',', '')

    multipliers = {
        'k': 1e3,
        'M': 1e6,
        'B': 1e9,
    }

    suffix = val[-1]
    if suffix in multipliers:
        number = float(val[:-1])
        return number * multipliers[suffix]
    else:
        return float(val)


def main():
    """Load population data and plot countries."""
    try:
        df = load("population_total.csv")
        if df is None:
            return

        target_countries = ["Belgium", "France"]

        # Filter dataset for targeted countries
        countries = df[df["country"].isin(target_countries)]
        if countries.empty:
            print("Error: Countries not found in dataset")
            return

        countries = countries.set_index("country")

        year_cols = [str(y) for y in range(1800, 2051)]
        year_cols = [c for c in year_cols if c in countries.columns]
        years = [int(c) for c in year_cols]

        colors = {"France": "green", "Belgium": "blue"}

        # Plot each country
        for country in target_countries:
            if country in countries.index:
                row = countries.loc[country, year_cols]

                values = [parse_value(v) for v in row]
                values_millions = [v / 1e6 for v in values]

                color = colors.get(country, None)
                plt.plot(years, values_millions, label=country, color=color)

        # Formatting
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.legend(loc="lower right")

        plt.xticks(years[::40])

        if "France" in target_countries and "Belgium" in target_countries:
            plt.yticks([20, 40, 60], ["20M", "40M", "60M"])
        else:
            plt.ylim(bottom=0)
            ticks = plt.yticks()[0]
            plt.yticks(ticks, [f"{int(t)}M" for t in ticks])

        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
