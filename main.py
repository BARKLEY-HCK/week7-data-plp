import os
from nampy_task import numpy_demo
from pandaz_analysis import load_and_explore_data, analyze_data
from visuals import create_visualizations
from requestz import fetch_data
import pandas as pd

def save_dummy_iris_to_csv(file_path="data.csv"):

    data = {
        "sepal_length": [5.1, 4.9, 6.2, 5.9, 5.5],
        "sepal_width":  [3.5, 3.0, 3.4, 3.0, 2.6],
        "petal_length": [1.4, 1.4, 5.4, 5.1, 4.4],
        "petal_width":  [0.2, 0.2, 2.3, 1.8, 1.2],
        "species":      ["setosa", "setosa", "virginica", "versicolor", "versicolor"],
    }

    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False)
    print(f"Dummy Iris dataset saved successfully as {file_path}")

def main():
    dataset_path = "data.csv"

    # Check if dataset exists
    if not os.path.exists(dataset_path):
        print("data.csv not found. Creating dummy Iris dataset...")
        save_dummy_iris_to_csv(dataset_path)

    # Run numpy demo
    print("\n=== NUMPY TASK ===")
    numpy_demo()

    # Run pandas analysis
    print("\n=== PANDAS TASK ===")
    df = load_and_explore_data(dataset_path)
    if df is not None:
        analyze_data(df)

    # Run matplotlib visualizations
    print("\n=== MATPLOTLIB TASK ===")
    create_visualizations(dataset_path)

    # Run requests demo
    print("\n=== REQUESTS TASK ===")
    fetch_data()

if __name__ == "__main__":
    main()
