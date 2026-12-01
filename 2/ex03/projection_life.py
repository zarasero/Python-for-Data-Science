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
    """Load life expectancy and GNP data, plot 1900 projection."""
    try:
        life_df = load("life_expectancy_years.csv")
        gnp = "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        gnp_df = load(gnp)

        if life_df is None or gnp_df is None:
            return

        life_1900 = life_df[["country", "1900"]]
        gnp_1900 = gnp_df[["country", "1900"]]

        m = life_1900.merge(gnp_1900, on="country", suffixes=("_life", "_gnp"))

        m = m.dropna()

        gnp_values = [parse_value(v) for v in m["1900_gnp"]]
        life_values = [parse_value(v) for v in m["1900_life"]]

        plt.scatter(gnp_values, life_values, label="1900")
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life expectancy")
        plt.legend(loc="lower right")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ['300', '1k', '10k'])
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
