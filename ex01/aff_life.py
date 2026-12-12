import matplotlib.pyplot as plt
from load_csv import load


def main():
    """Load life expectancy data and plot it for Morocco."""
    country_name = "Morocco"
    data_frame = load("life_expectancy_years.csv")
    if data_frame is None:
        return
    try:
        row = data_frame[data_frame["country"] == country_name]
        if row.empty:
            raise ValueError(f"country not found: {country_name}")
        values = row.drop(columns="country").iloc[0]
        years = values.index.astype(int)
        life_expectancy = values.values
    except (KeyError, ValueError) as e:
        print(f"Error: {e}")
        return

    plt.plot(years, life_expectancy)
    plt.title(f"{country_name} Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.show()


if __name__ == "__main__":
    main()
