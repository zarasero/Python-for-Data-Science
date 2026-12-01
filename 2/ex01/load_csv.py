import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a dataset from a CSV file, print its dimensions, and return it.

    Args:
        path: Path to the CSV file

    Returns:
        DataFrame containing the dataset, or None if an error occurs
    """
    try:
        df = pd.read_csv(path)

        if df.empty:
            print("Error: The dataset is empty.")
            return None

        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def main():
    """Test the load function."""
    print(load("life_expectancy_years.csv"))


if __name__ == "__main__":
    main()
