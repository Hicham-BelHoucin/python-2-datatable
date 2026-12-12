import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load


def to_number(value) -> float:
    """Convert a value like '10.2k' or '1.5M' to a float."""
    if isinstance(value, (int, float)):
        return float(value)
    multipliers = {"k": 1e3, "M": 1e6, "B": 1e9}
    suffix = value[-1]
    if suffix in multipliers:
        return float(value[:-1]) * multipliers[suffix]
    return float(value)


def main():
    """Plot life expectancy against GDP per person for the year 1900."""
    year = "1900"
    gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    life = load("life_expectancy_years.csv")
    if gdp is None or life is None:
        return
    try:
        data = pd.merge(
            gdp[["country", year]],
            life[["country", year]],
            on="country",
            suffixes=("_gdp", "_life"),
        )
        data = data.dropna()
        x = data[year + "_gdp"].apply(to_number)
        y = data[year + "_life"]
    except (KeyError, ValueError) as e:
        print(f"Error: {e}")
        return

    plt.scatter(x, y, label="Countries")
    plt.xscale("log")
    plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
    plt.title(year)
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
