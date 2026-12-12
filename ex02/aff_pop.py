import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def to_number(value) -> float:
    """Convert a population string like '33.5M' or '500k' to a float."""
    if isinstance(value, (int, float)):
        return float(value)
    multipliers = {"k": 1e3, "M": 1e6, "B": 1e9}
    suffix = value[-1]
    if suffix in multipliers:
        return float(value[:-1]) * multipliers[suffix]
    return float(value)


def get_country(data_frame, name: str):
    """Return the years (1800-2050) and the population of one country."""
    row = data_frame[data_frame["country"] == name]
    if row.empty:
        raise ValueError(f"country not found: {name}")
    values = row.loc[:, "1800":"2050"].iloc[0]
    years = values.index.astype(int)
    population = values.apply(to_number)
    return years, population


def format_millions(value, position) -> str:
    """Format a y-axis tick in millions, e.g. 20000000 -> '20M'."""
    return f"{value / 1e6:.0f}M"


def main():
    """Plot the population of Morocco versus France from 1800 to 2050."""
    data_frame = load("population_total.csv")
    if data_frame is None:
        return
    try:
        for name in ("Morocco", "France"):
            years, population = get_country(data_frame, name)
            plt.plot(years, population, label=name)
    except (ValueError, KeyError) as e:
        print(f"Error: {e}")
        return

    plt.gca().yaxis.set_major_formatter(FuncFormatter(format_millions))
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend(loc="lower right")
    plt.show()


if __name__ == "__main__":
    main()
