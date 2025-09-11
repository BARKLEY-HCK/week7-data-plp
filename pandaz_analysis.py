import pandas as pd

def load_and_explore_data(file_path: str):
    try:
        df = pd.read_csv(file_path)

        print("First 5 rows of the dataset:")
        print(df.head(), "\n")

        print("✅ Dataset Info:")
        print(df.info(), "\n")

        print("Missing Values:")
        print(df.isnull().sum(), "\n")

        # Clean missing values
        df = df.dropna()
        print("Cleaned dataset (missing values handled).")

        return df

    except FileNotFoundError:
        print("Error 404: Dataset file not found.")
        return None

def analyze_data(df: pd.DataFrame):
    print("Basic Statistics:")
    print(df.describe(), "\n")

    if "species" in df.columns:
        grouped = df.groupby("species").mean(numeric_only=True)
        print("Mean values per species:")
        print(grouped, "\n")
        return grouped
    else:
        print("No 'species' column found for grouping.")
        return None

if __name__ == "__main__":
    dataset_path = "data.csv"  # change if needed
    data = load_and_explore_data(dataset_path)
    if data is not None:
        analyze_data(data)
