import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV file, print its dimensions and return it.
    Return None if the file cannot be loaded."""
    if not isinstance(path, str) or not path.lower().endswith(".csv"):
        print(f"Error: not a CSV file: {path}")
        return None
    try:
        data_frame = pd.read_csv(path)
        print(f"Loading dataset of dimensions {data_frame.shape}")
        return data_frame
    except Exception as e:
        print(f"Error: {e}")
        return None
