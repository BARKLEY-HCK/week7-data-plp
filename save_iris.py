import pandas as pd

def save_dummy_dataset(file_path="data.csv"):
    """
    Fallback dataset generator (no sklearn/scipy needed).
    Creates a simple Iris-like dataset using pandas only.
    """
    data = {
        "sepal_length": [5.1, 4.9, 6.2, 5.9, 5.5],
        "sepal_width":  [3.5, 3.0, 3.4, 3.0, 2.6],
        "petal_length": [1.4, 1.4, 5.4, 5.1, 4.4],
        "petal_width":  [0.2, 0.2, 2.3, 1.8, 1.2],
        "species":      ["setosa", "setosa", "virginica", "versicolor", "versicolor"],
    }

    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
    print(f"Dummy dataset saved successfully as {file_path}")

if __name__ == "__main__":
    save_dummy_dataset()
